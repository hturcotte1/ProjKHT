# Polymarket US recorder: 2026-12-01 12:48 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 8,272; showing any quote: 4,259
- order books recorded: 4,259, of which 2,852 have orders on both sides
- recorded markets with a twin on polymarket.com: 409; with a two-sided book there too: 380
- twins where the US price is the cheaper one by more than the US fee: 70 (37 on the "Yes" side, 33 on the "No" side)
- took 433 seconds; 0 errors

Taking every one of these at the best US price would cost $163,520, and the gaps add up to $1,154.53. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 99.0c | 34,638 | 0.1c / 0.2c | 0.7c | $239.38 | Argentina Presidential Election Winner: Facundo Manes |
| No | 99.0c | 28,982 | 0.1c / 0.2c | 0.7c | $200.30 | Argentina Presidential Election Winner: Juan Grabois |
| No | 99.0c | 29,263 | 0.2c / 0.3c | 0.6c | $172.97 | Argentina Presidential Election Winner: Victoria Villarruel |
| No | 99.0c | 26,013 | 0.1c / 0.4c | 0.5c | $127.75 | Argentina Presidential Election Winner: Esteban Bullrich |
| No | 97.0c | 3,435 | 0.1c / 0.4c | 2.3c | $78.32 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 99.0c | 26,413 | 0.3c / 0.7c | 0.2c | $50.47 | Argentina Presidential Election Winner: Dante Gebel |
| No | 10.8c | 2,509 | 84.0c / 87.0c | 1.1c | $28.61 | 2028 Presidential Election: Utah Winner: Republican Party |
| Yes | 82.9c | 5,059 | 85.0c / 86.0c | 0.5c | $27.35 | 2028 Presidential Election: Minnesota Winner: Democratic Party |
| No | 83.0c | 1,565 | 13.0c / 14.0c | 1.4c | $22.67 | TIME Person of the Year 2026: Annie Andrews |
| Yes | 3.0c | 1,099 | 5.0c / 7.0c | 1.7c | $18.46 | 2028 Presidential Election: Rhode Island Winner: Republican Party |
| No | 94.0c | 4,155 | 4.0c / 5.0c | 0.4c | $15.77 | TIME Person of the Year 2026: Pope Leo XIV |
| Yes | 18.0c | 165 | 29.0c / 30.0c | 9.4c | $15.49 | 2027 Minnesota Senate Republican Nominee: Michele Tafoya |
| Yes | 9.1c | 6,974 | 10.2c / 10.7c | 0.2c | $13.26 | 2028 Presidential Election: Maryland Winner: Republican Party |
| Yes | 4.0c | 140 | 12.0c / 18.0c | 7.6c | $10.58 | 2027 Minnesota Senate Republican Nominee: Harry Niska |
| Yes | 6.0c | 3,736 | 6.9c / 7.0c | 0.3c | $10.45 | TIME Person of the Year 2026: Donald Trump |
| No | 9.6c | 700 | 86.0c / 88.0c | 1.4c | $10.12 | 2028 Presidential Election: Louisiana Winner: Republican Party |
| Yes | 1.0c | 4,916 | 1.3c / 1.8c | 0.2c | $9.39 | TIME Person of the Year 2026: Jerome Powell |
| Yes | 11.0c | 150 | 17.0c / 20.0c | 4.9c | $7.38 | 2027 Minnesota Senate Republican Nominee: Tom Emmer |
| Yes | 4.0c | 118 | 10.0c / 14.0c | 5.6c | $6.60 | 2027 Minnesota Senate Democratic Nominee: Steve Simon |
| No | 83.0c | 385 | 13.0c / 14.0c | 1.4c | $5.58 | TIME Person of the Year 2026: Joshua Turek |
| Yes | 1.7c | 146 | 5.6c / 6.9c | 3.7c | $5.43 | 2028 Presidential Election: Delaware Winner: Republican Party |
| Yes | 8.8c | 124 | 14.0c / 15.0c | 4.3c | $5.37 | 2028 Presidential Election: Utah Winner: Democratic Party |
| Yes | 7.5c | 123 | 12.0c / 13.0c | 3.7c | $4.60 | 2028 Presidential Election: Louisiana Winner: Democratic Party |
| Yes | 3.0c | 245 | 5.0c / 9.0c | 1.7c | $4.11 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 83.0c | 851 | 14.0c / 15.0c | 0.4c | $3.81 | TIME Person of the Year 2026: Gina Hinojosa |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 188 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 119 | 73 | 73 | 4 of 29 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 37 | 24 | 35 | 0 of 2 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 29 | 21 | 22 | 0 of 6 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 3 | 9 | 12 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 149 | 173 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 33 | 22 | 33 | 0 of 7 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 140 | 73 | 138 | 0 of 10 |
| metals_gold_updown_1h_20261110 (daily_event) | $60 | 3,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| finance_20261112 (daily_event) | $50 | 500 | none | 50 | 37 | 50 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 18 | 19 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 36 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 107 | 35 | 67 | 4 of 13 |
| metals_silver_updown_1h_20261110 (daily_event) | $40 | 2,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 1,042 | 517 | 517 | 28 of 83 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 0 | 2 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 99 | 99 | 0 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 185 | 149 | 180 | 0 of 38 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 6 | 4 | 4 | 0 of 1 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 6 | 6 | 5 | 0 of 1 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 6 | 6 | 4 | 0 of 1 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 6 | 3 | 5 | 0 of 1 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 87 | 30 | 30 | 4 of 10 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 85 | 39 | 39 | 2 of 5 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 113 | 67 | 90 | 0 of 12 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 9 | 9 | 9 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 2 | 1 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 15 | 16 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 17 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 15 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 6 | 6 | 4 | 0 of 1 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 6 | 5 | 3 | 0 of 1 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 6 | 3 | 5 | 0 of 1 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 14 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 15 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,985 | 0 | 0 | 251 of 251 |
