"""Test E2: buy "yes" on Polymarket US where polymarket.com prices the same earnings question higher.

docs/13_round_six.md, section 10. A paper account: no order was placed.

    python scripts/us_twin_score.py --settle     # read polymarket.com's public prices and how finished markets settled, then score

Both exchanges list, for some companies, one market that asks whether the
quarter's earnings per share come in above the same figure. They are two
separate crowds: nobody can trade on both. The rule, fixed on 19 December
2026 before any market it counts was listed:

    a market counts if it is the only market of its earnings event on
    Polymarket US, asks whether earnings per share come in above a figure,
    was listed from 00:00 UTC on 20 December 2026, was first read within
    six hours of its listing, and has a twin on polymarket.com: the same
    company, the same figure, the same basis (GAAP or not, as the US rules
    and polymarket.com's name say), a report date at most six days away;

    polymarket.com's price, for the rule, is the median of its quotes of
    "yes" over the last 24 hours. It is there once the twin has been quoted
    for 48 hours, if at least 144 five-minute quotes fall in those 24 hours
    and the latest is at most an hour old;

    time is taken in five-minute steps, and in each the last reading of the
    US book. A step qualifies if the market is open and the 100 cheapest
    "yes" on offer cost, on average and with the fee of an account in the
    app, at least 10c less than polymarket.com's price. The bids play no
    part;

    the first time six steps in a row qualify, from 48 hours after the
    listing to 24 hours before the cut-off of test K1, the 100 are bought
    at the sixth. One purchase a market, held to the result.

Judged: what the market paid less the price and the fee, a contract and a
purchase, on the first 40 purchases on at least 10 report dates in at least
6 weeks. It passes at 8c with t of 2.58, each purchase counting once, and t
of 2, each week of report dates counting once. Everything else printed here
is described and proves nothing.

polymarket.com serves its five-minute quotes for some weeks after a market
has closed and twelve-hour ones after that, so they are stored while they
are there: a small job runs this once a day,

    python scripts/us_twin_score.py --keep       # find the twins and store their quotes, score nothing

Writes reports/research/e2_events.csv, e2_summary.txt, e2_twins.csv and the
quotes it used in reports/research/e2_pm/.
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

_here = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("us_first_offer_score", _here / "us_first_offer_score.py")
e1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(e1)
kpi, top = e1.kpi, e1.top

OUT = ROOT / "reports" / "research"
E2_FROM = 1_797_724_800.0         # 20 December 2026, 00:00 UTC: only markets listed from here on count
SIZE = 100                        # contracts bought
GAP = 0.10                        # polymarket.com's price less the US price of the 100 and the fee must be at least this
STEP = 300.0                      # time is taken in steps of five minutes
HOLD = 6                          # this many steps in a row must qualify
DAY = 24 * 3600.0                 # polymarket.com's price is the median of its quotes over this long
ENOUGH = 144                      # of which at least this many must be there: half of the five-minute steps
FRESH = 3600.0                    # and the latest may be this old at most
AGE = 48 * 3600.0                 # both markets must be this old: the US one since its listing, the twin since its first quote
BEFORE = 24 * 3600.0              # nothing is bought in the last day before the cut-off
SEEN_WITHIN = 6 * 3600.0          # the market's first reading must come within this long of its listing
TWIN_DAYS = 6                     # the twin's report date may be this many days from the US market's
BACK = 30 * 86_400.0              # the twin's quotes are read from this long before the US market was first seen
LOOK = 45 * 86_400.0              # a twin is looked for until this long after the cut-off
KEEP = 5 * 86_400.0               # and its quotes are read until this long after it
GIVE_UP = 45 * 86_400.0           # where there are none at all, until this long after it
E2_EVENTS, E2_DATES, E2_WEEKS = 40, 10, 6             # read on the first report dates that hold this many purchases, dates and weeks
E2_NET, E2_T, E2_T_WEEK = 0.08, 2.58, 2.0             # the bar: this much a contract at the results, with this t by purchase and this t by week
E2_LAST = 1_813_017_600.0         # 15 June 2027, 00:00 UTC: from here on it is read on what there is,
E2_EVENTS_LATE, E2_DATES_LATE, E2_WEEKS_LATE = 25, 8, 5     # if that is at least this much
DESCRIBED_SIZE = 1000             # described: as many as are on offer at prices that leave the gap, up to this
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 400)

US_NAME = re.compile(r"^kpic-(?P<tick>[a-z0-9-]+?)-q\d[a-z0-9]*eps-(?P<date>\d{4}-\d{2}-\d{2})-above-(?P<line>[a-z0-9]+)$")
BASIS = re.compile(r"\breports\s+(non-gaap|gaap)\s+earnings\s+per\s+share", re.I)
PM_NAME = re.compile(r"^(?P<tick>[a-z0-9-]+?)-quarterly-earnings-(?P<basis>nongaap|gaap)-eps-(?P<a>\d{2,4})-(?P<b>\d{2})-(?P<c>\d{2,4})-(?P<line>[a-z0-9]+)$")


def line_value(text: str) -> float | None:
    """The figure in a market's name: "0pt95" is 0.95, "neg0pt61" is -0.61, "5" is 5."""
    m = re.fullmatch(r"(neg)?(\d+)(?:pt(\d+))?", text or "")
    if m is None:
        return None
    value = float(f"{m.group(2)}.{m.group(3) or 0}")
    return -value if m.group(1) else value


