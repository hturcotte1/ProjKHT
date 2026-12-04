# Polymarket US recorder: 2026-12-04 08:28 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,643; showing any quote: 4,307
- order books recorded: 4,303, of which 2,928 have orders on both sides
- recorded markets with a twin on polymarket.com: 539; with a two-sided book there too: 488
- twins where the US price is the cheaper one by more than the US fee: 74 (36 on the "Yes" side, 38 on the "No" side)
- took 433 seconds; 0 errors

Taking every one of these at the best US price would cost $130,015, and the gaps add up to $1,455.36. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 98.0c | 30,339 | 0.7c / 0.8c | 1.0c | $298.66 | Fed Decision in January: 50+ bps Decrease |
| No | 97.0c | 15,186 | 1.0c / 1.2c | 1.5c | $224.74 | Fed Decision in January: 25 bps Decrease |
| Yes | 61.5c | 5,292 | 67.0c / 68.0c | 2.9c | $153.24 | 2028 Presidential Election: North Carolina Winner: Democratic Party |
| No | 94.2c | 5,349 | 0.4c / 3.3c | 1.9c | $101.59 | 2028 Presidential Election: Connecticut Winner: Republican Party |
| No | 95.0c | 10,269 | 3.4c / 3.5c | 1.0c | $100.38 | Fed Decision in March: 25 bps Decrease |
| No | 99.0c | 14,557 | 0.2c / 0.3c | 0.6c | $86.05 | Argentina Presidential Election Winner: Facundo Manes |
| No | 9.4c | 4,479 | 87.0c / 88.0c | 1.7c | $74.50 | 2028 Presidential Election: Oregon Winner: Democratic Party |
| No | 99.0c | 14,393 | 0.2c / 0.4c | 0.5c | $70.68 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 11.7c | 4,115 | 85.0c / 86.0c | 1.2c | $47.88 | 2028 Presidential Election: Indiana Winner: Republican Party |
| No | 99.0c | 4,593 | 0.1c / 0.2c | 0.7c | $31.74 | Argentina Presidential Election Winner: Mauricio Macri |
| No | 90.5c | 5,474 | 5.0c / 8.0c | 0.6c | $30.34 | 2028 Presidential Election: Missouri Winner: Democratic Party |
| No | 10.4c | 4,121 | 87.0c / 88.0c | 0.6c | $23.69 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| Yes | 98.0c | 8,267 | 98.5c / 98.7c | 0.3c | $23.51 | Another Fed Rate Hike in 2026?: Hike |
| No | 97.0c | 5,003 | 0.7c / 2.3c | 0.4c | $19.01 | 2027 Minnesota Senate Democratic Nominee: Betty McCollum |
| Yes | 13.6c | 475 | 18.0c / 20.0c | 3.1c | $14.77 | 2028 Presidential Election: Maine Winner: Republican Party |
| Yes | 3.5c | 435 | 7.0c / 8.0c | 3.1c | $13.61 | 2028 Presidential Election: Vermont Winner: Republican Party |
| Yes | 89.5c | 2,811 | 91.0c / 92.0c | 0.5c | $13.11 | 2028 Presidential Election: Washington Winner: Democratic Party |
| No | 96.0c | 567 | 1.1c / 1.4c | 2.2c | $12.34 | Fed Decision in January: 50+ bps Increase |
| No | 5.2c | 450 | 91.0c / 92.0c | 2.3c | $10.16 | 2028 Presidential Election: Delaware Winner: Democratic Party |
| No | 8.0c | 457 | 87.0c / 89.0c | 2.2c | $10.00 | 2027 Minnesota Senate Special Election Winner: Democratic Party |
| No | 89.8c | 5,190 | 8.0c / 9.0c | 0.2c | $9.99 | 2028 Presidential Election: Colorado Winner: Republican Party |
| No | 93.0c | 292 | 1.5c / 3.0c | 3.3c | $9.61 | Fed Decision in April: 50+ bps Increase |
| No | 97.0c | 579 | 1.0c / 1.1c | 1.6c | $9.15 | Fed Decision in March: 50+ bps Increase |
| Yes | 1.0c | 800 | 2.1c / 2.2c | 1.0c | $7.93 | TIME Person of the Year 2026: Marco Rubio |
| No | 7.2c | 130 | 87.0c / 88.0c | 4.1c | $5.29 | 2028 Presidential Election: Alabama Winner: Republican Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 181 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 96 | 88 | 88 | 0 of 21 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 37 | 25 | 34 | 0 of 2 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 18 | 18 | 18 | 0 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 60 | 5 | 2 | 6 of 10 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 136 | 172 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 48 | 31 | 48 | 0 of 10 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 128 | 64 | 128 | 0 of 6 |
| finance_20261112 (daily_event) | $50 | 500 | none | 54 | 45 | 54 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 18 | 18 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 38 | 37 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 107 | 36 | 67 | 4 of 13 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 956 | 406 | 406 | 18 of 74 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 2 | 7 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 90 | 90 | 1 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 174 | 132 | 163 | 0 of 36 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 11 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 10 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 9 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 12 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 106 | 57 | 57 | 2 of 6 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 27 | 27 | 2 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 105 | 61 | 77 | 0 of 12 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 9 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 2 | 0 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 14 | 12 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 14 | 12 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 14 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 15 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 10 | 10 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 11 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 11 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 12 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 12 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 12 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,529 | 0 | 0 | 194 of 194 |
