# Polymarket US recorder: 2026-11-30 23:42 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 8,234; showing any quote: 3,983
- order books recorded: 3,979, of which 2,860 have orders on both sides
- recorded markets with a twin on polymarket.com: 389; with a two-sided book there too: 367
- twins where the US price is the cheaper one by more than the US fee: 59 (36 on the "Yes" side, 23 on the "No" side)
- took 440 seconds; 0 errors

Taking every one of these at the best US price would cost $304,612, and the gaps add up to $1,842.17. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 97.0c | 150,761 | 2.1c / 2.2c | 0.5c | $723.50 | Fed Decision in December: 50+ bps Increase |
| No | 99.0c | 34,638 | 0.1c / 0.2c | 0.7c | $239.38 | Argentina Presidential Election Winner: Facundo Manes |
| No | 99.0c | 28,980 | 0.1c / 0.2c | 0.7c | $200.28 | Argentina Presidential Election Winner: Juan Grabois |
| No | 99.0c | 29,261 | 0.2c / 0.3c | 0.6c | $172.96 | Argentina Presidential Election Winner: Victoria Villarruel |
| No | 99.0c | 26,009 | 0.1c / 0.4c | 0.5c | $127.73 | Argentina Presidential Election Winner: Esteban Bullrich |
| No | 97.0c | 3,433 | 0.3c / 0.4c | 2.3c | $78.26 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 99.0c | 26,409 | 0.3c / 0.7c | 0.2c | $50.47 | Argentina Presidential Election Winner: Dante Gebel |
| No | 10.8c | 2,914 | 84.0c / 87.0c | 1.1c | $33.23 | 2028 Presidential Election: Utah Winner: Republican Party |
| Yes | 1.0c | 4,916 | 1.7c / 2.1c | 0.6c | $29.06 | TIME Person of the Year 2026: Jerome Powell |
| Yes | 82.9c | 5,347 | 85.0c / 86.0c | 0.5c | $28.91 | 2028 Presidential Election: Minnesota Winner: Democratic Party |
| Yes | 8.8c | 429 | 14.0c / 15.0c | 4.3c | $18.50 | 2028 Presidential Election: Utah Winner: Democratic Party |
| Yes | 9.1c | 8,269 | 10.2c / 10.7c | 0.2c | $15.72 | 2028 Presidential Election: Maryland Winner: Republican Party |
| Yes | 3.0c | 887 | 5.0c / 7.0c | 1.7c | $14.90 | 2028 Presidential Election: Rhode Island Winner: Republican Party |
| No | 89.5c | 2,769 | 8.0c / 9.0c | 0.5c | $12.91 | 2028 Presidential Election: Nebraska Winner: Democratic Party |
| No | 9.6c | 534 | 86.0c / 88.0c | 1.4c | $7.72 | 2028 Presidential Election: Louisiana Winner: Republican Party |
| Yes | 4.8c | 449 | 7.0c / 9.0c | 1.7c | $7.63 | 2028 Presidential Election: Hawaii Winner: Republican Party |
| Yes | 4.0c | 111 | 10.0c / 55.0c | 5.6c | $6.21 | 2027 Minnesota Senate Republican Nominee: Harry Niska |
| Yes | 4.0c | 162 | 8.0c / 41.0c | 3.6c | $5.80 | 2027 Minnesota Senate Republican Nominee: Michelle Fischbach |
| Yes | 3.0c | 202 | 6.0c / 43.0c | 2.7c | $5.41 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| Yes | 7.5c | 138 | 12.0c / 13.0c | 3.7c | $5.16 | 2028 Presidential Election: Louisiana Winner: Democratic Party |
| Yes | 18.0c | 68 | 27.0c / 51.0c | 7.4c | $5.03 | 2027 Minnesota Senate Republican Nominee: Michele Tafoya |
| Yes | 4.0c | 87 | 10.0c / 75.0c | 5.6c | $4.85 | 2027 Mississippi Governor Democratic Nominee: Andrew Colom |
| Yes | 5.0c | 251 | 7.0c / 14.0c | 1.5c | $3.71 | 2027 Mississippi Governor Democratic Nominee: Brandon Presley |
| No | 8.9c | 157 | 87.0c / 88.0c | 2.2c | $3.47 | 2028 Presidential Election: New York Winner: Democratic Party |
| Yes | 96.0c | 372 | 97.3c / 97.6c | 0.9c | $3.26 | Another Fed Rate Hike in 2026?: Hike |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 188 | 202 | 0 of 10 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 114 | 79 | 79 | 2 of 28 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 37 | 20 | 34 | 0 of 2 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 32 | 22 | 26 | 0 of 6 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 4 | 23 | 8 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 2 | 1 | 2 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 140 | 167 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 33 | 22 | 33 | 0 of 7 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 140 | 72 | 138 | 0 of 10 |
| finance_20261112 (daily_event) | $50 | 500 | none | 51 | 37 | 51 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 17 | 19 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 35 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 108 | 37 | 68 | 4 of 13 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 1,027 | 516 | 516 | 24 of 82 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 0 | 1 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 94 | 94 | 1 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 186 | 149 | 180 | 0 of 38 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 6 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 8 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 7 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 9 | 0 of 2 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 87 | 33 | 33 | 4 of 10 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 85 | 36 | 36 | 1 of 5 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 96 | 48 | 71 | 0 of 10 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 10 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 2 | 2 | 0 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 15 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 17 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 14 | 15 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 10 | 7 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 6 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 6 | 9 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| hormuz_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 16 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 14 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 15 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,985 | 0 | 0 | 251 of 251 |
