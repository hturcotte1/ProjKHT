# Polymarket US recorder: 2026-12-07 12:48 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,411; showing any quote: 4,054
- order books recorded: 4,054, of which 2,743 have orders on both sides
- recorded markets with a twin on polymarket.com: 500; with a two-sided book there too: 460
- twins where the US price is the cheaper one by more than the US fee: 53 (28 on the "Yes" side, 25 on the "No" side)
- took 410 seconds; 0 errors

Taking every one of these at the best US price would cost $352,212, and the gaps add up to $1,605.48. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 98.0c | 221,336 | 1.3c / 1.5c | 0.3c | $629.48 | Fed Decision in January: 50+ bps Increase |
| No | 98.0c | 43,395 | 1.1c / 1.2c | 0.6c | $253.60 | Fed Decision in March: 50+ bps Decrease |
| No | 99.0c | 13,143 | 0.2c / 0.3c | 0.6c | $77.69 | Argentina Presidential Election Winner: Facundo Manes |
| No | 9.4c | 4,414 | 87.0c / 88.0c | 1.7c | $73.41 | 2028 Presidential Election: Oregon Winner: Democratic Party |
| No | 99.0c | 9,880 | 0.1c / 0.2c | 0.7c | $68.28 | Argentina Presidential Election Winner: Mauricio Macri |
| No | 98.0c | 17,074 | 1.4c / 1.5c | 0.3c | $48.56 | Fed Decision in December: No Change |
| No | 99.0c | 9,548 | 0.2c / 0.4c | 0.5c | $46.89 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 11.7c | 4,007 | 85.0c / 86.0c | 1.2c | $46.62 | 2028 Presidential Election: Indiana Winner: Republican Party |
| No | 93.0c | 1,671 | 1.0c / 3.6c | 2.7c | $44.84 | 2027 Mississippi Governor Democratic Nominee: Brandon Presley |
| No | 88.0c | 2,433 | 8.0c / 9.0c | 1.8c | $44.72 | TIME Person of the Year 2026: Troy Jackson |
| No | 98.0c | 8,479 | 1.0c / 1.3c | 0.5c | $41.07 | GTA VI Online Released By...?: December 31, 2026 |
| No | 97.0c | 2,688 | 1.2c / 1.4c | 1.3c | $34.40 | Fed Decision in March: 50+ bps Increase |
| No | 90.5c | 5,060 | 4.0c / 8.0c | 0.6c | $28.04 | 2028 Presidential Election: Missouri Winner: Democratic Party |
| No | 10.4c | 4,770 | 87.0c / 88.0c | 0.6c | $27.42 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 8.0c | 584 | 87.0c / 89.0c | 2.2c | $12.79 | 2027 Minnesota Senate Special Election Winner: Democratic Party |
| Yes | 98.0c | 6,131 | 98.4c / 98.7c | 0.2c | $11.31 | Another Fed Rate Hike in 2026?: Hike |
| No | 27.3c | 422 | 67.0c / 68.0c | 2.5c | $10.62 | 2028 Presidential Election: Michigan Winner: Democratic Party |
| Yes | 3.5c | 333 | 7.0c / 8.0c | 3.1c | $10.42 | 2028 Presidential Election: Vermont Winner: Republican Party |
| Yes | 91.8c | 2,719 | 93.0c / 93.1c | 0.4c | $10.11 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| Yes | 84.1c | 2,329 | 86.0c / 87.0c | 0.4c | $10.00 | 2028 Presidential Election: Virginia Winner: Democratic Party |
| Yes | 2.0c | 319 | 5.0c / 9.0c | 2.8c | $8.88 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 99.0c | 8,891 | 0.4c / 0.8c | 0.1c | $8.10 | Argentina Presidential Election Winner: Dante Gebel |
| No | 97.0c | 624 | 1.4c / 1.6c | 1.1c | $6.74 | Fed Decision in January: 25 bps Decrease |
| Yes | 12.0c | 112 | 19.0c / 21.0c | 5.8c | $6.54 | 2027 Minnesota Senate Republican Nominee: Tom Emmer |
| No | 94.0c | 217 | 3.2c / 3.3c | 2.1c | $4.51 | Fed Decision in April: 50+ bps Decrease |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 186 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 131 | 108 | 108 | 1 of 28 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 4 | 4 | 4 | 0 of 1 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 18 | 18 | 18 | 0 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 6 | 2 | 10 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 118 | 172 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 48 | 28 | 47 | 0 of 10 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 134 | 72 | 134 | 0 of 7 |
| metals_gold_updown_1h_20261110 (daily_event) | $60 | 3,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| finance_20261112 (daily_event) | $50 | 500 | none | 54 | 42 | 54 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 18 | 18 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 37 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 108 | 37 | 67 | 4 of 13 |
| metals_silver_updown_1h_20261110 (daily_event) | $40 | 2,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 945 | 378 | 378 | 20 of 73 |
| energy_wti_up_down_1h_20261121 (daily_event) | $30 | 1,500 | 3c | 1 | 0 | 0 | 1 of 1 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 5 | 8 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 87 | 87 | 2 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 181 | 148 | 176 | 0 of 36 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 5 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 5 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 5 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 9 | 0 of 2 |
| energy_natgas_up_down_1h_20261121 (daily_event) | $15 | 750 | 3c | 1 | 0 | 0 | 1 of 1 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 85 | 54 | 54 | 1 of 5 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 77 | 21 | 21 | 4 of 10 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 65 | 40 | 55 | 0 of 9 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 10 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 2 | 1 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 14 | 16 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 17 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 17 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 6 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 6 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 8 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 14 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 15 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,243 | 0 | 0 | 158 of 158 |
