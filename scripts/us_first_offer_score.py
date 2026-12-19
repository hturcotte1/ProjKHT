"""Test E1 on what ``kht us-top --programmes kpic`` recorded: the first offers of "yes" in the earnings markets that are one question.

docs/13_round_six.md, section 9. A paper account: no order was placed.

    python scripts/us_first_offer_score.py --settle     # look up how finished markets settled (public data), then score

The exchange lists, for some companies, one market that asks whether the
quarter's earnings per share come in above a figure. The rule, fixed on
19 December 2026 before any market it counts was listed:

    a market counts if it is the only market of its earnings event, asks
    whether earnings per share come in above a figure, was listed from
    12:00 UTC on 19 December 2026, and was first read within six hours of
    its listing;

    the first reading in which its book is tight decides: best bid and best
    offer at most three ticks apart, with 100 contracts within three ticks
    of the best on each side. If 100 "yes" taken from those offers cost
    between 20c and 60c a contract, and the cut-off of test K1 is at least
    72 hours away, they are bought. A market whose first tight book is
    outside that range, or closer to its cut-off, is never bought;

    the purchase pays what an account in the app pays, 0.11 x price x
    (1 - price) a contract, and is held to the result;

    it is marked at the middle of the last tight book read at least
    24 hours before the cut-off, once the market has been read that far.

Judged: the mark less the price paid less the fee, a contract and a
purchase, on the first 40 purchases on at least 10 report dates in at least
6 weeks. It passes at 5c with t of 2.58, each purchase counting once, and t
of 2, each week of report dates counting once, if what the purchases made
held to the result is above zero as well. Everything else printed here is
described and proves nothing.

Writes reports/research/e1_events.csv and e1_summary.txt.
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from kht.trading.us_top import decode  # noqa: E402

_here = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("us_kpi_score", _here / "us_kpi_score.py")
kpi = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kpi)
top = kpi.top

OUT = ROOT / "reports" / "research"
E1_FROM = 1_797_681_600.0         # 19 December 2026, 12:00 UTC: only markets listed from here on count
SIZE = 100                        # contracts bought, and the size a book must show on each side to be called tight
NEAR = 0.03 + 1e-6                # three ticks: how far apart the best prices may be, and how far from the best a level may be taken
LOW, HIGH = 0.20, 0.60            # the purchase is made if the 100 contracts cost this much a contract on average
THETA = 0.11                      # the fee coefficient of an account in the app; an account on the API pays 0.0695
LEAD = 72 * 3600.0                # the purchase must come at least this long before the cut-off
MARK_BEFORE = 24 * 3600.0         # the mark is the last tight book at least this long before the cut-off
SEEN_WITHIN = 6 * 3600.0          # the market's first reading must come within this long of its listing
E1_EVENTS, E1_DATES, E1_WEEKS = 40, 10, 6             # read on the first report dates that hold this many purchases, dates and weeks
E1_NET, E1_T, E1_T_WEEK = 0.05, 2.58, 2.0             # the bar: this much a contract at the mark, with this t by purchase and this t by week
E1_LAST = 1_813_017_600.0         # 15 June 2027, 00:00 UTC: from here on it is read on what there is,
E1_EVENTS_LATE, E1_DATES_LATE, E1_WEEKS_LATE = 25, 8, 5      # if that is at least this much
DESCRIBED_SIZE = 500              # described: as many as are on offer at 60c or less, up to this
DELAYS = (3600.0, 86_400.0)       # described: the same purchase an hour and a day after the first tight book
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 400)


def fee(price: float) -> float:
    """What a buyer who takes a price pays, a contract."""
    return THETA * price * (1.0 - price)


def is_eps(slug: str) -> bool:
    """A market that asks whether earnings per share come in above a figure: kpic-<company>-q<N>eps-<date>-above-<figure>."""
    m = kpi.EVENT.match(slug)
    if m is None:
        return False
    kind = m.group("event").split("-")[-4] if m.group("event").count("-") >= 4 else ""
    return kind.endswith("eps") and m.group("leg").startswith("above-")


def walk(levels: list[tuple[float, float]], n: float, limit: float | None = None) -> float | None:
    """The average price of ``n`` contracts taken from the best level on, no further than three ticks from it (or up to ``limit``). None if they are not there."""
    if not levels:
        return None
    best, left, cost = levels[0][0], float(n), 0.0
    for px, qty in levels:
        if (abs(px - best) > NEAR) if limit is None else (px > limit + 1e-9):
            break
        take = min(left, qty)
        cost += take * px
        left -= take
        if left <= 1e-9:
            return cost / n
    return None


def tight(row: dict, n: float = SIZE) -> tuple[float, float, float] | None:
    """The price of buying and of selling ``n`` contracts and the middle price, if the book is open and tight. None otherwise."""
    if str(row.get("state")) != "OPEN":
        return None
    bids, asks = decode(row.get("bids")), decode(row.get("asks"))
    if not bids or not asks or asks[0][0] - bids[0][0] > NEAR:
        return None
    buy, sell = walk(asks, n), walk(bids, n)
    if buy is None or sell is None:
        return None
    return buy, sell, (bids[0][0] + asks[0][0]) / 2.0


def on_offer(row: dict, limit: float, cap: float) -> tuple[float, float]:
    """How many contracts are on offer at ``limit`` or less, up to ``cap``, and what they cost a contract."""
    got = cost = 0.0
    for px, qty in decode(row.get("asks")):
        if px > limit + 1e-9 or got >= cap - 1e-9:
            break
        take = min(cap - got, qty)
        got += take
        cost += take * px
    return got, (cost / got if got > 0 else float("nan"))


def first_tight(rows: list[dict], cut: float, since: float = 0.0) -> tuple[dict, tuple[float, float, float]] | None:
    """The first reading from ``since`` on, before the cut-off, with a tight book."""
    for r in rows:
        ts = float(r["ts"])
        if ts >= cut:
            break
        if ts >= since:
            q = tight(r)
            if q is not None:
                return r, q
    return None


def last_tight(rows: list[dict], until: float) -> tuple[dict, tuple[float, float, float]] | None:
    """The last reading at or before ``until`` with a tight book."""
    for r in reversed(rows):
        if float(r["ts"]) <= until:
            q = tight(r)
            if q is not None:
                return r, q
    return None


def event_row(slug: str, rows: list[dict], terms: dict, settle: float | None, in_event: int, since: float = E1_FROM) -> dict | None:
    """One market: whether the rule buys it, at what price, its mark, and how it ended."""
    ev = kpi.event_of(slug)
    if ev is None or not rows:
        return None
    event, date = ev
    cut = kpi.cutoff(date, terms.get("reports"))
    listed = terms.get("listed")
    listed = float(listed) if listed is not None and not pd.isna(listed) else np.nan
    first = float(rows[0]["ts"])
    row = {"slug": slug, "event": event, "report_date": date, "in_event": in_event, "eps": is_eps(slug), "listed": listed, "first": first, "cut": cut,
           "counts": bool(in_event == 1 and is_eps(slug) and listed >= since and first - listed <= SEEN_WITHIN),
           "tight_at": np.nan, "offer": np.nan, "bid": np.nan, "bought": False, "why_not": "", "fee": np.nan, "mark": np.nan, "mark_at": np.nan, "mark_bid": np.nan,
           "settle": settle if settle is not None else np.nan, "gain_mark": np.nan, "gain_result": np.nan, "gain_sold": np.nan,
           "contracts_500": np.nan, "offer_500": np.nan}
    f = first_tight(rows, cut)
    if f is None:
        row["why_not"] = "no tight book before the cut-off"
        return row
    r, (buy, sell, _mid) = f
    row.update({"tight_at": float(r["ts"]), "offer": buy, "bid": sell})
    if not (LOW - 1e-9 <= buy <= HIGH + 1e-9):
        row["why_not"] = "first offer outside 20c to 60c"
    elif cut - float(r["ts"]) < LEAD:
        row["why_not"] = "less than 72 hours to the cut-off"
    else:
        row["bought"] = True
    for delay in DELAYS:                                   # described: what the same 100 contracts cost later
        later = first_tight(rows, cut, float(r["ts"]) + delay)
        row[f"offer_after_{int(delay // 3600)}h"] = later[1][0] if later is not None else np.nan
    got, avg = on_offer(r, HIGH, DESCRIBED_SIZE)
    row["contracts_500"], row["offer_500"] = got, avg
    row["fee"] = fee(buy)
    due = float(rows[-1]["ts"]) >= cut - MARK_BEFORE       # the mark is final once the market has been read up to 24 hours before the cut-off
    m = last_tight(rows, cut - MARK_BEFORE) if due else None
    if m is not None and float(m[0]["ts"]) >= float(r["ts"]):
        row.update({"mark": m[1][2], "mark_at": float(m[0]["ts"]), "mark_bid": m[1][1]})
        row["gain_mark"] = m[1][2] - buy - row["fee"]
        row["gain_sold"] = m[1][1] - fee(m[1][1]) - buy - row["fee"]        # described: sold to the bids then, paying the fee again
    if settle is not None:
        row["gain_result"] = settle - buy - row["fee"]
    return row


def purchases(events: pd.DataFrame) -> pd.DataFrame:
    """Every purchase the rule makes on a market that counts, finished or not."""
    if not len(events):
        return events
    return events[events["counts"] & events["bought"]].sort_values(["report_date", "event"])


def week_of(date: str) -> str:
    """The week a report date falls in, Monday to Sunday."""
    return pd.Timestamp(date).strftime("%G-%V")


def by_week(done: pd.DataFrame) -> pd.Series:
    """What the purchases of each week of report dates made at the mark, a contract: one number a week."""
    return done["gain_mark"].groupby(done["report_date"].map(week_of)).mean()


def judged(buys: pd.DataFrame, now: float) -> tuple[pd.DataFrame | None, str]:
    """The purchases test E1 is read on, or None and the reason it cannot be read yet.

    Report dates are taken in order, and the test is read on the dates up to
    and including the first at which the count is reached: 40 purchases on
    10 report dates in 6 weeks. It waits while a purchase of those dates has
    no mark or no result yet. From 15 June 2027 it is read on what there is,
    if that is at least 25 purchases on 8 dates in 5 weeks.
    """
    done = buys[buys["gain_mark"].notna() & buys["gain_result"].notna()] if len(buys) else buys
    n, dates = len(done), done["report_date"].nunique() if len(done) else 0
    weeks = done["report_date"].map(week_of).nunique() if n else 0
    short = (f"{n} purchases with their mark and their result on {dates} report dates in {weeks} weeks; "
             f"{E1_EVENTS} on {E1_DATES} in {E1_WEEKS} are asked for")
    count, seen = 0, set()
    for i, date in enumerate(sorted(done["report_date"].unique()) if n else [], start=1):
        count += int((done["report_date"] == date).sum())
        seen.add(week_of(date))
        if count >= E1_EVENTS and i >= E1_DATES and len(seen) >= E1_WEEKS:
            open_ = buys[(buys["report_date"] <= date) & (buys["gain_mark"].isna() | buys["gain_result"].isna())]
            if len(open_):
                return None, f"{short}; the count is reached on {date}, and {len(open_)} purchases of the dates up to it have no mark or no result yet"
            return done[done["report_date"] <= date], ""
    if now >= E1_LAST:
        if n >= E1_EVENTS_LATE and dates >= E1_DATES_LATE and weeks >= E1_WEEKS_LATE:
            return done, ""
        return None, (f"{short}; it is past 15 June 2027 and fewer than {E1_EVENTS_LATE} on {E1_DATES_LATE} in {E1_WEEKS_LATE} weeks are in: "
                      "the test ends without a verdict")
    return None, short


def t_of(values: pd.Series) -> float:
    n, sd = len(values), values.std(ddof=1) if len(values) > 1 else 0.0
    if n < 2:
        return float("nan")
    return values.mean() / (sd / np.sqrt(n)) if sd > 0 else float("inf") if values.mean() > 0 else float("-inf")


def verdict(events: pd.DataFrame, now: float) -> str:
    """The bar of docs/13, section 9: 5c a contract at the mark, with t of 2.58 by purchase and of 2 by week, and ahead at the results."""
    j, why = judged(purchases(events), now)
    if j is None:
        return ("ENDED WITHOUT A VERDICT: " if "ends without a verdict" in why else "NOT YET JUDGED: ") + why
    mean, t, result = j["gain_mark"].mean(), t_of(j["gain_mark"]), j["gain_result"].mean()
    weeks = by_week(j)
    t_week = t_of(weeks)
    ok = bool(mean >= E1_NET and t >= E1_T and t_week >= E1_T_WEEK and result > 0)
    return (f"{'PASSES' if ok else 'DOES NOT PASS'}: {len(j)} purchases on {j['report_date'].nunique()} report dates in {len(weeks)} weeks; "
            f"at the mark {100 * mean:+.1f}c a contract (at least {100 * E1_NET:g}c asked), t {t:.2f} by purchase (at least {E1_T:g} asked) "
            f"and {t_week:.2f} by week (at least {E1_T_WEEK:g} asked); held to the result {100 * result:+.1f}c a contract (above zero asked)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", default=str(ROOT / "state" / "us-kpi"))
    ap.add_argument("--settle", action="store_true", help="look up how finished markets settled (public data)")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()
    state, out = Path(args.state), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    b, m = top.load(state)
    lines: list[str] = []

    def say(text: str = "") -> None:
        print(text)
        lines.append(text)

    say('Test E1: the first offers of "yes" in the earnings markets that are one question (docs/13_round_six.md, section 9)')
    say(f"scored {pd.Timestamp.now(tz='UTC'):%d %B %Y, %H:%M} UTC. A paper account. No order was placed.")
    if not len(b) or not len(m):
        say("nothing recorded yet")
        (out / "e1_summary.txt").write_text("\n".join(lines) + "\n")
        return 0
    now = pd.Timestamp.now(tz="UTC").timestamp()
    terms = m.set_index("slug").to_dict("index")
    per_event: dict[str, int] = {}
    for s in terms:
        k = kpi.event_of(s)
        if k is not None:
            per_event[k[0]] = per_event.get(k[0], 0) + 1
    closed = [s for s, g in b.groupby("slug") if (g["state"] != "OPEN").any()]
    settle = top.settlements(state, closed, args.settle)
    rows = []
    for slug, g in b.groupby("slug"):
        k = kpi.event_of(slug)
        if slug not in terms or k is None or per_event[k[0]] != 1 or not is_eps(slug):
            continue
        y = float(settle[slug]) if slug in settle.index else None
        row = event_row(slug, g.to_dict("records"), terms[slug], y, per_event[k[0]])
        if row is not None:
            rows.append(row)
    events = pd.DataFrame(rows)
    if not len(events):
        say("no earnings market of one question recorded yet")
        (out / "e1_summary.txt").write_text("\n".join(lines) + "\n")
        return 0
    events = events.sort_values(["report_date", "event"])
    events.round(4).to_csv(out / "e1_events.csv", index=False)
    when = lambda s: pd.to_datetime(s, unit="s").dt.strftime("%d %b %H:%M")
    show = events.assign(listed_utc=when(events["listed"]), tight_utc=when(events["tight_at"]), hours_to_cut=(events["cut"] - events["tight_at"]) / 3600.0)
    cols = ["event", "listed_utc", "tight_utc", "hours_to_cut", "offer", "bought", "why_not", "mark", "settle", "gain_mark", "gain_result"]
    counted = show[show["counts"]]
    say()
    say(f"markets that count: one question on earnings per share, listed from {pd.Timestamp(E1_FROM, unit='s'):%d %B %Y, %H:%M} UTC, first read within six hours")
    say(counted[cols].round(3).to_string(index=False) if len(counted) else "   none listed yet")
    buys = purchases(events)
    done = buys[buys["gain_mark"].notna() & buys["gain_result"].notna()] if len(buys) else buys
    if len(buys):
        say()
        say(f"purchases so far: {len(buys)}; with their mark and their result: {len(done)} on {done['report_date'].nunique() if len(done) else 0} report dates")
    if len(done):
        say(f"   at the mark {100 * done['gain_mark'].mean():+.1f}c a contract (t {t_of(done['gain_mark']):.2f}); held to the result {100 * done['gain_result'].mean():+.1f}c "
            f"(t {t_of(done['gain_result']):.2f}), {int((done['settle'] == 1).sum())} of {len(done)} paid; sold to the bids at the mark {100 * done['gain_sold'].mean():+.1f}c")
        say(f"   described, up to {DESCRIBED_SIZE} contracts at {100 * HIGH:g}c or less: {done['contracts_500'].sum():,.0f} contracts, "
            f"${(done['contracts_500'] * (done['settle'] - done['offer_500'] - done['offer_500'].map(fee))).sum():,.2f} held to the result")
        weeks = by_week(done)
        say(f"   each week of report dates counting once: {len(weeks)} weeks, at the mark {100 * weeks.mean():+.1f}c, t {t_of(weeks):.2f}")
    say()
    say("Verdict by the bar fixed in advance: " + verdict(events, now))
    before = show[~show["counts"]]
    if len(before):
        say()
        say("described and not counted: the markets of one question listed before the rule was fixed, or first read more than six hours after their listing")
        say(before[cols].round(3).to_string(index=False))
        b2 = before[before["bought"] & before["gain_result"].notna()]
        if len(b2):
            say(f"   of these the rule would have bought {len(b2)}: {int((b2['settle'] == 1).sum())} paid; held to the result {100 * b2['gain_result'].mean():+.1f}c a contract; "
                f"at the mark {100 * b2['gain_mark'].mean():+.1f}c on the {int(b2['gain_mark'].notna().sum())} with one. These are the events the rule was drawn from and prove nothing.")
    (out / "e1_summary.txt").write_text("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