def us_parts(slug: str) -> tuple[str, str, float] | None:
    """Company, report date and figure of a US market on earnings per share."""
    m = US_NAME.match(slug or "")
    if m is None or line_value(m.group("line")) is None:
        return None
    return m.group("tick"), m.group("date"), line_value(m.group("line"))


def pm_parts(slug: str) -> tuple[str, str, float, str] | None:
    """Company, report date, figure and basis of a polymarket.com market on earnings per share. Its names carry the date as month-day-year, the older ones as year-month-day."""
    m = PM_NAME.match(slug or "")
    if m is None or line_value(m.group("line")) is None:
        return None
    a, b, c = m.group("a"), m.group("b"), m.group("c")
    if len(a) == 4 and len(c) == 2:
        date = f"{a}-{b}-{c}"
    elif len(a) == 2 and len(c) == 4:
        date = f"{c}-{a}-{b}"
    else:
        return None
    try:
        pd.Timestamp(date)
    except ValueError:
        return None
    return m.group("tick"), date, line_value(m.group("line")), m.group("basis")


def us_basis(description: str) -> str | None:
    """The basis the US rules name for the figure: "gaap" or "nongaap". None if the sentence is not in them."""
    m = BASIS.search(description or "")
    if m is None:
        return None
    return "nongaap" if m.group(1).lower().startswith("non") else "gaap"


def find_twin(us_slug: str, catalogue: list[dict], basis: str | None) -> dict | None:
    """polymarket.com's market on the same company, the same figure and the same basis, with a report date at most six days away. The nearest date if there are several."""
    us = us_parts(us_slug)
    if us is None or basis not in ("gaap", "nongaap"):
        return None
    tick, date, line = us
    best, best_days = None, None
    for c in catalogue:
        p = pm_parts(c.get("slug", ""))
        if p is None or p[0] != tick or abs(p[2] - line) > 1e-9 or p[3] != basis:
            continue
        days = abs((pd.Timestamp(p[1]) - pd.Timestamp(date)).days)
        if days <= TWIN_DAYS and c.get("token") and (best_days is None or days < best_days):
            best, best_days = c, days
    return best


def reference(ts_pm: np.ndarray, px_pm: np.ndarray, t: float) -> float | None:
    """polymarket.com's price for the rule at time ``t``: the median of its quotes over the last 24 hours.

    None while the twin has been quoted for less than 48 hours, if fewer
    than 144 quotes fall in the 24 hours, or if the latest is more than an
    hour old. ``ts_pm`` is in time order.
    """
    i = int(np.searchsorted(ts_pm, t, side="right")) - 1
    if i < 0 or t - ts_pm[i] > FRESH or t - ts_pm[0] < AGE:
        return None
    lo = int(np.searchsorted(ts_pm, t - DAY, side="right"))
    if i - lo + 1 < ENOUGH:
        return None
    return float(np.median(px_pm[lo:i + 1]))


