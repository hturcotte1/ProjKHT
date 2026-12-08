# Polymarket US recorder: 2026-12-08 02:42 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,299; showing any quote: 4,148
- order books recorded: 4,144, of which 2,755 have orders on both sides
- recorded markets with a twin on polymarket.com: 479; with a two-sided book there too: 452
- twins where the US price is the cheaper one by more than the US fee: 45 (19 on the "Yes" side, 26 on the "No" side)
- took 376 seconds; 0 errors

Taking every one of these at the best US price would cost $274,302, and the gaps add up to $1,094.56. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 98.0c | 224,983 | 1.5c / 1.6c | 0.2c | $414.87 | Fed Decision in January: 50+ bps Increase |
| No | 90.5c | 5,656 | 5.0c / 7.0c | 1.6c | $87.91 | 2028 Presidential Election: Missouri Winner: Democratic Party |
| No | 99.0c | 12,511 | 0.2c / 0.3c | 0.6c | $73.95 | Argentina Presidential Election Winner: Facundo Manes |
| No | 9.4c | 4,421 | 87.0c / 88.0c | 1.7c | $73.53 | 2028 Presidential Election: Oregon Winner: Democratic Party |
| No | 99.0c | 10,479 | 0.1c / 0.2c | 0.7c | $72.42 | Argentina Presidential Election Winner: Mauricio Macri |
| Yes | 11.0c | 6,226 | 13.0c / 17.0c | 0.9c | $57.47 | 2028 Presidential Election: Utah Winner: Democratic Party |
| No | 95.0c | 1,247 | 0.5c / 0.6c | 3.9c | $48.35 | 2027 Minnesota Senate Democratic Nominee: Erin Murphy |
| No | 11.7c | 4,144 | 85.0c / 86.0c | 1.2c | $48.21 | 2028 Presidential Election: Indiana Winner: Republican Party |
| No | 99.0c | 5,957 | 0.2c / 0.4c | 0.5c | $29.26 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 10.4c | 4,616 | 87.0c / 88.0c | 0.6c | $26.54 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 94.0c | 873 | 2.7c / 2.8c | 2.6c | $22.53 | Fed Decision in April: 50+ bps Decrease |
| No | 97.0c | 1,749 | 1.2c / 1.4c | 1.3c | $22.39 | Fed Decision in March: 50+ bps Increase |
| Yes | 89.5c | 3,643 | 91.0c / 92.0c | 0.5c | $16.99 | 2028 Presidential Election: Washington Winner: Democratic Party |
| No | 5.0c | 18 | 31.0c / 33.0c | 61.5c | $11.13 | What Will Be in a US-Iran Deal Before 2028?: Dilution of Iran's Uranium |
| Yes | 98.0c | 5,260 | 98.4c / 98.6c | 0.2c | $9.70 | Another Fed Rate Hike in 2026?: Hike |
| No | 8.0c | 414 | 87.0c / 89.0c | 2.2c | $9.07 | 2027 Minnesota Senate Special Election Winner: Democratic Party |
| No | 97.0c | 859 | 1.6c / 1.7c | 1.0c | $8.42 | Fed Decision in January: 25 bps Decrease |
| Yes | 2.0c | 296 | 5.0c / 7.0c | 2.8c | $8.25 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 5.0c | 8.69 | 13.0c / 14.0c | 80.5c | $6.99 | What Will Be in a US-Iran Deal Before 2028?: Enriched Uranium Surrender |
| No | 5.0c | 9.69 | 27.0c / 29.0c | 65.5c | $6.34 | What Will Be in a US-Iran Deal Before 2028?: Iran Reconstruction Funding |
| No | 5.0c | 8.66 | 26.0c / 28.0c | 66.5c | $5.76 | What Will Be in a US-Iran Deal Before 2028?: 1+ Year Enrichment Moratorium |
| No | 6.2c | 174 | 90.0c / 91.0c | 2.2c | $3.76 | 2028 Presidential Election: Arkansas Winner: Republican Party |
| Yes | 89.9c | 3,491 | 91.0c / 92.0c | 0.1c | $3.53 | 2028 Presidential Election: Idaho Winner: Republican Party |
| Yes | 6.5c | 414 | 8.0c / 10.0c | 0.8c | $3.44 | 2028 Presidential Election: South Dakota Winner: Democratic Party |
| Yes | 3.0c | 196 | 5.0c / 9.0c | 1.7c | $3.29 | 2027 Minnesota Senate Democratic Nominee: Melvin Carter |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 185 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 131 | 117 | 117 | 1 of 28 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 4 | 4 | 4 | 0 of 1 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 18 | 18 | 18 | 0 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 4 | 24 | 10 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 119 | 174 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 48 | 31 | 48 | 0 of 10 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 134 | 74 | 134 | 0 of 7 |
| finance_20261112 (daily_event) | $50 | 500 | none | 54 | 41 | 54 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 17 | 17 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 36 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 108 | 38 | 68 | 4 of 13 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 943 | 498 | 498 | 16 of 74 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 6 | 8 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 88 | 88 | 2 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 277 | 244 | 273 | 0 of 50 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 7 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 3 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 4 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 7 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 127 | 37 | 37 | 3 of 7 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 29 | 29 | 5 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 123 | 59 | 72 | 1 of 13 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 16 | 16 | 16 | 0 of 3 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 2 | 1 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 15 | 16 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 17 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 16 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 7 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 7 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 6 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 14 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 13 | 15 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,140 | 0 | 0 | 145 of 145 |
