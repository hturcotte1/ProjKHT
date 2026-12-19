"""Test E1: the first offers of "yes" in the earnings markets that are one question (scripts/us_first_offer_score.py)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

spec = importlib.util.spec_from_file_location("us_first_offer_score", Path(__file__).resolve().parents[1] / "scripts" / "us_first_offer_score.py")
score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)

MARKET = "kpic-abcd-q4eps-2027-02-03-above-1pt25"
CUT = score.kpi.cutoff("2027-02-03", "after")            # 15:00 US Eastern on the day of the report
HOUR, DAY = 3600.0, 86_400.0
LISTED = CUT - 10 * DAY                                  # late January 2027: after the rule was fixed
TERMS = {"reports": "after", "listed": LISTED}


def reading(ts, bids="0.43:900", asks="0.45:900", state="OPEN"):
    return {"ts": ts, "slug": MARKET, "state": state, "bids": bids, "asks": asks}


def life(first_tight_bids="0.43:900", first_tight_asks="0.45:900", later_bids="0.61:900", later_asks="0.63:900", until=None):
    """A market read from an hour after its listing: an empty-looking book, then a tight one three hours in, then another a day later, up to the cut-off."""
    until = CUT if until is None else until
    rows = [reading(LISTED + HOUR, bids="0.01:50", asks="0.99:50"), reading(LISTED + 3 * HOUR, first_tight_bids, first_tight_asks)]
    t = LISTED + DAY
    while t <= until:
        rows.append(reading(t, later_bids, later_asks))
        t += 6 * HOUR
    return rows


def test_only_a_question_on_earnings_per_share_above_a_figure_is_this_kind_of_market():
    assert score.is_eps("kpic-crwd-q3eps-2026-12-01-above-0pt32")
    assert score.is_eps("kpic-crwv-q4eps-2027-02-25-above-neg0pt61")
    assert score.is_eps("kpic-brk-b-q4eps-2027-02-27-above-5pt10")
    assert not score.is_eps("kpic-intu-q1oerev-2026-11-19-above-2pt35b")
    assert not score.is_eps("kpic-ttwo-gta6rec-2027-01-31-gt815pt7m")
    assert not score.is_eps("pvwc-usp-al-2028-11-07-dem")


def test_the_price_of_a_hundred_contracts_is_taken_within_three_ticks_of_the_best():
    assert score.walk([(0.45, 60.0), (0.46, 40.0), (0.60, 500.0)], 100) == pytest.approx(0.454)
    assert score.walk([(0.45, 60.0), (0.50, 500.0)], 100) is None           # the rest is more than three ticks away
    assert score.walk([], 100) is None
    assert score.walk([(0.45, 60.0), (0.50, 500.0)], 100, limit=0.60) == pytest.approx(0.47)


def test_a_book_is_tight_only_if_open_narrow_and_deep_on_both_sides():
    assert score.tight(reading(0.0)) == pytest.approx((0.45, 0.43, 0.44))
    assert score.tight(reading(0.0, state="SUSPENDED")) is None
    assert score.tight(reading(0.0, bids="0.40:900")) is None               # five ticks apart
    assert score.tight(reading(0.0, asks="0.45:60")) is None                # a hundred contracts are not on offer
    assert score.tight(reading(0.0, bids="0.43:60;0.38:900")) is None       # nor bid for, within three ticks
    assert score.tight(reading(0.0, bids=None, asks="0.45:900")) is None


def test_the_first_tight_book_is_bought_if_it_offers_yes_between_20c_and_60c():
    row = score.event_row(MARKET, life(), TERMS, 1.0, in_event=1)
    assert row["counts"] and row["bought"]
    assert row["tight_at"] == LISTED + 3 * HOUR
    assert row["offer"] == pytest.approx(0.45)
    assert row["fee"] == pytest.approx(0.11 * 0.45 * 0.55)
    assert row["mark"] == pytest.approx(0.62)                               # the middle of the last tight book a day or more before the cut-off
    assert row["mark_at"] <= CUT - DAY
    assert row["gain_mark"] == pytest.approx(0.62 - 0.45 - 0.11 * 0.45 * 0.55)
    assert row["gain_result"] == pytest.approx(1.0 - 0.45 - 0.11 * 0.45 * 0.55)
    assert row["gain_sold"] == pytest.approx(0.61 - 0.11 * 0.61 * 0.39 - 0.45 - 0.11 * 0.45 * 0.55)
    lost = score.event_row(MARKET, life(), TERMS, 0.0, in_event=1)
    assert lost["gain_result"] == pytest.approx(-0.45 - 0.11 * 0.45 * 0.55)


def test_the_first_tight_book_decides_and_a_later_cheap_one_does_not():
    dear_then_cheap = score.event_row(MARKET, life(first_tight_bids="0.70:900", first_tight_asks="0.72:900", later_bids="0.40:900", later_asks="0.42:900"), TERMS, 1.0, in_event=1)
    assert dear_then_cheap["counts"] and not dear_then_cheap["bought"]
    assert dear_then_cheap["why_not"] == "first offer outside 20c to 60c"
    long_shot = score.event_row(MARKET, life(first_tight_bids="0.10:900", first_tight_asks="0.12:900"), TERMS, 1.0, in_event=1)
    assert not long_shot["bought"]
    at_the_edge = score.event_row(MARKET, life(first_tight_bids="0.58:900", first_tight_asks="0.60:900"), TERMS, 1.0, in_event=1)
    assert at_the_edge["bought"]


def test_nothing_is_bought_less_than_72_hours_before_the_cut_off():
    terms = {"reports": "after", "listed": CUT - 72 * HOUR}                 # the first tight book comes 69 hours before the cut-off
    rows = [reading(CUT - 71 * HOUR, bids="0.01:50", asks="0.99:50"), reading(CUT - 69 * HOUR), reading(CUT - 30 * HOUR), reading(CUT - 2 * HOUR)]
    row = score.event_row(MARKET, rows, terms, 1.0, in_event=1)
    assert not row["bought"] and row["why_not"] == "less than 72 hours to the cut-off"


def test_a_market_counts_only_if_listed_after_the_rule_and_read_from_the_start():
    assert score.event_row(MARKET, life(), TERMS, None, in_event=1)["counts"]
    assert not score.event_row(MARKET, life(), TERMS, None, in_event=3)["counts"]                      # one of several markets
    early = {"reports": "after", "listed": score.E1_FROM - 60.0}
    assert not score.event_row(MARKET, [reading(score.E1_FROM, ), reading(score.E1_FROM + HOUR)], early, None, in_event=1)["counts"]
    late_start = [dict(r, ts=r["ts"] + 8 * HOUR) for r in life()]                                      # first read nine hours after the listing
    assert not score.event_row(MARKET, late_start, TERMS, None, in_event=1)["counts"]
    assert not score.event_row(MARKET, life(), {"reports": "after", "listed": None}, None, in_event=1)["counts"]
    revenue = "kpic-abcd-q4rev-2027-02-03-above-2pt5b"
    assert not score.event_row(revenue, life(), TERMS, None, in_event=1)["counts"]


def test_the_mark_waits_until_the_market_has_been_read_that_far():
    row = score.event_row(MARKET, life(until=CUT - 3 * DAY), TERMS, None, in_event=1)                  # the recorder has not yet reached a day before the cut-off
    assert row["bought"] and np.isnan(row["mark"]) and np.isnan(row["gain_mark"]) and np.isnan(row["gain_result"])
    row = score.event_row(MARKET, life(until=CUT - DAY + HOUR), TERMS, None, in_event=1)
    assert row["mark"] == pytest.approx(0.62) and np.isnan(row["gain_result"])


def spread(n, per=4):
    """Report dates four days apart from 25 January 2027, ``per`` purchases on each: the first ten dates fall in six weeks."""
    return [(pd.Timestamp("2027-01-25") + pd.Timedelta(days=4 * (i // per))).strftime("%Y-%m-%d") for i in range(n)]


def table(gains_mark, gains_result, dates=None, counts=True, bought=True):
    n = len(gains_mark)
    dates = dates or spread(n)
    return pd.DataFrame({"event": [f"e{i:03d}-q4eps-{dates[i]}" for i in range(n)], "report_date": dates, "counts": counts, "bought": bought,
                         "gain_mark": gains_mark, "gain_result": gains_result, "settle": [1.0 if g > 0 else 0.0 for g in gains_result]})


def test_it_is_not_read_before_forty_purchases_on_ten_dates_in_six_weeks():
    few = table([0.10] * 12, [0.30] * 12)
    assert score.verdict(few, now=0.0).startswith("NOT YET JUDGED: 12 purchases")
    one_date = table([0.10, 0.12] * 20, [0.30] * 40, dates=["2027-02-01"] * 40)
    assert score.verdict(one_date, now=0.0).startswith("NOT YET JUDGED")
    two_weeks = table([0.08, 0.12] * 22, [0.55, -0.45] * 22, dates=[f"2027-02-{1 + i // 4:02d}" for i in range(44)])
    assert score.verdict(two_weeks, now=0.0).startswith("NOT YET JUDGED: 44 purchases with their mark and their result on 11 report dates in 2 weeks")
    assert [score.week_of(d) for d in ("2027-02-01", "2027-02-07", "2027-02-08", "2027-01-03")] == ["2027-05", "2027-05", "2027-06", "2026-53"]


def test_it_passes_only_with_5c_at_the_mark_a_t_of_2_58_and_a_gain_at_the_results():
    steady = table([0.08, 0.12] * 22, [0.55, -0.45] * 22)
    assert score.verdict(steady, now=0.0).startswith("PASSES: 40 purchases on 10 report dates in 6 weeks")   # read on the first forty, by report date
    thin = table([0.02, 0.04] * 22, [0.55, -0.45] * 22)
    assert score.verdict(thin, now=0.0).startswith("DOES NOT PASS")                                    # under 5c
    noisy = table([0.90, -0.70] * 22, [0.55, -0.45] * 22)
    assert score.verdict(noisy, now=0.0).startswith("DOES NOT PASS")                                   # 10c on average, and a t under 2.58
    just = table([0.34, -0.14] * 22, [0.55, -0.45] * 22)
    assert 2.58 < score.t_of(just["gain_mark"].iloc[:40]) < 3.0 and score.verdict(just, now=0.0).startswith("PASSES")
    short = table([0.38, -0.18] * 22, [0.55, -0.45] * 22)
    assert score.t_of(short["gain_mark"].iloc[:40]) < 2.58 and score.verdict(short, now=0.0).startswith("DOES NOT PASS")
    behind = table([0.08, 0.12] * 22, [0.40, -0.45] * 22)
    assert score.verdict(behind, now=0.0).startswith("DOES NOT PASS")                                  # ahead at the mark, behind at the results


def test_one_good_week_is_not_enough():
    one_week = table([0.45] * 8 + [0.01, 0.03] * 18, [0.55, -0.45] * 22)                               # the first week's eight purchases carry it
    first = one_week.iloc[:40]
    assert first["gain_mark"].mean() >= 0.05 and score.t_of(first["gain_mark"]) >= 2.58                # by purchase it would pass
    weeks = score.by_week(first)
    assert len(weeks) == 6 and score.t_of(weeks) < 2.0                                                 # each week counting once it does not
    assert score.verdict(one_week, now=0.0).startswith("DOES NOT PASS: 40 purchases on 10 report dates in 6 weeks")
    every_week = table([0.14, 0.02, 0.10, 0.06] * 11, [0.55, -0.45] * 22)
    assert score.t_of(score.by_week(every_week.iloc[:40])) >= 2.0 and score.verdict(every_week, now=0.0).startswith("PASSES")


def test_it_waits_for_a_purchase_of_the_dates_it_is_read_on():
    t = table([0.08, 0.12] * 22, [0.55, -0.45] * 22)
    t.loc[5, "gain_result"] = np.nan                                                                   # an early purchase has not settled
    assert "have no mark or no result yet" in score.verdict(t, now=0.0)
    t = table([0.08, 0.12] * 22, [0.55, -0.45] * 22)
    t.loc[43, "gain_result"] = np.nan                                                                  # a purchase after the fortieth does not hold it up
    assert score.verdict(t, now=0.0).startswith("PASSES")


def test_purchases_on_markets_that_do_not_count_are_left_out():
    t = table([0.08, 0.12] * 22, [0.55, -0.45] * 22, counts=False)
    assert score.verdict(t, now=0.0).startswith("NOT YET JUDGED: 0 purchases")
    t = table([0.08, 0.12] * 22, [0.55, -0.45] * 22, bought=False)
    assert score.verdict(t, now=0.0).startswith("NOT YET JUDGED: 0 purchases")


def test_from_15_june_2027_it_is_read_on_what_there_is_or_ends():
    some = table([0.08, 0.12] * 14, [0.55, -0.45] * 14, dates=spread(28, per=3))
    assert score.verdict(some, now=score.E1_LAST - 1).startswith("NOT YET JUDGED: 28 purchases")
    assert score.verdict(some, now=score.E1_LAST).startswith("PASSES: 28 purchases on 10 report dates in 6 weeks")
    few = table([0.08, 0.12] * 10, [0.55, -0.45] * 10)
    assert score.verdict(few, now=score.E1_LAST).startswith("ENDED WITHOUT A VERDICT")
    few_weeks = table([0.08, 0.12] * 14, [0.55, -0.45] * 14, dates=[f"2027-02-{1 + i // 3:02d}" for i in range(28)])   # ten dates in two weeks
    assert score.verdict(few_weeks, now=score.E1_LAST).startswith("ENDED WITHOUT A VERDICT")


def test_the_rule_is_what_the_notes_say():
    assert (score.SIZE, score.LOW, score.HIGH, score.THETA) == (100, 0.20, 0.60, 0.11)
    assert (score.LEAD, score.MARK_BEFORE, score.SEEN_WITHIN) == (72 * HOUR, 24 * HOUR, 6 * HOUR)
    assert (score.E1_EVENTS, score.E1_DATES, score.E1_WEEKS) == (40, 10, 6)
    assert (score.E1_NET, score.E1_T, score.E1_T_WEEK) == (0.05, 2.58, 2.0)
    assert (score.E1_EVENTS_LATE, score.E1_DATES_LATE, score.E1_WEEKS_LATE) == (25, 8, 5)
    assert pd.Timestamp(score.E1_FROM, unit="s", tz="UTC") == pd.Timestamp("2026-12-19 12:00", tz="UTC")
    assert pd.Timestamp(score.E1_LAST, unit="s", tz="UTC") == pd.Timestamp("2027-06-15 00:00", tz="UTC")
