# Polymarket US recorder: 2026-12-06 21:34 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,462; showing any quote: 4,209
- order books recorded: 4,209, of which 2,858 have orders on both sides
- recorded markets with a twin on polymarket.com: 505; with a two-sided book there too: 460
- twins where the US price is the cheaper one by more than the US fee: 56 (28 on the "Yes" side, 28 on the "No" side)
- took 381 seconds; 0 errors

Taking every one of these at the best US price would cost $323,633, and the gaps add up to $1,352.16. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 98.0c | 226,336 | 1.4c / 1.6c | 0.2c | $417.36 | Fed Decision in January: 50+ bps Increase |
| No | 99.0c | 23,094 | 0.1c / 0.2c | 0.7c | $159.60 | Argentina Presidential Election Winner: Mauricio Macri |
| No | 99.0c | 17,374 | 0.2c / 0.3c | 0.6c | $102.70 | Argentina Presidential Election Winner: Facundo Manes |
| No | 98.0c | 16,323 | 1.1c / 1.2c | 0.6c | $95.39 | Fed Decision in March: 50+ bps Decrease |
| No | 93.0c | 3,154 | 1.0c / 3.4c | 2.9c | $90.95 | 2027 Mississippi Governor Democratic Nominee: Brandon Presley |
| No | 99.0c | 16,472 | 0.2c / 0.4c | 0.5c | $80.90 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 9.4c | 4,619 | 87.0c / 88.0c | 1.7c | $76.83 | 2028 Presidential Election: Oregon Winner: Democratic Party |
| No | 11.7c | 4,493 | 85.0c / 86.0c | 1.2c | $52.28 | 2028 Presidential Election: Indiana Winner: Republican Party |
| No | 90.5c | 6,122 | 5.0c / 8.0c | 0.6c | $33.93 | 2028 Presidential Election: Missouri Winner: Democratic Party |
| No | 10.4c | 4,770 | 87.0c / 88.0c | 0.6c | $27.42 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 97.0c | 1,647 | 1.2c / 1.3c | 1.4c | $22.73 | Fed Decision in March: 50+ bps Increase |
| No | 94.0c | 1,018 | 3.2c / 3.4c | 2.0c | $20.15 | Fed Decision in April: 50+ bps Decrease |
| Yes | 3.5c | 439 | 7.0c / 8.0c | 3.1c | $13.75 | 2028 Presidential Election: Vermont Winner: Republican Party |
| Yes | 28.1c | 502 | 33.0c / 34.0c | 2.7c | $13.44 | 2028 Presidential Election: Pennsylvania Winner: Republican Party |
| Yes | 91.8c | 3,401 | 93.0c / 93.1c | 0.4c | $12.65 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| No | 8.0c | 575 | 87.0c / 89.0c | 2.2c | $12.60 | 2027 Minnesota Senate Special Election Winner: Democratic Party |
| No | 89.8c | 6,302 | 8.0c / 9.0c | 0.2c | $12.13 | 2028 Presidential Election: Colorado Winner: Republican Party |
| Yes | 89.5c | 2,520 | 91.0c / 92.0c | 0.5c | $11.75 | 2028 Presidential Election: Washington Winner: Democratic Party |
| No | 27.3c | 449 | 67.0c / 68.0c | 2.5c | $11.30 | 2028 Presidential Election: Michigan Winner: Democratic Party |
| Yes | 84.1c | 2,626 | 86.0c / 87.0c | 0.4c | $11.27 | 2028 Presidential Election: Virginia Winner: Democratic Party |
| No | 97.0c | 617 | 1.3c / 1.4c | 1.3c | $7.90 | Fed Decision in January: 25 bps Decrease |
| Yes | 2.0c | 240 | 5.0c / 7.0c | 2.8c | $6.67 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| Yes | 12.0c | 90 | 20.0c / 21.0c | 6.8c | $6.16 | 2027 Minnesota Senate Republican Nominee: Tom Emmer |
| Yes | 10.7c | 248 | 14.0c / 15.0c | 2.2c | $5.59 | 2028 Presidential Election: Utah Winner: Democratic Party |
| No | 13.6c | 460 | 83.0c / 84.0c | 1.1c | $5.10 | 2028 Presidential Election: Maine Winner: Democratic Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 186 | 202 | 0 of 10 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 131 | 94 | 94 | 3 of 28 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 4 | 4 | 4 | 0 of 1 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 18 | 18 | 18 | 0 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 0 | 14 | 10 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 117 | 173 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 48 | 31 | 44 | 0 of 10 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 134 | 72 | 134 | 0 of 7 |
| finance_20261112 (daily_event) | $50 | 500 | none | 54 | 41 | 54 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 17 | 18 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 37 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 108 | 37 | 67 | 4 of 13 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 945 | 463 | 463 | 15 of 73 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 6 | 7 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 98 | 98 | 0 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 181 | 148 | 174 | 0 of 36 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 4 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 2 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 5 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 10 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 106 | 57 | 57 | 2 of 6 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 20 | 20 | 5 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 86 | 46 | 63 | 0 of 10 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 10 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 2 | 1 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 14 | 16 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 16 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 16 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 5 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 7 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 6 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 14 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 15 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,243 | 0 | 0 | 158 of 158 |
