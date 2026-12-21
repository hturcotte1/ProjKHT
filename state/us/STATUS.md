# Polymarket US recorder: 2026-12-21 13:32 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,558; showing any quote: 5,036
- order books recorded: 5,036, of which 4,089 have orders on both sides
- recorded markets with a twin on polymarket.com: 518; with a two-sided book there too: 491
- twins where the US price is the cheaper one by more than the US fee: 110 (46 on the "Yes" side, 64 on the "No" side)
- took 446 seconds; 0 errors

Taking every one of these at the best US price would cost $264,403, and the gaps add up to $1,325.23. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 98.0c | 82,899 | 1.0c / 1.1c | 0.7c | $567.36 | Fed Decision in January: 50+ bps Increase |
| No | 96.0c | 25,944 | 2.0c / 2.3c | 1.3c | $331.47 | Fed Decision in June: 50+ bps Decrease |
| No | 99.0c | 142,208 | 0.6c / 0.7c | 0.2c | $271.76 | Fed Decision in March: 50+ bps Increase |
| No | 99.0c | 5,107 | 0.1c / 0.2c | 0.7c | $35.29 | Bank of Brazil Decision in January?: 50+ bps Decrease |
| No | 99.0c | 4,029 | 0.2c / 0.4c | 0.5c | $19.78 | Bank of Canada Decision in March?: 50+ bps Decrease |
| No | 9.6c | 656 | 87.0c / 88.0c | 1.4c | $9.48 | 2028 Presidential Election: New Jersey Winner: Democratic Party |
| No | 98.0c | 762 | 0.2c / 0.8c | 1.0c | $7.50 | Second-Best Chinese AI Company end of December?: StepFun |
| No | 18.1c | 2,417 | 79.0c / 80.0c | 0.3c | $6.51 | 2028 Presidential Election: Mississippi Winner: Republican Party |
| Yes | 15.0c | 345 | 18.0c / 40.0c | 1.6c | $5.51 | US Birth Rate in 2026? (Per 1000 Women): 52.5+ |
| No | 24.6c | 1,413 | 72.0c / 73.0c | 0.4c | $5.08 | 2028 Presidential Election: Alaska Winner: Republican Party |
| Yes | 7.0c | 602 | 8.5c / 10.7c | 0.8c | $4.72 | 2028 Presidential Election: Alabama Winner: Democratic Party |
| No | 10.1c | 522 | 87.0c / 88.0c | 0.9c | $4.70 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 99.0c | 1,515 | 0.2c / 0.6c | 0.3c | $4.41 | Bank of Canada Decision in March?: 25 bps Decrease |
| No | 27.6c | 1,867 | 69.0c / 70.0c | 0.2c | $3.77 | 2028 Presidential Election: Michigan Winner: Democratic Party |
| No | 90.0c | 64 | 0.8c / 3.1c | 5.9c | $3.76 | Bank of England Decision in April?: 50+ bps Increase |
| Yes | 8.3c | 396 | 10.0c / 11.0c | 0.9c | $3.42 | 2028 Presidential Election: Kentucky Winner: Democratic Party |
| No | 34.7c | 173 | 60.0c / 61.0c | 1.8c | $3.13 | 2028 Presidential Election: Ohio Winner: Republican Party |
| No | 99.0c | 501 | 0.2c / 0.3c | 0.6c | $2.96 | Second-Best Chinese AI Company end of December?: Meituan |
| No | 98.0c | 903 | 1.1c / 1.5c | 0.3c | $2.57 | Fed Decision in April: 50+ bps Increase |
| No | 12.0c | 283 | 85.0c / 86.0c | 0.8c | $2.37 | Bank of Mexico Decision in February?: No Change |
| Yes | 17.0c | 518 | 19.0c / 20.0c | 0.4c | $2.32 | 2028 Presidential Election: Mississippi Winner: Democratic Party |
| Yes | 7.9c | 70 | 11.0c / 13.0c | 2.3c | $1.61 | 2028 Presidential Election: New Mexico Winner: Republican Party |
| No | 89.0c | 16 | 0.1c / 0.2c | 9.7c | $1.53 | World Happiness Report 2027: 2nd place: Israel |
| No | 33.0c | 259 | 63.0c / 64.0c | 0.6c | $1.47 | 2027 Louisiana Governor Election Winner: Republican Party |
| No | 99.0c | 484 | 0.5c / 0.6c | 0.3c | $1.41 | Best Chinese AI Company end of December?: ByteDance |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| politics_1000_20261207 (daily_event) | $1,000 | 15,000 | 4.5c | 81 | 49 | 49 | 1 of 6 |
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| finance_600_20261215 (daily_event) | $600 | 5,000 | 4.5c | 3 | 2 | 2 | 0 of 1 |
| politics_600_20261207 (daily_event) | $600 | 10,000 | 4.5c | 13 | 7 | 7 | 0 of 2 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| tech_400_20261215 (daily_event) | $400 | 5,000 | 4.5c | 12 | 0 | 0 | 1 of 1 |
| culture_400_20261215 (daily_event) | $400 | 10,000 | 4.5c | 120 | 33 | 33 | 2 of 4 |
| politics_400_20261207 (daily_event) | $400 | 10,000 | 4.5c | 30 | 12 | 12 | 0 of 1 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| tech_200_20261215 (daily_event) | $200 | 5,000 | 4.5c | 5 | 3 | 3 | 0 of 1 |
| finance_200_20261215 (daily_event) | $200 | 5,000 | 4.5c | 4 | 1 | 1 | 1 of 2 |
| macro_series_fomc_20261215 (daily_event) | $200 | 5,000 | 4.5c | 20 | 14 | 14 | 0 of 4 |
| culture_200_20261209 (daily_event) | $200 | 10,000 | 4.5c | 33 | 13 | 13 | 1 of 3 |
| politics_200_20261207 (daily_event) | $200 | 10,000 | 4.5c | 105 | 1 | 1 | 3 of 4 |
| usgas_daily_ladder_20261110 (daily_event) | $200 | 800 | none | 17 | 10 | 11 | 0 of 1 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 1 | 0 | 14 of 15 |
| tech_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 14 | 4 | 4 | 1 of 2 |
| tech_series_ai_rankings_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 50 | 0 | 0 | 5 of 5 |
| finance_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 6 | 1 | 1 | 1 of 2 |
| kpic_20261215 (daily_event) | $100 | 500 | 6c | 147 | 95 | 95 | 3 of 28 |
| culture_100_20261215 (daily_event) | $100 | 5,000 | 4.5c | 72 | 19 | 19 | 1 of 4 |
| politics_100_20261207 (daily_event) | $100 | 5,000 | 4.5c | 53 | 8 | 8 | 1 of 5 |
| tech_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 12 | 1 | 1 | 0 of 1 |
| macro_series_cpi_headline_20261215 (daily_event) | $60 | 1,000 | 4.5c | 20 | 16 | 16 | 0 of 2 |
| macro_series_us_gdp_20261215 (daily_event) | $60 | 1,000 | 4.5c | 15 | 0 | 0 | 2 of 2 |
| finance_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 11 | 3 | 3 | 0 of 1 |
| culture_60_20261215 (daily_event) | $60 | 2,000 | 4.5c | 112 | 47 | 47 | 0 of 6 |
| macro_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 20 | 0 | 0 | 2 of 2 |
| politics_60_20261207 (daily_event) | $60 | 2,000 | 4.5c | 215 | 23 | 23 | 27 of 33 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 14 | 19 | 0 of 5 |
| usgas_annual_high_low_20261110 (daily_event) | $50 | 1,000 | 6c | 8 | 3 | 3 | 0 of 2 |
| tech_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 3 | 0 | 0 | 1 of 1 |
| finance_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 18 | 8 | 8 | 0 of 3 |
| culture_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 132 | 43 | 43 | 3 of 9 |
| macro_series_jobs_report_20261215 (daily_event) | $40 | 1,000 | 4.5c | 11 | 5 | 5 | 0 of 2 |
| politics_40_20261207 (daily_event) | $40 | 2,000 | 4.5c | 38 | 6 | 6 | 4 of 8 |
| macro_series_cpi_core_20261215 (daily_event) | $30 | 500 | 4.5c | 20 | 14 | 14 | 0 of 2 |
| usgas_week_month_20261110 (daily_event) | $30 | 500 | 6c | 47 | 17 | 17 | 2 of 5 |
| macro_series_eggs_20261215 (daily_event) | $25 | 500 | 4.5c | 4 | 0 | 0 | 1 of 1 |
| tech_20_20261215 (daily_event) | $20 | 500 | 4.5c | 7 | 3 | 3 | 0 of 2 |
| tech_series_ai_rankings_20_20261215 (daily_event) | $20 | 500 | 4.5c | 298 | 44 | 44 | 19 of 30 |
| finance_20_20261215 (daily_event) | $20 | 500 | 4.5c | 3 | 1 | 1 | 0 of 1 |
| macro_series_treasury_yields_20261215 (daily_event) | $20 | 500 | 4.5c | 53 | 1 | 1 | 9 of 10 |
| culture_series_spotify_20261209 (daily_event) | $20 | 1,000 | 4.5c | 28 | 1 | 1 | 3 of 4 |
| culture_20_20261215 (daily_event) | $20 | 1,000 | 4.5c | 155 | 25 | 25 | 4 of 10 |
| culture_series_billboard_20261209 (daily_event) | $20 | 1,000 | 4.5c | 52 | 5 | 5 | 3 of 5 |
| culture_series_netflix_weekly_20261209 (daily_event) | $20 | 1,000 | 4.5c | 28 | 0 | 0 | 4 of 4 |
| culture_series_rotten_tomatoes_20261209 (daily_event) | $20 | 1,000 | 4.5c | 91 | 12 | 12 | 8 of 11 |
| politics_20_20261207 (daily_event) | $20 | 1,000 | 4.5c | 27 | 12 | 12 | 3 of 10 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 5 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 1 | 12 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 8 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 6 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 103 | 45 | 45 | 1 of 6 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 77 | 24 | 24 | 1 of 10 |
| tech_10_20261215 (daily_event) | $10 | 250 | 5.5c | 5 | 0 | 0 | 2 of 2 |
| culture_10_20261215 (daily_event) | $10 | 500 | 5.5c | 158 | 48 | 48 | 3 of 12 |
| macro_10_20261215 (daily_event) | $10 | 250 | 5.5c | 43 | 17 | 17 | 4 of 12 |
| macro_series_international_20261215 (daily_event) | $10 | 250 | 5.5c | 132 | 42 | 42 | 9 of 27 |
| finance_10_20261215 (daily_event) | $10 | 250 | 5.5c | 22 | 0 | 0 | 1 of 1 |
| politics_10_20261208-1 (daily_event) | $10 | 500 | 5.5c | 88 | 25 | 25 | 12 of 26 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 10 | 3 | 6 | 1 of 3 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 10 | 10 | 10 | 0 of 2 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 8 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 5 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 3 | 12 | 0 of 2 |
| tech_5_20261215 (daily_event) | $5 | 100 | 5.5c | 182 | 7 | 7 | 27 of 30 |
| culture_5_other_20261215 (daily_event) | $5 | 200 | 5.5c | 1,649 | 134 | 134 | 85 of 130 |
| finance_5_20261215 (daily_event) | $5 | 100 | 5.5c | 12 | 4 | 4 | 2 of 4 |
| macro_5_20261215 (daily_event) | $5 | 100 | 5.5c | 18 | 3 | 3 | 4 of 6 |
| culture_5_oscars_20261209 (daily_event) | $5 | 200 | 5.5c | 245 | 57 | 57 | 7 of 22 |
| politics_5_20261208 (daily_event) | $5 | 200 | 5.5c | 141 | 82 | 82 | 6 of 52 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
