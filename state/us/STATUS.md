# Polymarket US recorder: 2026-12-09 11:59 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 6,981; showing any quote: 4,188
- order books recorded: 4,181, of which 2,848 have orders on both sides
- recorded markets with a twin on polymarket.com: 505; with a two-sided book there too: 451
- twins where the US price is the cheaper one by more than the US fee: 41 (15 on the "Yes" side, 26 on the "No" side)
- took 460 seconds; 0 errors

Taking every one of these at the best US price would cost $165,523, and the gaps add up to $1,602.63. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 97.0c | 36,349 | 1.2c / 1.4c | 1.3c | $465.23 | Fed Decision in January: 50+ bps Increase |
| No | 97.0c | 41,376 | 1.2c / 1.7c | 1.0c | $405.45 | Fed Decision in March: 50+ bps Increase |
| No | 97.0c | 20,777 | 1.7c / 1.8c | 0.9c | $182.81 | Fed Decision in March: 50+ bps Decrease |
| No | 9.3c | 4,402 | 87.0c / 88.0c | 1.8c | $78.00 | 2028 Presidential Election: Oregon Winner: Democratic Party |
| No | 11.8c | 3,478 | 84.0c / 85.0c | 2.1c | $71.47 | 2028 Presidential Election: Indiana Winner: Republican Party |
| No | 99.0c | 11,965 | 0.2c / 0.3c | 0.6c | $70.73 | Argentina Presidential Election Winner: Facundo Manes |
| No | 99.0c | 9,940 | 0.1c / 0.2c | 0.7c | $68.70 | Argentina Presidential Election Winner: Mauricio Macri |
| No | 9.6c | 3,443 | 87.0c / 88.0c | 1.4c | $49.76 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 90.5c | 6,709 | 7.0c / 8.0c | 0.6c | $37.19 | 2028 Presidential Election: Missouri Winner: Democratic Party |
| No | 99.0c | 10,459 | 0.3c / 0.6c | 0.3c | $30.44 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 94.0c | 976 | 2.6c / 2.8c | 2.6c | $25.19 | Fed Decision in April: 50+ bps Decrease |
| Yes | 91.6c | 2,685 | 93.0c / 93.1c | 0.6c | $14.86 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| No | 86.2c | 2,649 | 11.0c / 12.0c | 0.5c | $13.02 | 2028 Presidential Election: Virginia Winner: Republican Party |
| Yes | 84.0c | 2,315 | 86.0c / 87.0c | 0.5c | $12.07 | 2028 Presidential Election: Virginia Winner: Democratic Party |
| Yes | 89.5c | 2,506 | 91.0c / 92.0c | 0.5c | $11.68 | 2028 Presidential Election: Washington Winner: Democratic Party |
| No | 99.0c | 11,573 | 0.4c / 0.8c | 0.1c | $10.54 | Argentina Presidential Election Winner: Dante Gebel |
| No | 8.0c | 481 | 88.0c / 89.0c | 2.2c | $10.53 | 2027 Minnesota Senate Special Election Winner: Democratic Party |
| Yes | 2.0c | 357 | 5.0c / 15.0c | 2.8c | $9.95 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 12.9c | 620 | 82.0c / 85.0c | 0.9c | $5.36 | 2028 Presidential Election: Utah Winner: Republican Party |
| Yes | 4.9c | 394 | 6.5c / 7.5c | 1.1c | $4.28 | 2028 Presidential Election: Delaware Winner: Republican Party |
| No | 95.0c | 5,422 | 4.2c / 4.4c | 0.1c | $4.20 | Prime Minister of Israel After the Next Election: Benjamin Netanyahu |
| No | 5.6c | 360 | 91.0c / 93.0c | 0.8c | $2.95 | 2028 Presidential Election: Hawaii Winner: Democratic Party |
| Yes | 8.0c | 246 | 10.0c / 12.0c | 1.2c | $2.93 | 2027 Minnesota Senate Special Election Winner: Republican Party |
| No | 90.0c | 237 | 7.0c / 8.0c | 1.0c | $2.39 | TIME Person of the Year 2026: Mark Carney |
| Yes | 23.0c | 116 | 27.0c / 28.0c | 2.1c | $2.37 | 2027 Mississippi Governor Republican Nominee: Lynn Fitch |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 183 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 156 | 107 | 107 | 6 of 34 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 4 | 3 | 4 | 0 of 1 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 18 | 18 | 18 | 0 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 6 | 0 | 10 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 115 | 169 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 48 | 30 | 48 | 0 of 10 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 134 | 73 | 134 | 0 of 7 |
| metals_gold_updown_1h_20261110 (daily_event) | $60 | 3,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| finance_20261112 (daily_event) | $50 | 500 | none | 64 | 46 | 64 | 0 of 12 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 16 | 19 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 38 | 38 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 105 | 35 | 65 | 4 of 13 |
| metals_silver_updown_1h_20261110 (daily_event) | $40 | 2,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 949 | 440 | 440 | 18 of 76 |
| energy_wti_up_down_1h_20261121 (daily_event) | $30 | 1,500 | 3c | 1 | 0 | 0 | 1 of 1 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 6 | 8 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 89 | 89 | 1 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 299 | 270 | 296 | 0 of 61 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 11 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 10 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 8 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 10 | 0 of 2 |
| energy_natgas_up_down_1h_20261121 (daily_event) | $15 | 750 | 3c | 1 | 0 | 0 | 1 of 1 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 127 | 55 | 55 | 3 of 7 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 22 | 22 | 5 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 123 | 64 | 91 | 0 of 13 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 16 | 16 | 16 | 0 of 3 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 11 | 1 | 4 | 1 of 3 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 10 | 10 | 10 | 0 of 2 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 9 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 9 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 8 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 920 | 0 | 0 | 115 of 115 |