def cost_of(row: dict, n: float = SIZE) -> float | None:
    """What the ``n`` cheapest "yes" on offer cost a contract, if the market is open and they are there."""
    if str(row.get("state")) != "OPEN":
        return None
    return e1.walk(e1.decode(row.get("asks")), n, limit=1.0)


def qualifies(row: dict, ts_pm: np.ndarray, px_pm: np.ndarray) -> tuple[float, float] | None:
    """The price of the 100 and polymarket.com's price, if this reading qualifies. None otherwise."""
    cost = cost_of(row)
    if cost is None or not len(ts_pm):
        return None
    price = reference(ts_pm, px_pm, float(row["ts"]))
    if price is None:
        return None
    if price - cost - e1.fee(cost) < GAP - 1e-9:
        return None
    return cost, price


def signal(rows: list[dict], series: list[tuple[float, float]], listed: float, cut: float) -> dict | None:
    """The purchase: the sixth of the first six five-minute steps in a row that qualify, between 48 hours after the listing and a day before the cut-off."""
    if not series or not rows:
        return None
    ts_pm = np.array([float(p[0]) for p in series])
    px_pm = np.array([float(p[1]) for p in series])
    order = np.argsort(ts_pm, kind="stable")
    ts_pm, px_pm = ts_pm[order], px_pm[order]
    last: dict[int, dict] = {}
    for r in sorted(rows, key=lambda r: float(r["ts"])):
        t = float(r["ts"])
        if listed + AGE <= t <= cut - BEFORE:
            last[int(t // STEP)] = r                       # in time order: the last reading of each step stays
    run, prev = 0, None
    for step in sorted(last):
        q = qualifies(last[step], ts_pm, px_pm)
        run = (run + 1 if prev is not None and step == prev + 1 and run > 0 else 1) if q is not None else 0
        prev = step
        if run >= HOLD:
            cost, price = q
            t = float(last[step]["ts"])
            now = float(px_pm[int(np.searchsorted(ts_pm, t, side="right")) - 1])
            return {"ts": t, "cost": cost, "quote": price, "now": now, "row": last[step]}
    return None


def on_offer(row: dict, limit: float, cap: float) -> tuple[float, float]:
    """How many contracts are on offer at ``limit`` or less, up to ``cap``, and what they cost a contract."""
    return e1.on_offer(row, limit, cap)


def event_row(slug: str, rows: list[dict], terms: dict, settle: float | None, in_event: int, twin: dict | None,
              series: list[tuple[float, float]] | None, since: float = E2_FROM) -> dict | None:
    """One market: whether the rule buys it, at what price, and how it ended."""
    ev = kpi.event_of(slug)
    if ev is None or not rows:
        return None
    event, date = ev
    cut = kpi.cutoff(date, terms.get("reports"))
    listed = terms.get("listed")
    listed = float(listed) if listed is not None and not pd.isna(listed) else np.nan
    first = float(rows[0]["ts"])
    in_time = bool(in_event == 1 and e1.is_eps(slug) and listed >= since and first - listed <= SEEN_WITHIN)
    row = {"slug": slug, "event": event, "report_date": date, "in_event": in_event, "listed": listed, "first": first, "cut": cut,
           "twin": twin.get("slug") if twin else "", "counts": bool(in_time and twin is not None),
           "bought": False, "why_not": "", "bought_at": np.nan, "offer": np.nan, "quote": np.nan, "quote_now": np.nan, "gap": np.nan, "fee": np.nan,
           "settle": settle if settle is not None else np.nan, "gain_result": np.nan, "contracts_1000": np.nan, "offer_1000": np.nan,
           "mid_day_before": np.nan, "quote_day_before": np.nan}
    if twin is None:
        row["why_not"] = "no twin on polymarket.com"
        return row
    if not series:
        row["why_not"] = "no quotes of the twin"
        return row
    if not np.isfinite(listed):
        row["why_not"] = "no listing time"
        return row
    s = signal(rows, series, listed, cut)
    late = e1.last_tight(rows, cut - BEFORE) if float(rows[-1]["ts"]) >= cut - BEFORE else None
    if late is not None:
        row["mid_day_before"] = late[1][2]                 # described: the US middle price a day before the cut-off
        before = [p for t, p in series if t <= cut - BEFORE]
        row["quote_day_before"] = before[-1] if before else np.nan
    if s is None:
        row["why_not"] = "polymarket.com's price never stood 10c above the US one for half an hour" if float(rows[-1]["ts"]) >= cut - BEFORE else "not yet"
        return row
    fee = e1.fee(s["cost"])
    got, avg = on_offer(s["row"], s["quote"] - GAP - 0.03, DESCRIBED_SIZE)       # described: at prices that leave the gap after a fee of at most 3c
    row.update({"bought": True, "bought_at": s["ts"], "offer": s["cost"], "quote": s["quote"], "quote_now": s["now"], "gap": s["quote"] - s["cost"] - fee, "fee": fee,
                "contracts_1000": got, "offer_1000": avg})
    if settle is not None:
        row["gain_result"] = settle - s["cost"] - fee
    return row


def purchases(events: pd.DataFrame) -> pd.DataFrame:
    """Every purchase the rule makes on a market that counts, finished or not."""
    if not len(events):
        return events
    return events[events["counts"] & events["bought"]].sort_values(["report_date", "event"])


def by_week(done: pd.DataFrame) -> pd.Series:
    """What the purchases of each week of report dates made at the results, a contract: one number a week."""
    return done["gain_result"].groupby(done["report_date"].map(e1.week_of)).mean()


def judged(buys: pd.DataFrame, now: float) -> tuple[pd.DataFrame | None, str]:
    """The purchases test E2 is read on, or None and the reason it cannot be read yet.

    Report dates are taken in order, and the test is read on the dates up to
    and including the first at which the count is reached: 40 purchases on
    10 report dates in 6 weeks. It waits while a purchase of those dates has
    no result yet. From 15 June 2027 it is read on what there is, if that is
    at least 25 purchases on 8 dates in 5 weeks.
    """
    done = buys[buys["gain_result"].notna()] if len(buys) else buys
    n, dates = len(done), done["report_date"].nunique() if len(done) else 0
    weeks = done["report_date"].map(e1.week_of).nunique() if n else 0
    short = f"{n} purchases with their result on {dates} report dates in {weeks} weeks; {E2_EVENTS} on {E2_DATES} in {E2_WEEKS} are asked for"
    count, seen = 0, set()
    for i, date in enumerate(sorted(done["report_date"].unique()) if n else [], start=1):
        count += int((done["report_date"] == date).sum())
        seen.add(e1.week_of(date))
        if count >= E2_EVENTS and i >= E2_DATES and len(seen) >= E2_WEEKS:
            open_ = buys[(buys["report_date"] <= date) & buys["gain_result"].isna()]
            if len(open_):
                return None, f"{short}; the count is reached on {date}, and {len(open_)} purchases of the dates up to it have no result yet"
            return done[done["report_date"] <= date], ""
    if now >= E2_LAST:
        if n >= E2_EVENTS_LATE and dates >= E2_DATES_LATE and weeks >= E2_WEEKS_LATE:
            return done, ""
        return None, (f"{short}; it is past 15 June 2027 and fewer than {E2_EVENTS_LATE} on {E2_DATES_LATE} in {E2_WEEKS_LATE} weeks are in: "
                      "the test ends without a verdict")
    return None, short


def verdict(events: pd.DataFrame, now: float) -> str:
    """The bar of docs/13, section 10: 8c a contract at the results, with t of 2.58 by purchase and of 2 by week."""
    j, why = judged(purchases(events), now)
    if j is None:
        return ("ENDED WITHOUT A VERDICT: " if "ends without a verdict" in why else "NOT YET JUDGED: ") + why
    mean, t = j["gain_result"].mean(), e1.t_of(j["gain_result"])
    weeks = by_week(j)
    t_week = e1.t_of(weeks)
    ok = bool(mean >= E2_NET and t >= E2_T and t_week >= E2_T_WEEK)
    return (f"{'PASSES' if ok else 'DOES NOT PASS'}: {len(j)} purchases on {j['report_date'].nunique()} report dates in {len(weeks)} weeks; "
            f"held to the result {100 * mean:+.1f}c a contract (at least {100 * E2_NET:g}c asked), t {t:.2f} by purchase (at least {E2_T:g} asked) "
            f"and {t_week:.2f} by week (at least {E2_T_WEEK:g} asked); {int((j['settle'] == 1).sum())} of {len(j)} paid")


# ------------------------------------------------------------------ public data of both exchanges, no key


def fetch_catalogue(closed: bool = True) -> list[dict]:
    """polymarket.com's markets on quarterly earnings per share, the open ones and with ``closed`` the closed ones, with the token of "yes"."""
    from kht.api.http import Http
    from kht.api.polymarket import Polymarket, parse_json_list

    pm = Polymarket(Http(rate_per_host={"gamma-api.polymarket.com": 3}))
    out: list[dict] = []
    for state in ("false", "true") if closed else ("false",):
        for e in pm.iter_events(tag_slug="earnings", closed=state, limit=100):
            for m in e.get("markets") or []:
                slug = m.get("slug") or ""
                if pm_parts(slug) is None:
                    continue
                outcomes = [str(o).lower() for o in parse_json_list(m.get("outcomes"))]
                tokens = parse_json_list(m.get("clobTokenIds"))
                if "yes" in outcomes and len(tokens) == len(outcomes):
                    out.append({"slug": slug, "token": str(tokens[outcomes.index("yes")])})
    return out


def fetch_series(token: str, start: float, end: float) -> list[tuple[float, float]]:
    """polymarket.com's quoted price of a token in five-minute steps."""
    from kht.api.http import Http
    from kht.api.polymarket import Polymarket

    pm = Polymarket(Http(rate_per_host={"clob.polymarket.com": 3}))
    return [(float(t), float(p)) for t, p in pm.prices_history_range(token, int(start), int(end), int(STEP))]


def fetch_rules(slug: str) -> str:
    """The rules of a US market, as its public page gives them."""
    from kht.api.http import Http
    from kht.api.polymarket_us import PolymarketUS

    m = PolymarketUS(Http(rate_per_host={"gateway.polymarket.us": 3})).market(slug)
    m = m.get("market", m) if isinstance(m, dict) else {}
    return str(m.get("description") or "")


def load_series(path: Path) -> list[tuple[float, float]]:
    if not path.exists():
        return []
    d = pd.read_csv(path)
    return list(zip(d["ts"].astype(float), d["price"].astype(float)))


def merged(have: list[tuple[float, float]], new: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Stored quotes and newly read ones, in time order. A quote already stored stays as it was first read."""
    quotes = {float(t): float(v) for t, v in new}
    quotes.update({float(t): float(v) for t, v in have})
    return sorted(quotes.items())


def load_markets(state: Path) -> pd.DataFrame:
    """What the recorder noted of each market: the fullest description, without the books."""
    found = [pd.read_csv(f) for f in sorted(state.glob("runs/*/markets.csv"))]
    found = [x for x in found if len(x)]
    if not found:
        return pd.DataFrame()
    return pd.concat(found, ignore_index=True).sort_values("first_seen").groupby("slug", as_index=False).last()


def one_question(terms: dict) -> list[str]:
    """The markets on earnings per share that are the only market of their event."""
    per_event: dict[str, int] = {}
    for s in terms:
        k = kpi.event_of(s)
        if k is not None:
            per_event[k[0]] = per_event.get(k[0], 0) + 1
    return [s for s in sorted(terms) if kpi.event_of(s) is not None and per_event[kpi.event_of(s)[0]] == 1 and e1.is_eps(s)]


def wanted(mine: list[str], terms: dict, twins: dict, now: float) -> list[str]:
    """The markets a twin is still looked for: none is known, and the cut-off is not more than 45 days past."""
    return [s for s in mine if s not in twins and now <= kpi.cutoff(kpi.event_of(s)[1], terms[s].get("reports")) + LOOK]


def window(have: list[tuple[float, float]], first_seen: float, cut: float, now: float) -> tuple[float, float] | None:
    """The span of quotes still to read for a twin, or None if there is nothing to read.

    Quotes are read from thirty days before the US market was first seen up
    to its cut-off. A twin whose quotes reach the cut-off is finished, and
    so is one whose cut-off is five days past; where nothing at all is
    stored yet, it is tried until 45 days past.
    """
    end = min(now, cut)
    if have:
        if have[-1][0] >= end - FRESH or now > cut + KEEP:
            return None
        return have[-1][0], end + STEP
    if now > cut + GIVE_UP:
        return None
    return first_seen - BACK, end + STEP


def keep(terms: dict, mine: list[str], out: Path, now: float, say, rules=fetch_rules, catalogue=fetch_catalogue, quotes=fetch_series) -> dict:
    """Find the twins of the US markets and store their quotes while polymarket.com still serves them in five-minute steps."""
    (out / "e2_pm").mkdir(parents=True, exist_ok=True)
    twins_path = out / "e2_twins.csv"
    twins = pd.read_csv(twins_path, dtype=str).set_index("slug").to_dict("index") if twins_path.exists() else {}
    look = wanted(mine, terms, twins, now)
    if look:
        cut_of = lambda s: kpi.cutoff(kpi.event_of(s)[1], terms[s].get("reports"))
        try:
            listed = catalogue(any(cut_of(s) < now + 86_400.0 for s in look))     # a twin of a market near or past its cut-off may have closed
        except Exception as ex:
            say(f"   could not read polymarket.com's list of markets: {type(ex).__name__}")
            listed = []
        for s in look if listed else []:
            try:
                basis = us_basis(rules(s))
            except Exception as ex:
                say(f"   could not read the rules of {s}: {type(ex).__name__}")
                continue
            t = find_twin(s, listed, basis)
            if t is not None:
                twins[s] = {"twin": t["slug"], "token": t["token"], "basis": basis}
        if twins:
            pd.DataFrame([{"slug": s, **v} for s, v in sorted(twins.items())]).to_csv(twins_path, index=False)
    for s in mine:
        if s not in twins:
            continue
        path = out / "e2_pm" / f"{s}.csv.gz"
        have = load_series(path)
        span = window(have, float(terms[s]["first_seen"]), kpi.cutoff(kpi.event_of(s)[1], terms[s].get("reports")), now)
        if span is None:
            continue
        try:
            new = quotes(str(twins[s]["token"]), span[0], span[1])
        except Exception as ex:                            # what is stored stays, and the next run tries again
            say(f"   could not read polymarket.com's quotes for {s}: {type(ex).__name__}")
            continue
        both = merged(have, new)
        if len(both) > len(have):
            pd.DataFrame(both, columns=["ts", "price"]).to_csv(path, index=False)
    return twins


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", default=str(ROOT / "state" / "us-kpi"))
    ap.add_argument("--settle", action="store_true", help="read polymarket.com's public prices and how finished markets settled")
    ap.add_argument("--keep", action="store_true", help="find the twins and store their quotes, and score nothing")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()
    state, out = Path(args.state), Path(args.out)
    now = pd.Timestamp.now(tz="UTC").timestamp()
    lines: list[str] = []

    def say(text: str = "") -> None:
        print(text)
        lines.append(text)

    if args.keep:
        m = load_markets(state)
        terms = m.set_index("slug").to_dict("index") if len(m) else {}
        mine = one_question(terms)
        twins = keep(terms, mine, out, now, say)
        stored = sum((out / "e2_pm" / f"{s}.csv.gz").exists() for s in mine if s in twins)
        say(f"{len(mine)} markets of one question on earnings per share; {sum(s in twins for s in mine)} with a twin on polymarket.com; quotes stored for {stored}")
        return 0
    b, m = top.load(state)
    say('Test E2: "yes" on Polymarket US where polymarket.com prices the same earnings question higher (docs/13_round_six.md, section 10)')
    say(f"scored {pd.Timestamp.now(tz='UTC'):%d %B %Y, %H:%M} UTC. A paper account. No order was placed.")
    if not len(b) or not len(m):
        say("nothing recorded yet")
        (out / "e2_summary.txt").write_text("\n".join(lines) + "\n")
        return 0
    terms = m.set_index("slug").to_dict("index")
    closed = [s for s, g in b.groupby("slug") if (g["state"] != "OPEN").any()]
    settle = top.settlements(state, closed, args.settle)
    read = set(b["slug"].unique())
    mine = [s for s in one_question(terms) if s in read]
    twins_path = out / "e2_twins.csv"
    if args.settle:
        twins = keep(terms, mine, out, now, say)
    else:
        twins = pd.read_csv(twins_path, dtype=str).set_index("slug").to_dict("index") if twins_path.exists() else {}
    rows = []
    for slug in mine:
        g = b[b["slug"] == slug].sort_values("ts", kind="stable")
        y = float(settle[slug]) if slug in settle.index else None
        twin = {"slug": twins[slug]["twin"], "token": twins[slug]["token"]} if slug in twins else None
        series = load_series(out / "e2_pm" / f"{slug}.csv.gz") if twin else None
        row = event_row(slug, g.to_dict("records"), terms[slug], y, 1, twin, series)
        if row is not None:
            rows.append(row)
    events = pd.DataFrame(rows)
    if not len(events):
        say("no earnings market of one question recorded yet")
        (out / "e2_summary.txt").write_text("\n".join(lines) + "\n")
        return 0
    events = events.sort_values(["report_date", "event"])
    events.round(4).to_csv(out / "e2_events.csv", index=False)
    when = lambda s: pd.to_datetime(s, unit="s").dt.strftime("%d %b %H:%M")
    show = events.assign(listed_utc=when(events["listed"]), bought_utc=when(events["bought_at"]))
    cols = ["event", "listed_utc", "bought", "why_not", "bought_utc", "offer", "quote", "gap", "settle", "gain_result", "mid_day_before", "quote_day_before"]
    in_time = show[(show["listed"] >= E2_FROM) & (show["first"] - show["listed"] <= SEEN_WITHIN)]
    say()
    say(f"markets listed from {pd.Timestamp(E2_FROM, unit='s'):%d %B %Y, %H:%M} UTC and first read within six hours: {len(in_time)}; with a twin on polymarket.com: {int(in_time['counts'].sum())}")
    say(in_time[cols].round(3).to_string(index=False) if len(in_time) else "   none listed yet")
    buys = purchases(events)
    done = buys[buys["gain_result"].notna()] if len(buys) else buys
    if len(buys):
        say()
        say(f"purchases so far: {len(buys)}; with their result: {len(done)} on {done['report_date'].nunique() if len(done) else 0} report dates")
    if len(done):
        weeks = by_week(done)
        say(f"   held to the result {100 * done['gain_result'].mean():+.1f}c a contract (t {e1.t_of(done['gain_result']):.2f}), {int((done['settle'] == 1).sum())} of {len(done)} paid; "
            f"paid {100 * done['offer'].mean():.1f}c on average where polymarket.com said {100 * done['quote'].mean():.1f}c")
        say(f"   each week of report dates counting once: {len(weeks)} weeks, {100 * weeks.mean():+.1f}c, t {e1.t_of(weeks):.2f}")
        say(f"   described, up to {DESCRIBED_SIZE} contracts at prices that leave the gap: {done['contracts_1000'].sum():,.0f} contracts, "
            f"${(done['contracts_1000'] * (done['settle'] - done['offer_1000'] - done['offer_1000'].map(e1.fee))).sum():,.2f} held to the result")
    say()
    say("Verdict by the bar fixed in advance: " + verdict(events, now))
    before = show[~show.index.isin(in_time.index)]
    if len(before):
        say()
        say("described and not counted: the markets of one question listed before the rule was fixed, or first read more than six hours after their listing")
        say(before[cols].round(3).to_string(index=False))
        b2 = before[before["bought"] & before["gain_result"].notna()]
        if len(b2):
            say(f"   of these the rule would have bought {len(b2)}: {int((b2['settle'] == 1).sum())} paid; held to the result {100 * b2['gain_result'].mean():+.1f}c a contract; "
                f"paid {100 * b2['offer'].mean():.1f}c where polymarket.com said {100 * b2['quote'].mean():.1f}c. These are the events the rule was drawn from and prove nothing.")
    (out / "e2_summary.txt").write_text("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
