"""Test E2: "yes" on Polymarket US where polymarket.com prices the same earnings question higher (scripts/us_twin_score.py)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

spec = importlib.util.spec_from_file_location("us_twin_score", Path(__file__).resolve().parents[1] / "scripts" / "us_twin_score.py")
score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)

MARKET = "kpic-abcd-q4eps-2027-02-03-above-1pt25"
CUT = score.kpi.cutoff("2027-02-03", "after")            # 15:00 US Eastern on the day of the report
HOUR, DAY, STEP = 3600.0, 86_400.0, 300.0
LISTED = (CUT - 10 * DAY) // STEP * STEP                 # late January 2027, on a five-minute mark
TERMS = {"reports": "after", "listed": LISTED}
TWIN = {"slug": "abcd-quarterly-earnings-nongaap-eps-02-03-2027-1pt25", "token": "123"}


def reading(ts, bids="0.53:900", asks="0.55:900", state="OPEN"):
    return {"ts": ts, "slug": MARKET, "state": state, "bids": bids, "asks": asks}


def book(start, steps, **kw):
    """One reading in each of ``steps`` five-minute steps from ``start``."""
    return [reading(start + i * STEP + 60.0, **kw) for i in range(steps)]


def quotes(price, start=LISTED, end=CUT, every=STEP):
    """polymarket.com's quote of the twin: ``price`` every five minutes from ``start`` to ``end``."""
    return [(float(t), price) for t in np.arange(start, end, every)]


def test_the_figure_in_a_name_is_read_as_a_number():
    assert score.line_value("0pt95") == pytest.approx(0.95)
    assert score.line_value("neg0pt61") == pytest.approx(-0.61)
    assert score.line_value("1pt7") == pytest.approx(1.7)
    assert score.line_value("5") == 5.0
    assert score.line_value("2pt35b") is None and score.line_value("") is None


def test_the_names_of_both_exchanges_are_taken_apart():
    assert score.us_parts("kpic-crwd-q3eps-2026-12-01-above-0pt32") == ("crwd", "2026-12-01", pytest.approx(0.32))
    assert score.us_parts("kpic-brk-b-q4eps-2027-02-27-above-5pt10") == ("brk-b", "2027-02-27", pytest.approx(5.10))
    assert score.us_parts("kpic-crwv-q4eps-2027-02-25-above-neg0pt61")[2] == pytest.approx(-0.61)
    assert score.us_parts("kpic-intu-q1oerev-2026-11-19-above-2pt35b") is None
    assert score.pm_parts("gis-quarterly-earnings-nongaap-eps-12-15-2026-0pt95") == ("gis", "2026-12-15", pytest.approx(0.95), "nongaap")
    assert score.pm_parts("unfi-quarterly-earnings-nongaap-eps-2025-09-30-neg0pt18") == ("unfi", "2025-09-30", pytest.approx(-0.18), "nongaap")
    assert score.pm_parts("cost-quarterly-earnings-gaap-eps-12-10-2026-5pt02")[3] == "gaap"
    assert score.pm_parts("will-cash-beat-earnings-estimate-2025-09-19-1pt29") is None
    assert score.pm_parts("gis-quarterly-earnings-nongaap-eps-13-45-2026-0pt95") is None            # not a date


RULES = ("This market will settle to Yes if General Mills (GIS) reports Non-GAAP earnings per share (EPS) above $0.95 for the second quarter. "
         "Outcome sourced from the company's official earnings documents. Non-GAAP EPS refers to diluted Non-GAAP EPS; GAAP figures are not used.")


def test_the_basis_is_read_from_the_first_sentence_of_the_us_rules():
    assert score.us_basis(RULES) == "nongaap"
    assert score.us_basis("This market will settle to Yes if Cintas (CTAS) reports GAAP earnings per share (EPS) above $1.39.") == "gaap"
    assert score.us_basis("... if CoreWeave (CRWV) reports  gaap  earnings\nper share (EPS) above -$0.61 ...") == "gaap"
    assert score.us_basis("Will the company beat its earnings? Non-GAAP figures count.") is None            # the sentence is not there
    assert score.us_basis("") is None and score.us_basis(None) is None


