# Polymarket US recorder: 2026-12-09 00:26 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,083; showing any quote: 4,225
- order books recorded: 4,220, of which 2,873 have orders on both sides
- recorded markets with a twin on polymarket.com: 531; with a two-sided book there too: 497
- twins where the US price is the cheaper one by more than the US fee: 50 (20 on the "Yes" side, 30 on the "No" side)
- took 465 seconds; 0 errors

Taking every one of these at the best US price would cost $313,512, and the gaps add up to $1,809.85. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 98.0c | 223,073 | 1.1c / 1.3c | 0.5c | $1,080.57 | Fed Decision in January: 50+ bps Increase |
| No | 97.0c | 33,270 | 1.9c / 2.2c | 0.5c | $159.66 | Fed Decision in March: 50+ bps Decrease |
| No | 11.8c | 4,151 | 84.0c / 85.0c | 2.1c | $85.30 | 2028 Presidential Election: Indiana Winner: Republican Party |
| No | 99.0c | 11,130 | 0.1c / 0.2c | 0.7c | $76.92 | Argentina Presidential Election Winner: Mauricio Macri |
| No | 9.3c | 4,233 | 87.0c / 88.0c | 1.8c | $75.02 | 2028 Presidential Election: Oregon Winner: Democratic Party |
| No | 99.0c | 10,350 | 0.2c / 0.3c | 0.6c | $61.18 | Argentina Presidential Election Winner: Facundo Manes |
| No | 9.6c | 3,891 | 87.0c / 88.0c | 1.4c | $56.24 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 90.5c | 7,701 | 4.0c / 8.0c | 0.6c | $42.69 | 2028 Presidential Election: Missouri Winner: Democratic Party |
| No | 94.0c | 8,541 | 5.0c / 5.1c | 0.3c | $23.88 | Fed Decision in March: 25 bps Decrease |
| No | 99.0c | 7,423 | 0.3c / 0.6c | 0.3c | $21.61 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 86.2c | 3,767 | 11.0c / 12.0c | 0.5c | $18.51 | 2028 Presidential Election: Virginia Winner: Republican Party |
| Yes | 91.6c | 3,004 | 93.0c / 93.1c | 0.6c | $16.63 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| No | 97.0c | 822 | 1.2c / 1.4c | 1.3c | $10.52 | Fed Decision in March: 50+ bps Increase |
| Yes | 84.1c | 2,424 | 86.0c / 87.0c | 0.4c | $10.40 | 2028 Presidential Election: Virginia Winner: Democratic Party |
| No | 8.0c | 440 | 87.0c / 89.0c | 2.2c | $9.64 | 2027 Minnesota Senate Special Election Winner: Democratic Party |
| Yes | 89.5c | 2,029 | 91.0c / 92.0c | 0.5c | $9.46 | 2028 Presidential Election: Washington Winner: Democratic Party |
| Yes | 2.0c | 291 | 5.0c / 7.0c | 2.8c | $8.11 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 99.0c | 830 | 0.1c / 0.2c | 0.7c | $5.74 | The Voice S30 Winner: Kyle Davis |
| No | 85.0c | 837 | 12.0c / 13.0c | 0.6c | $5.00 | TIME Person of the Year 2026: Adam Hamilton |
| No | 12.9c | 386 | 82.0c / 85.0c | 0.9c | $3.34 | 2028 Presidential Election: Utah Winner: Republican Party |
| Yes | 6.8c | 630 | 8.0c / 9.0c | 0.5c | $3.17 | 2028 Presidential Election: Idaho Winner: Democratic Party |
| Yes | 3.0c | 168 | 5.0c / 9.0c | 1.7c | $2.82 | 2027 Minnesota Senate Democratic Nominee: Melvin Carter |
| Yes | 89.9c | 2,730 | 91.0c / 92.0c | 0.1c | $2.76 | 2028 Presidential Election: Idaho Winner: Republican Party |
| Yes | 6.0c | 188 | 8.0c / 10.0c | 1.4c | $2.60 | 2027 Minnesota Senate Democratic Nominee: Ilhan Omar |
| No | 51.0c | 5.48 | 0.1c / 0.2c | 46.1c | $2.52 | NY-06 House Election Margin of Victory: Democrat 40-45% |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 184 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 156 | 113 | 113 | 5 of 34 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 4 | 3 | 4 | 0 of 1 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 18 | 18 | 18 | 0 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 3 | 29 | 6 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 116 | 168 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 48 | 29 | 47 | 0 of 10 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 134 | 73 | 134 | 0 of 7 |
| finance_20261112 (daily_event) | $50 | 500 | none | 64 | 42 | 57 | 0 of 12 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 15 | 18 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 37 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 106 | 34 | 66 | 4 of 13 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 949 | 479 | 479 | 18 of 76 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 6 | 7 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 89 | 89 | 1 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 299 | 270 | 296 | 0 of 61 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 8 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 8 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 8 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 9 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 127 | 38 | 38 | 3 of 7 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 24 | 24 | 4 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 123 | 68 | 94 | 0 of 13 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 16 | 16 | 16 | 0 of 3 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 11 | 1 | 3 | 1 of 3 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 10 | 10 | 10 | 0 of 2 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 9 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 11 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 8 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 967 | 0 | 0 | 121 of 121 |
