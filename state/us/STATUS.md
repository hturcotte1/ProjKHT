# Polymarket US recorder: 2026-12-05 08:10 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,876; showing any quote: 4,322
- order books recorded: 4,322, of which 2,899 have orders on both sides
- recorded markets with a twin on polymarket.com: 529; with a two-sided book there too: 489
- twins where the US price is the cheaper one by more than the US fee: 65 (31 on the "Yes" side, 34 on the "No" side)
- took 392 seconds; 0 errors

Taking every one of these at the best US price would cost $204,127, and the gaps add up to $930.56. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 99.0c | 22,470 | 0.1c / 0.2c | 0.7c | $155.29 | Argentina Presidential Election Winner: Mauricio Macri |
| No | 99.0c | 21,845 | 0.2c / 0.3c | 0.6c | $129.13 | Argentina Presidential Election Winner: Facundo Manes |
| No | 98.0c | 13,730 | 1.1c / 1.2c | 0.6c | $80.24 | Fed Decision in March: 50+ bps Increase |
| No | 9.4c | 4,553 | 87.0c / 88.0c | 1.7c | $75.73 | 2028 Presidential Election: Oregon Winner: Democratic Party |
| No | 99.0c | 14,397 | 0.2c / 0.4c | 0.5c | $70.70 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 11.7c | 4,413 | 85.0c / 86.0c | 1.2c | $51.34 | 2028 Presidential Election: Indiana Winner: Republican Party |
| No | 99.0c | 55,901 | 0.7c / 0.8c | 0.1c | $50.93 | Fed Decision in January: 50+ bps Decrease |
| No | 5.3c | 1,828 | 91.0c / 92.0c | 2.1c | $39.26 | 2028 Presidential Election: Delaware Winner: Democratic Party |
| No | 90.5c | 5,661 | 5.0c / 8.0c | 0.6c | $31.38 | 2028 Presidential Election: Missouri Winner: Democratic Party |
| No | 10.4c | 4,707 | 87.0c / 88.0c | 0.6c | $27.06 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| Yes | 96.0c | 28,754 | 96.5c / 96.6c | 0.1c | $22.31 | Fed Decision in December: 25 bps Increase |
| No | 99.0c | 21,472 | 0.6c / 0.8c | 0.1c | $19.56 | Argentina Presidential Election Winner: Dante Gebel |
| Yes | 3.5c | 439 | 7.0c / 8.0c | 3.1c | $13.75 | 2028 Presidential Election: Vermont Winner: Republican Party |
| No | 8.0c | 616 | 87.0c / 89.0c | 2.2c | $13.49 | 2027 Minnesota Senate Special Election Winner: Democratic Party |
| Yes | 4.0c | 4,643 | 4.7c / 5.3c | 0.3c | $12.89 | TIME Person of the Year 2026: Artificial Intelligence |
| No | 97.0c | 991 | 1.3c / 1.4c | 1.3c | $12.69 | Fed Decision in January: 50+ bps Increase |
| Yes | 89.5c | 2,520 | 91.0c / 92.0c | 0.5c | $11.75 | 2028 Presidential Election: Washington Winner: Democratic Party |
| Yes | 84.1c | 2,637 | 86.0c / 87.0c | 0.4c | $11.32 | 2028 Presidential Election: Virginia Winner: Democratic Party |
| No | 27.3c | 446 | 67.0c / 68.0c | 2.5c | $11.22 | 2028 Presidential Election: Michigan Winner: Democratic Party |
| No | 89.8c | 5,390 | 8.0c / 9.0c | 0.2c | $10.37 | 2028 Presidential Election: Colorado Winner: Republican Party |
| Yes | 91.8c | 2,727 | 93.0c / 93.1c | 0.4c | $10.15 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| Yes | 13.6c | 241 | 18.0c / 19.0c | 3.1c | $7.48 | 2028 Presidential Election: Maine Winner: Republican Party |
| Yes | 2.0c | 209 | 5.0c / 7.0c | 2.8c | $5.83 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 82.0c | 1,493 | 15.0c / 16.0c | 0.4c | $5.62 | TIME Person of the Year 2026: Zohran Mamdani |
| No | 5.5c | 455 | 89.0c / 93.0c | 0.9c | $4.22 | 2028 Presidential Election: Hawaii Winner: Democratic Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 184 | 202 | 0 of 10 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 131 | 89 | 89 | 3 of 28 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 37 | 5 | 37 | 0 of 2 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 18 | 18 | 18 | 0 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 60 | 8 | 5 | 5 of 10 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 117 | 173 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 48 | 32 | 47 | 0 of 10 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 130 | 67 | 130 | 0 of 6 |
| finance_20261112 (daily_event) | $50 | 500 | none | 54 | 44 | 54 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 17 | 18 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 36 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 108 | 37 | 67 | 4 of 13 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 958 | 458 | 458 | 16 of 74 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 0 | 8 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 93 | 93 | 1 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 186 | 147 | 177 | 0 of 37 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 8 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 10 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 9 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 11 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 106 | 54 | 54 | 2 of 6 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 23 | 23 | 4 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 105 | 59 | 78 | 0 of 12 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 9 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 3 | 0 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 14 | 13 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 14 | 12 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 13 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 12 | 1 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 9 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 10 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 10 | 10 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 12 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 13 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 12 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,529 | 0 | 0 | 194 of 194 |