def test_a_twin_is_the_same_company_figure_and_basis_with_a_date_at_most_six_days_away():
    catalogue = [{"slug": "gis-quarterly-earnings-nongaap-eps-12-15-2026-0pt95", "token": "1"},
                 {"slug": "gis-quarterly-earnings-nongaap-eps-09-17-2026-0pt95", "token": "2"},       # the same figure a quarter earlier
                 {"slug": "gis-quarterly-earnings-nongaap-eps-12-17-2026-0pt90", "token": "3"},       # another figure
                 {"slug": "gisx-quarterly-earnings-nongaap-eps-12-17-2026-0pt95", "token": "4"},      # another company
                 {"slug": "gis-quarterly-earnings-gaap-eps-12-17-2026-0pt95", "token": "6"}]          # another basis
    us = "kpic-gis-q2eps-2026-12-17-above-0pt95"
    assert score.find_twin(us, catalogue, "nongaap")["token"] == "1"
    assert score.find_twin(us, catalogue, "gaap")["token"] == "6"
    assert score.find_twin(us, catalogue, None) is None                                                  # the US rules name no basis: no twin
    assert score.find_twin("kpic-gis-q2eps-2026-12-25-above-0pt95", catalogue[:4], "nongaap") is None    # ten days away
    nearer = catalogue + [{"slug": "gis-quarterly-earnings-nongaap-eps-12-17-2026-0pt950", "token": "5"}]
    assert score.find_twin(us, nearer, "nongaap")["token"] == "5"                                        # the nearest date, the figure compared as a number
    assert score.find_twin(us, [{"slug": catalogue[0]["slug"], "token": ""}], "nongaap") is None
    assert score.find_twin("kpic-gis-q2rev-2026-12-17-above-4pt5b", catalogue, "nongaap") is None


def test_quotes_are_stored_as_first_read_and_only_added_to():
    have = [(300.0, 0.70), (600.0, 0.71)]
    assert score.merged(have, [(600.0, 0.99), (900.0, 0.72)]) == [(300.0, 0.70), (600.0, 0.71), (900.0, 0.72)]
    assert score.merged([], [(900.0, 0.72), (300.0, 0.70)]) == [(300.0, 0.70), (900.0, 0.72)]
    assert score.merged(have, []) == have


def test_quotes_are_read_from_thirty_days_before_to_the_cut_off_and_then_no_more():
    seen, cut = 1_000_000.0, 2_000_000.0
    assert score.window([], seen, cut, now=1_500_000.0) == (seen - 30 * DAY, 1_500_000.0 + STEP)
    assert score.window([(1_400_000.0, 0.7)], seen, cut, now=1_500_000.0) == (1_400_000.0, 1_500_000.0 + STEP)
    assert score.window([(1_499_000.0, 0.7)], seen, cut, now=1_500_000.0) is None                         # read within the hour
    assert score.window([(1_999_000.0, 0.7)], seen, cut, now=cut + DAY) is None                           # the quotes reach the cut-off
    assert score.window([(1_700_000.0, 0.7)], seen, cut, now=cut + 4 * DAY) == (1_700_000.0, cut + STEP)  # the twin closed early: tried for five days
    assert score.window([(1_700_000.0, 0.7)], seen, cut, now=cut + 6 * DAY) is None
    assert score.window([], seen, cut, now=cut + 40 * DAY) == (seen - 30 * DAY, cut + STEP)               # nothing stored: tried for 45 days
    assert score.window([], seen, cut, now=cut + 46 * DAY) is None


