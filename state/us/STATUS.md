# Polymarket US recorder: 2026-12-02 09:04 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,919; showing any quote: 4,339
- order books recorded: 4,339, of which 2,938 have orders on both sides
- recorded markets with a twin on polymarket.com: 418; with a two-sided book there too: 399
- twins where the US price is the cheaper one by more than the US fee: 56 (28 on the "Yes" side, 28 on the "No" side)
- took 464 seconds; 0 errors

Taking every one of these at the best US price would cost $322,405, and the gaps add up to $1,729.98. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 99.0c | 43,942 | 0.1c / 0.2c | 0.7c | $303.69 | Argentina Presidential Election Winner: Juan Grabois |
| No | 99.0c | 49,598 | 0.2c / 0.3c | 0.6c | $293.17 | Argentina Presidential Election Winner: Facundo Manes |
| No | 99.0c | 44,263 | 0.2c / 0.3c | 0.6c | $261.64 | Argentina Presidential Election Winner: Victoria Villarruel |
| No | 99.0c | 40,973 | 0.1c / 0.4c | 0.5c | $201.22 | Argentina Presidential Election Winner: Esteban Bullrich |
| No | 86.0c | 24,250 | 5.0c / 12.0c | 0.7c | $163.83 | Will CoreWeave (CRWV) beat Q4 2026 quarterly earnings?: GAAP EPS Above -$0.61 |
| No | 99.0c | 28,733 | 0.2c / 0.4c | 0.5c | $141.11 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 95.0c | 22,528 | 4.2c / 4.3c | 0.2c | $39.99 | Fed Decision in December: 50+ bps Increase |
| No | 99.0c | 41,373 | 0.7c / 0.8c | 0.1c | $37.69 | Argentina Presidential Election Winner: Dante Gebel |
| No | 94.0c | 5,831 | 4.3c / 4.8c | 0.6c | $33.80 | TIME Person of the Year 2026: Pope Leo XIV |
| No | 10.8c | 2,939 | 83.0c / 87.0c | 1.1c | $33.51 | 2028 Presidential Election: Utah Winner: Republican Party |
| Yes | 82.9c | 5,673 | 85.0c / 86.0c | 0.5c | $30.67 | 2028 Presidential Election: Minnesota Winner: Democratic Party |
| Yes | 3.0c | 1,265 | 5.0c / 7.0c | 1.7c | $21.25 | 2028 Presidential Election: Rhode Island Winner: Republican Party |
| No | 82.0c | 5,011 | 15.0c / 16.0c | 0.4c | $18.86 | TIME Person of the Year 2026: Zohran Mamdani |
| Yes | 9.1c | 7,179 | 10.2c / 10.7c | 0.2c | $13.65 | 2028 Presidential Election: Maryland Winner: Republican Party |
| Yes | 8.8c | 312 | 14.0c / 15.0c | 4.3c | $13.45 | 2028 Presidential Election: Utah Winner: Democratic Party |
| Yes | 4.8c | 644 | 7.0c / 8.0c | 1.7c | $10.93 | 2028 Presidential Election: California Winner: Republican Party |
| No | 95.0c | 13,720 | 4.1c / 4.4c | 0.1c | $10.63 | GTA VI Online Released By...?: December 31, 2026 |
| Yes | 1.0c | 4,915 | 1.3c / 1.4c | 0.2c | $9.39 | TIME Person of the Year 2026: Jerome Powell |
| Yes | 11.0c | 142 | 18.0c / 20.0c | 5.9c | $8.42 | 2027 Minnesota Senate Republican Nominee: Tom Emmer |
| Yes | 3.0c | 387 | 5.0c / 9.0c | 1.7c | $6.51 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 9.6c | 417 | 87.0c / 88.0c | 1.4c | $6.03 | 2028 Presidential Election: Louisiana Winner: Republican Party |
| Yes | 4.0c | 105 | 10.0c / 12.0c | 5.6c | $5.85 | 2027 Minnesota Senate Democratic Nominee: Steve Simon |
| Yes | 1.7c | 152 | 5.5c / 6.8c | 3.6c | $5.50 | 2028 Presidential Election: Delaware Winner: Republican Party |
| Yes | 7.5c | 136 | 12.0c / 13.0c | 3.7c | $5.08 | 2028 Presidential Election: Louisiana Winner: Democratic Party |
| No | 5.7c | 260 | 90.0c / 92.0c | 1.7c | $4.45 | 2028 Presidential Election: South Dakota Winner: Republican Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 187 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 102 | 74 | 74 | 2 of 23 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 37 | 25 | 36 | 0 of 2 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 20 | 20 | 19 | 0 of 5 |
| climate_20260924 (live) | $185 | 7,500 | none | 60 | 6 | 1 | 5 of 10 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 143 | 171 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 33 | 22 | 33 | 0 of 7 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 140 | 72 | 137 | 0 of 10 |
| finance_20261112 (daily_event) | $50 | 500 | none | 50 | 37 | 50 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 17 | 19 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 36 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 109 | 42 | 69 | 4 of 13 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 1,073 | 419 | 419 | 32 of 85 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 0 | 3 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 91 | 91 | 2 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 174 | 146 | 169 | 0 of 36 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 9 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 11 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 9 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 11 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 106 | 53 | 53 | 1 of 6 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 33 | 33 | 4 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 106 | 73 | 78 | 0 of 12 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 10 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 2 | 1 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 15 | 16 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 17 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 15 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 10 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 10 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 10 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 14 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 15 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,756 | 0 | 0 | 222 of 222 |
