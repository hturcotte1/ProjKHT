# Polymarket US recorder: 2026-12-21 21:53 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,573; showing any quote: 5,188
- order books recorded: 5,180, of which 4,148 have orders on both sides
- recorded markets with a twin on polymarket.com: 609; with a two-sided book there too: 594
- twins where the US price is the cheaper one by more than the US fee: 119 (50 on the "Yes" side, 69 on the "No" side)
- took 516 seconds; 0 errors

Taking every one of these at the best US price would cost $827,114, and the gaps add up to $1,892.23. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 99.0c | 724,393 | 0.6c / 0.7c | 0.2c | $1,384.31 | Fed Decision in March: 50+ bps Increase |
| No | 98.0c | 65,078 | 1.1c / 1.4c | 0.4c | $250.16 | Fed Decision in April: 50+ bps Increase |
| No | 99.0c | 7,251 | 0.1c / 0.2c | 0.7c | $50.11 | Bank of Brazil Decision in January?: 50+ bps Decrease |
| No | 97.0c | 10,089 | 1.7c / 2.2c | 0.5c | $48.42 | Fed Decision in June: 50+ bps Decrease |
| No | 99.0c | 8,805 | 0.2c / 0.4c | 0.5c | $43.24 | Bank of Canada Decision in March?: 50+ bps Decrease |
| No | 99.0c | 3,483 | 0.3c / 0.5c | 0.4c | $13.62 | Bank of England Decision in February?: 25 bps Decrease |
| No | 99.0c | 5,873 | 0.2c / 0.7c | 0.2c | $11.22 | Bank of Canada Decision in March?: 25 bps Decrease |
| No | 98.0c | 1,034 | 0.2c / 0.8c | 1.0c | $10.18 | Second-Best Chinese AI Company end of December?: StepFun |
| No | 9.6c | 654 | 87.0c / 88.0c | 1.4c | $9.45 | 2028 Presidential Election: New Jersey Winner: Democratic Party |
| No | 18.1c | 2,398 | 79.0c / 80.0c | 0.3c | $6.46 | 2028 Presidential Election: Mississippi Winner: Republican Party |
| Yes | 17.0c | 443 | 20.0c / 21.0c | 1.4c | $6.41 | 2028 Presidential Election: Mississippi Winner: Democratic Party |
| No | 99.0c | 5,787 | 0.3c / 0.8c | 0.1c | $5.27 | Best Chinese AI Company end of December?: StepFun |
| Yes | 7.0c | 600 | 8.5c / 10.7c | 0.8c | $4.70 | 2028 Presidential Election: Alabama Winner: Democratic Party |
| No | 10.1c | 426 | 87.0c / 88.0c | 0.9c | $3.84 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 27.6c | 1,867 | 69.0c / 70.0c | 0.2c | $3.77 | 2028 Presidential Election: Michigan Winner: Democratic Party |
| Yes | 8.3c | 394 | 10.0c / 11.0c | 0.9c | $3.40 | 2028 Presidential Election: Kentucky Winner: Democratic Party |
| No | 34.7c | 173 | 60.0c / 61.0c | 1.8c | $3.13 | 2028 Presidential Election: Ohio Winner: Republican Party |
| No | 99.0c | 501 | 0.2c / 0.3c | 0.6c | $2.96 | Second-Best Chinese AI Company end of December?: Meituan |
| Yes | 9.2c | 81 | 13.0c / 14.0c | 2.9c | $2.32 | 2028 Presidential Election: West Virginia Winner: Democratic Party |
| No | 24.6c | 627 | 72.0c / 73.0c | 0.4c | $2.26 | 2028 Presidential Election: Alaska Winner: Republican Party |
| Yes | 7.9c | 71 | 11.0c / 13.0c | 2.3c | $1.62 | 2028 Presidential Election: New Mexico Winner: Republican Party |
| No | 89.0c | 16 | 0.1c / 0.2c | 9.7c | $1.53 | World Happiness Report 2027: 2nd place: Israel |
| No | 99.0c | 484 | 0.5c / 0.6c | 0.3c | $1.41 | Best Chinese AI Company end of December?: ByteDance |
| No | 99.0c | 200 | 0.1c / 0.2c | 0.7c | $1.38 | World Happiness Report 2027: 2nd place: Netherlands |
| No | 42.0c | 359 | 54.0c / 55.0c | 0.3c | $1.15 | Argentina Presidential Election Winner: Javier Milei |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| politics_1000_20261207 (daily_event) | $1,000 | 15,000 | 4.5c | 81 | 49 | 49 | 1 of 6 |
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| finance_600_20261215 (daily_event) | $600 | 5,000 | 4.5c | 3 | 3 | 3 | 0 of 1 |
| politics_600_20261207 (daily_event) | $600 | 10,000 | 4.5c | 13 | 7 | 7 | 0 of 2 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 0 | 0 | 1 of 1 |
| tech_400_20261215 (daily_event) | $400 | 5,000 | 4.5c | 12 | 0 | 0 | 1 of 1 |
| culture_400_20261215 (daily_event) | $400 | 10,000 | 4.5c | 103 | 10 | 10 | 1 of 3 |
| politics_400_20261207 (daily_event) | $400 | 10,000 | 4.5c | 31 | 14 | 14 | 0 of 1 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 0 | 0 | 1 of 1 |
| tech_200_20261215 (daily_event) | $200 | 5,000 | 4.5c | 5 | 3 | 3 | 0 of 1 |
| finance_200_20261215 (daily_event) | $200 | 5,000 | 4.5c | 4 | 2 | 2 | 0 of 2 |
| macro_series_fomc_20261215 (daily_event) | $200 | 5,000 | 4.5c | 20 | 15 | 15 | 0 of 4 |
| culture_200_20261209 (daily_event) | $200 | 10,000 | 4.5c | 24 | 10 | 10 | 0 of 2 |
| politics_200_20261207 (daily_event) | $200 | 10,000 | 4.5c | 105 | 2 | 2 | 2 of 4 |
| usgas_daily_ladder_20261110 (daily_event) | $200 | 800 | none | 17 | 11 | 7 | 0 of 1 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 3 | 19 | 10 of 15 |
| tech_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 10 | 5 | 5 | 0 of 1 |
| tech_series_ai_rankings_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 50 | 0 | 0 | 5 of 5 |
| finance_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 6 | 1 | 1 | 1 of 2 |
| kpic_20261215 (daily_event) | $100 | 500 | 6c | 152 | 101 | 101 | 2 of 29 |
| culture_100_20261215 (daily_event) | $100 | 5,000 | 4.5c | 72 | 18 | 18 | 1 of 4 |
| politics_100_20261207 (daily_event) | $100 | 5,000 | 4.5c | 53 | 9 | 9 | 1 of 5 |
| tech_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 12 | 1 | 1 | 0 of 1 |
| macro_series_cpi_headline_20261215 (daily_event) | $60 | 1,000 | 4.5c | 20 | 18 | 18 | 0 of 2 |
| macro_series_us_gdp_20261215 (daily_event) | $60 | 1,000 | 4.5c | 15 | 1 | 1 | 1 of 2 |
| finance_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 11 | 4 | 4 | 0 of 1 |
| culture_60_20261215 (daily_event) | $60 | 2,000 | 4.5c | 112 | 43 | 43 | 0 of 6 |
| macro_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 20 | 0 | 0 | 2 of 2 |
| politics_60_20261207 (daily_event) | $60 | 2,000 | 4.5c | 217 | 25 | 25 | 26 of 33 |
| metals_gold_updown_1h_20261110 (daily_event) | $60 | 3,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 15 | 19 | 0 of 5 |
| usgas_annual_high_low_20261110 (daily_event) | $50 | 1,000 | 6c | 8 | 2 | 2 | 0 of 2 |
| finance_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 18 | 8 | 8 | 0 of 3 |
| culture_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 132 | 43 | 43 | 3 of 9 |
| macro_series_jobs_report_20261215 (daily_event) | $40 | 1,000 | 4.5c | 11 | 4 | 4 | 0 of 2 |
| politics_40_20261207 (daily_event) | $40 | 2,000 | 4.5c | 38 | 5 | 5 | 4 of 8 |
| metals_silver_updown_1h_20261110 (daily_event) | $40 | 2,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| macro_series_cpi_core_20261215 (daily_event) | $30 | 500 | 4.5c | 20 | 14 | 14 | 0 of 2 |
| energy_wti_up_down_1h_20261121 (daily_event) | $30 | 1,500 | 3c | 1 | 0 | 0 | 1 of 1 |
| usgas_week_month_20261110 (daily_event) | $30 | 500 | 6c | 68 | 18 | 18 | 2 of 6 |
| macro_series_eggs_20261215 (daily_event) | $25 | 500 | 4.5c | 4 | 0 | 0 | 1 of 1 |
| tech_20_20261215 (daily_event) | $20 | 500 | 4.5c | 7 | 3 | 3 | 0 of 2 |
| tech_series_ai_rankings_20_20261215 (daily_event) | $20 | 500 | 4.5c | 298 | 47 | 47 | 19 of 30 |
| finance_20_20261215 (daily_event) | $20 | 500 | 4.5c | 3 | 1 | 1 | 0 of 1 |
| macro_series_treasury_yields_20261215 (daily_event) | $20 | 500 | 4.5c | 53 | 0 | 0 | 10 of 10 |
| culture_series_spotify_20261209 (daily_event) | $20 | 1,000 | 4.5c | 28 | 0 | 0 | 4 of 4 |
| culture_20_20261215 (daily_event) | $20 | 1,000 | 4.5c | 155 | 27 | 27 | 4 of 10 |
| culture_series_billboard_20261209 (daily_event) | $20 | 1,000 | 4.5c | 30 | 1 | 1 | 2 of 3 |
| culture_series_netflix_weekly_20261209 (daily_event) | $20 | 1,000 | 4.5c | 28 | 0 | 0 | 4 of 4 |
| culture_series_rotten_tomatoes_20261209 (daily_event) | $20 | 1,000 | 4.5c | 82 | 7 | 7 | 6 of 9 |
| politics_20_20261207 (daily_event) | $20 | 1,000 | 4.5c | 27 | 11 | 11 | 4 of 10 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 5 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 2 | 10 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 8 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 5 | 0 of 2 |
| energy_natgas_up_down_1h_20261121 (daily_event) | $15 | 750 | 3c | 1 | 0 | 0 | 1 of 1 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 124 | 40 | 40 | 2 of 7 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 23 | 23 | 3 of 11 |
| tech_10_20261215 (daily_event) | $10 | 250 | 5.5c | 5 | 1 | 1 | 1 of 2 |
| culture_10_20261215 (daily_event) | $10 | 500 | 5.5c | 135 | 43 | 43 | 2 of 10 |
| macro_10_20261215 (daily_event) | $10 | 250 | 5.5c | 43 | 17 | 17 | 3 of 12 |
| macro_series_international_20261215 (daily_event) | $10 | 250 | 5.5c | 132 | 49 | 49 | 8 of 27 |
| finance_10_20261215 (daily_event) | $10 | 250 | 5.5c | 22 | 0 | 0 | 1 of 1 |
| politics_10_20261208-1 (daily_event) | $10 | 500 | 5.5c | 88 | 28 | 28 | 10 of 26 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 15 | 8 | 3 | 0 of 3 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 10 | 10 | 10 | 0 of 2 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 8 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 5 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 3 | 12 | 0 of 2 |
| tech_5_20261215 (daily_event) | $5 | 100 | 5.5c | 182 | 7 | 7 | 26 of 30 |
| culture_5_other_20261215 (daily_event) | $5 | 200 | 5.5c | 1,649 | 135 | 135 | 85 of 130 |
| finance_5_20261215 (daily_event) | $5 | 100 | 5.5c | 12 | 4 | 4 | 2 of 4 |
| macro_5_20261215 (daily_event) | $5 | 100 | 5.5c | 18 | 3 | 3 | 4 of 6 |
| culture_5_oscars_20261209 (daily_event) | $5 | 200 | 5.5c | 245 | 66 | 66 | 5 of 22 |
| politics_5_20261208 (daily_event) | $5 | 200 | 5.5c | 146 | 83 | 83 | 5 of 52 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