def test_twins_are_found_and_their_quotes_kept_without_reading_twice(tmp_path):
    other = "kpic-wxyz-q4eps-2027-02-03-above-2pt50"
    terms = {MARKET: {"reports": "after", "listed": LISTED, "first_seen": LISTED + HOUR},
             other: {"reports": "after", "listed": LISTED, "first_seen": LISTED + HOUR},
             "kpic-two-q4eps-2027-02-03-above-1pt00": {"reports": "after", "listed": LISTED, "first_seen": LISTED},
             "kpic-two-q4eps-2027-02-03-above-1pt10": {"reports": "after", "listed": LISTED, "first_seen": LISTED}}
    mine = score.one_question(terms)
    assert mine == [MARKET, other]                                                                         # the event of two markets is left out
    calls = {"rules": [], "catalogue": [], "quotes": []}

    def rules(slug):
        calls["rules"].append(slug)
        return RULES

    def catalogue(closed):
        calls["catalogue"].append(closed)
        return [dict(TWIN)]

    def quotes(token, start, end):
        calls["quotes"].append((token, start, end))
        return [(t, 0.70) for t in np.arange(start // STEP * STEP + STEP, end, STEP)]

    said = []
    now = LISTED + 2 * DAY
    twins = score.keep(terms, mine, tmp_path, now, said.append, rules, catalogue, quotes)
    assert list(twins) == [MARKET] and twins[MARKET] == {"twin": TWIN["slug"], "token": "123", "basis": "nongaap"}
    assert calls["catalogue"] == [False] and calls["rules"] == [MARKET, other]                            # open markets are enough this early
    assert calls["quotes"] == [("123", LISTED + HOUR - 30 * DAY, now + STEP)]
    stored = score.load_series(tmp_path / "e2_pm" / f"{MARKET}.csv.gz")
    assert stored[-1][0] == now and len(stored) == 32 * 288 - 12
    twins = score.keep(terms, mine, tmp_path, now + 600.0, said.append, rules, catalogue, quotes)          # ten minutes later: nothing to read for the twin
    assert len(calls["quotes"]) == 1 and calls["rules"][2:] == [other] and twins[MARKET]["token"] == "123"
    twins = score.keep(terms, mine, tmp_path, now + DAY, said.append, rules, catalogue, quotes)            # a day later: only the day is read
    assert calls["quotes"][-1] == ("123", now, now + DAY + STEP)
    assert len(score.load_series(tmp_path / "e2_pm" / f"{MARKET}.csv.gz")) == len(stored) + 288
    assert score.wanted(mine, terms, twins, CUT + 44 * DAY) == [other] and score.wanted(mine, terms, twins, CUT + 46 * DAY) == []
    assert said == []


def test_a_failed_read_leaves_what_is_stored(tmp_path):
    terms = {MARKET: {"reports": "after", "listed": LISTED, "first_seen": LISTED + HOUR}}
    said = []

    def broken(*a):
        raise RuntimeError("no network")

    assert score.keep(terms, [MARKET], tmp_path, LISTED + DAY, said.append, lambda s: RULES, broken, broken) == {}
    assert len(said) == 1 and "list of markets" in said[0]
    good = lambda token, start, end: [(LISTED, 0.80), (LISTED + STEP, 0.81)]
    score.keep(terms, [MARKET], tmp_path, LISTED + DAY, said.append, lambda s: RULES, lambda closed: [dict(TWIN)], good)
    twins = score.keep(terms, [MARKET], tmp_path, LISTED + 2 * DAY, said.append, lambda s: RULES, broken, broken)
    assert twins[MARKET]["twin"] == TWIN["slug"] and "quotes" in said[-1]
    assert score.load_series(tmp_path / "e2_pm" / f"{MARKET}.csv.gz") == [(LISTED, 0.80), (LISTED + STEP, 0.81)]


def test_the_price_of_the_larger_exchange_is_the_median_of_its_last_day():
    ts = np.arange(LISTED, LISTED + 4 * DAY, STEP)
    px = np.where(ts < LISTED + 2 * DAY, 0.50, 0.70)
    assert score.reference(ts, px, LISTED + 47 * HOUR) is None                                          # the twin is not two days old
    assert score.reference(ts, px, LISTED + 48 * HOUR) == pytest.approx(0.50)
    assert score.reference(ts, px, LISTED + 59 * HOUR) == pytest.approx(0.50)                           # eleven hours at 70c: the median is still 50c
    assert score.reference(ts, px, LISTED + 61 * HOUR) == pytest.approx(0.70)
    blips = px.copy()
    blips[(ts > LISTED + 80 * HOUR) & (ts < LISTED + 84 * HOUR)] = 0.49                                 # four hours with an empty book
    assert score.reference(ts, blips, LISTED + 90 * HOUR) == pytest.approx(0.70)
    assert score.reference(ts, px, LISTED + 4 * DAY + 30 * 60.0) == pytest.approx(0.70)                 # the latest quote is half an hour old
    assert score.reference(ts, px, LISTED + 4 * DAY + 2 * HOUR) is None                                 # and here two hours
    thin = ts[::3]                                                                                      # a quote every quarter of an hour: 96 in a day
    assert score.reference(thin, px[::3], LISTED + 90 * HOUR) is None
    half = ts[::2]                                                                                      # every ten minutes: 144 in a day
    assert score.reference(half, px[::2], LISTED + 90 * HOUR) == pytest.approx(0.70)


def test_six_steps_in_a_row_ten_cents_under_the_larger_exchange_are_bought():
    start = LISTED + 3 * DAY
    s = score.signal(book(start, 8), quotes(0.70), LISTED, CUT)
    assert s["ts"] == start + 5 * STEP + 60.0                                                          # the sixth step
    assert s["cost"] == pytest.approx(0.55) and s["quote"] == pytest.approx(0.70) and s["now"] == pytest.approx(0.70)
    seen = [reading(LISTED + HOUR)] + book(start, 8)                                                   # read from an hour after the listing
    row = score.event_row(MARKET, seen, TERMS, 1.0, 1, TWIN, quotes(0.70))
    assert row["counts"] and row["bought"] and row["bought_at"] == start + 5 * STEP + 60.0
    assert row["fee"] == pytest.approx(0.11 * 0.55 * 0.45)
    assert row["gap"] == pytest.approx(0.70 - 0.55 - 0.11 * 0.55 * 0.45)
    assert row["gain_result"] == pytest.approx(1.0 - 0.55 - 0.11 * 0.55 * 0.45)
    lost = score.event_row(MARKET, seen, TERMS, 0.0, 1, TWIN, quotes(0.70))
    assert lost["gain_result"] == pytest.approx(-0.55 - 0.11 * 0.55 * 0.45)


def test_the_gap_is_counted_after_the_fee_and_must_be_ten_cents():
    start = LISTED + 3 * DAY
    assert score.signal(book(start, 8), quotes(0.67), LISTED, CUT) is None                              # 12c before the fee, 9.3c after
    assert score.signal(book(start, 8), quotes(0.68), LISTED, CUT) is not None                          # 10.3c after the fee
    wide = score.signal(book(start, 8, bids="0.12:900", asks="0.55:900"), quotes(0.70), LISTED, CUT)   # the bids play no part
    assert wide["cost"] == pytest.approx(0.55)
    deep = score.signal(book(start, 8, asks="0.40:2;0.55:58;0.65:900"), quotes(0.75), LISTED, CUT)     # the hundred cheapest, however far apart
    assert deep["cost"] == pytest.approx((2 * 0.40 + 58 * 0.55 + 40 * 0.65) / 100)
    assert score.signal(book(start, 8, asks="0.40:2;0.55:58;0.65:900"), quotes(0.70), LISTED, CUT) is None          # 58.7c and the fee: 8.6c under
    assert score.signal(book(start, 8, asks="0.55:60"), quotes(0.90), LISTED, CUT) is None                          # a hundred are not on offer
    assert score.signal(book(start, 8, asks=""), quotes(0.90), LISTED, CUT) is None
    assert score.signal(book(start, 8, state="SUSPENDED"), quotes(0.90), LISTED, CUT) is None
    assert score.signal(book(start, 8), [], LISTED, CUT) is None


def test_five_steps_are_not_enough_and_a_break_starts_the_count_again():
    start = LISTED + 3 * DAY
    assert score.signal(book(start, 5), quotes(0.70), LISTED, CUT) is None
    rows = book(start, 5) + [reading(start + 5 * STEP + 60.0, asks="0.65:900", bids="0.63:900")] + book(start + 6 * STEP, 6)
    s = score.signal(rows, quotes(0.70), LISTED, CUT)
    assert s["ts"] == start + 11 * STEP + 60.0                                                         # six in a row after the break
    gap = book(start, 5) + book(start + 6 * STEP, 5)                                                   # a step with no reading in between
    assert score.signal(gap, quotes(0.70), LISTED, CUT) is None
    twice = sorted(book(start, 6) + [reading(start + 5 * STEP + 200.0, asks="0.69:900", bids="0.67:900")], key=lambda r: r["ts"])
    assert score.signal(twice, quotes(0.70), LISTED, CUT) is None                                      # the last reading of a step is the one that counts


def test_a_jump_of_the_larger_exchange_is_not_followed_until_it_has_stood_half_a_day():
    start = LISTED + 3 * DAY
    jump = quotes(0.56, end=start) + quotes(0.90, start=start)                                          # news: the twin goes from 56c to 90c
    assert score.signal(book(start, 12 * 11), jump, LISTED, CUT) is None                               # eleven hours on, the median is still 56c
    s = score.signal(book(start, 12 * 13), jump, LISTED, CUT)
    assert start + 12 * HOUR <= s["ts"] <= start + 12.6 * HOUR and s["quote"] == pytest.approx(0.90)
    spike = quotes(0.56, end=start) + quotes(0.90, start=start, end=start + 2 * HOUR) + quotes(0.56, start=start + 2 * HOUR)
    assert score.signal(book(start, 12 * 30), spike, LISTED, CUT) is None                               # two hours at 90c move nothing


def test_nothing_is_bought_in_the_first_two_days_or_the_last():
    early = LISTED + 30 * HOUR
    assert score.signal(book(early, 8), quotes(0.70, start=LISTED - 3 * DAY), LISTED, CUT) is None      # the US market is 30 hours old
    young = quotes(0.70, start=LISTED + 2 * DAY)                                                        # the twin was first quoted two days after the listing
    assert score.signal(book(LISTED + 3 * DAY, 8), young, LISTED, CUT) is None                          # and is a day old here
    assert score.signal(book(LISTED + 4 * DAY + HOUR, 8), young, LISTED, CUT) is not None
    late = CUT - 3 * HOUR
    assert score.signal(book(late, 8), quotes(0.70), LISTED, CUT) is None
    edge = LISTED + 2 * DAY - 3 * STEP                                                                  # three steps before the two days are over, five after
    s = score.signal(book(edge, 12), quotes(0.70, start=LISTED - 3 * DAY), LISTED, CUT)
    assert s["ts"] == LISTED + 2 * DAY + 5 * STEP + 60.0                                                # the count starts when they are over


def test_the_first_purchase_is_the_only_one():
    start = LISTED + 3 * DAY
    rows = book(start, 8) + book(start + DAY, 8, bids="0.33:900", asks="0.35:900")
    assert score.signal(rows, quotes(0.70), LISTED, CUT)["cost"] == pytest.approx(0.55)


def test_a_market_counts_only_if_listed_after_the_rule_read_from_the_start_and_twinned():
    start = LISTED + 3 * DAY
    rows = [reading(LISTED + HOUR)] + book(start, 8)
    q = quotes(0.70)
    assert score.event_row(MARKET, rows, TERMS, None, 1, TWIN, q)["counts"]
    none = score.event_row(MARKET, rows, TERMS, None, 1, None, None)
    assert not none["counts"] and not none["bought"] and none["why_not"] == "no twin on polymarket.com"
    assert not score.event_row(MARKET, rows, TERMS, None, 3, TWIN, q)["counts"]                         # one of several markets
    early = {"reports": "after", "listed": score.E2_FROM - 60.0}
    assert not score.event_row(MARKET, [reading(score.E2_FROM), reading(score.E2_FROM + HOUR)], early, None, 1, TWIN, q)["counts"]
    late_start = [dict(r, ts=r["ts"] + 8 * HOUR) for r in rows]                                         # first read nine hours after the listing
    assert not score.event_row(MARKET, late_start, TERMS, None, 1, TWIN, q)["counts"]
    assert not score.event_row(MARKET, rows, {"reports": "after", "listed": None}, None, 1, TWIN, q)["counts"]
    quiet = score.event_row(MARKET, rows + [reading(CUT - HOUR)], TERMS, None, 1, TWIN, quotes(0.58))
    assert quiet["counts"] and not quiet["bought"] and quiet["why_not"].startswith("polymarket.com's price never stood")
    waiting = score.event_row(MARKET, rows, TERMS, None, 1, TWIN, quotes(0.58))
    assert waiting["why_not"] == "not yet"
    assert score.event_row(MARKET, rows, TERMS, None, 1, TWIN, [])["why_not"] == "no quotes of the twin"


def spread(n, per=4):
    """Report dates four days apart from 25 January 2027, ``per`` purchases on each: the first ten dates fall in six weeks, the first eight in five."""
    return [(pd.Timestamp("2027-01-25") + pd.Timedelta(days=4 * (i // per))).strftime("%Y-%m-%d") for i in range(n)]


def table(gains, dates=None, counts=True, bought=True):
    n = len(gains)
    dates = dates or spread(n)
    return pd.DataFrame({"event": [f"e{i:03d}-q4eps-{dates[i]}" for i in range(n)], "report_date": dates, "counts": counts, "bought": bought,
                         "gain_result": gains, "settle": [1.0 if g > 0 else 0.0 for g in gains]})


FOUR_IN_FIVE = [0.45, 0.45, 0.45, -0.55, 0.45]                                                          # at 55c with the fee: +25c a contract


def test_it_is_not_read_before_forty_purchases_on_ten_dates_in_six_weeks():
    assert score.verdict(table([0.40, -0.55] * 10), now=0.0).startswith("NOT YET JUDGED: 20 purchases")
    crowded = table(FOUR_IN_FIVE * 9, dates=spread(45, per=5))                                           # nine dates in five weeks
    assert score.verdict(crowded, now=0.0).startswith("NOT YET JUDGED: 45 purchases with their result on 9 report dates in 5 weeks")
    assert score.verdict(table(FOUR_IN_FIVE * 8), now=0.0).startswith("PASSES: 40 purchases on 10 report dates in 6 weeks")
    assert score.verdict(table(FOUR_IN_FIVE * 10, dates=spread(50, per=5)), now=0.0).startswith("PASSES: 50 purchases on 10 report dates in 6 weeks")


def test_it_passes_only_with_8c_at_the_results_and_both_t():
    assert score.verdict(table(FOUR_IN_FIVE * 8), now=0.0).startswith("PASSES")
    fair = table([0.45, -0.55, 0.45, -0.55, 0.45] * 8)                                                  # three in five: +5c
    assert score.verdict(fair, now=0.0).startswith("DOES NOT PASS")
    noisy = table([0.45, -0.55, 0.45, 0.45, -0.55] * 3 + FOUR_IN_FIVE * 5)                               # 29 of 40 paid: +17.5c, and a t under 2.58
    assert noisy["gain_result"].mean() >= 0.08 and score.e1.t_of(noisy["gain_result"]) < 2.58 and score.verdict(noisy, now=0.0).startswith("DOES NOT PASS")
    weekly = table([0.45] * 24 + [-0.55] * 4 + [0.45] * 8 + [-0.55] * 4)                                 # 32 of 40 paid, and two whole weeks lost
    weeks = score.by_week(weekly)
    assert weekly["gain_result"].mean() >= 0.08 and score.e1.t_of(weekly["gain_result"]) >= 2.58 and len(weeks) == 6
    assert score.e1.t_of(weeks) < 2.0 and score.verdict(weekly, now=0.0).startswith("DOES NOT PASS")       # by purchase it would pass; the weeks do not agree


def test_it_waits_for_the_results_of_the_dates_it_is_read_on():
    t = table(FOUR_IN_FIVE * 9)
    t.loc[7, "gain_result"] = np.nan                                                                    # an early purchase has not settled
    assert "have no result yet" in score.verdict(t, now=0.0)
    t = table(FOUR_IN_FIVE * 9)
    t.loc[42, "gain_result"] = np.nan                                                                   # one after the count does not hold it up
    assert score.verdict(t, now=0.0).startswith("PASSES: 40 purchases")
    assert score.verdict(table([0.45] * 40, counts=False), now=0.0).startswith("NOT YET JUDGED: 0 purchases")
    assert score.verdict(table([0.45] * 40, bought=False), now=0.0).startswith("NOT YET JUDGED: 0 purchases")


def test_from_15_june_2027_it_is_read_on_what_there_is_or_ends():
    some = table(FOUR_IN_FIVE * 6, dates=spread(30, per=3))                                              # thirty purchases on ten dates in six weeks
    assert score.verdict(some, now=score.E2_LAST - 1).startswith("NOT YET JUDGED: 30 purchases")
    assert score.verdict(some, now=score.E2_LAST).startswith("PASSES: 30 purchases on 10 report dates in 6 weeks")
    few = table(FOUR_IN_FIVE * 4)                                                                        # twenty on five dates
    assert score.verdict(few, now=score.E2_LAST).startswith("ENDED WITHOUT A VERDICT")
    narrow = table(FOUR_IN_FIVE * 6, dates=spread(30, per=5))                                            # thirty on six dates
    assert score.verdict(narrow, now=score.E2_LAST).startswith("ENDED WITHOUT A VERDICT")


def test_the_rule_is_what_the_notes_say():
    assert (score.SIZE, score.GAP, score.STEP, score.HOLD) == (100, 0.10, 300.0, 6)
    assert (score.DAY, score.ENOUGH, score.FRESH, score.AGE, score.BEFORE) == (24 * HOUR, 144, HOUR, 48 * HOUR, 24 * HOUR)
    assert (score.SEEN_WITHIN, score.TWIN_DAYS) == (6 * HOUR, 6)
    assert (score.BACK, score.LOOK, score.KEEP, score.GIVE_UP) == (30 * DAY, 45 * DAY, 5 * DAY, 45 * DAY)
    assert (score.E2_EVENTS, score.E2_DATES, score.E2_WEEKS) == (40, 10, 6)
    assert (score.E2_NET, score.E2_T, score.E2_T_WEEK) == (0.08, 2.58, 2.0)
    assert (score.E2_EVENTS_LATE, score.E2_DATES_LATE, score.E2_WEEKS_LATE) == (25, 8, 5)
    assert score.e1.THETA == 0.11
    assert pd.Timestamp(score.E2_FROM, unit="s", tz="UTC") == pd.Timestamp("2026-12-20 00:00", tz="UTC")
    assert pd.Timestamp(score.E2_LAST, unit="s", tz="UTC") == pd.Timestamp("2027-06-15 00:00", tz="UTC")
