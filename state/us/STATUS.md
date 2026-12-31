# Polymarket US recorder: 2026-12-31 06:11 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,875; showing any quote: 5,291
- order books recorded: 5,287, of which 3,761 have orders on both sides
- recorded markets with a twin on polymarket.com: 746; with a two-sided book there too: 702
- twins where the US price is the cheaper one by more than the US fee: 71 (25 on the "Yes" side, 46 on the "No" side)
- took 474 seconds; 0 errors

Taking every one of these at the best US price would cost $484,301, and the gaps add up to $1,169.25. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 99.0c | 436,120 | 0.6c / 0.7c | 0.2c | $833.43 | Fed Decision in January: 50+ bps Increase |
| No | 98.0c | 3,666 | 0.3c / 0.4c | 1.4c | $50.75 | 2027 Wisconsin Supreme Court Election Winner: Lyndsey Brunette |
| No | 99.0c | 7,346 | 0.2c / 0.3c | 0.6c | $43.42 | Bank of England Decision in February?: 50+ bps Decrease |
| Yes | 22.0c | 1,084 | 27.0c / 34.0c | 3.1c | $33.75 | Will CoreWeave (CRWV) beat Q4 2026 quarterly earnings?: GAAP EPS Above -$0.61 |
| No | 92.0c | 12,766 | 6.0c / 7.0c | 0.2c | $24.31 | Fed Decision in June: 25 bps Decrease |
| No | 98.0c | 1,209 | 0.5c / 0.6c | 1.2c | $14.32 | Bank of Canada Decision in April?: 25 bps Decrease |
| No | 99.0c | 2,010 | 0.1c / 0.2c | 0.7c | $13.89 | 2027 Minnesota Senate Democratic Nominee: Dean Phillips |
| No | 99.0c | 2,009 | 0.1c / 0.2c | 0.7c | $13.88 | 2027 Minnesota Senate Democratic Nominee: Jen McEwen |
| No | 5.4c | 940 | 92.9c / 93.0c | 1.0c | $9.76 | 2028 Presidential Election: Vermont Winner: Democratic Party |
| Yes | 92.1c | 4,752 | 93.1c / 93.8c | 0.2c | $9.49 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| No | 99.0c | 1,177 | 0.1c / 0.2c | 0.7c | $8.13 | Bank of Canada Decision in January?: 25 bps Decrease |
| Yes | 34.0c | 515 | 38.0c / 39.0c | 1.5c | $7.88 | 2027 Mississippi Governor Election Winner: Democratic Party |
| No | 98.0c | 865 | 0.5c / 0.9c | 0.9c | $7.65 | Bank of Canada Decision in March?: 25 bps Decrease |
| No | 99.0c | 1,105 | 0.1c / 0.2c | 0.7c | $7.64 | Bank of Canada Decision in January?: 50+ bps Decrease |
| No | 8.3c | 252 | 86.0c / 88.0c | 2.9c | $7.22 | 2028 Presidential Election: New Jersey Winner: Democratic Party |
| No | 99.0c | 1,834 | 0.3c / 0.5c | 0.4c | $7.17 | Bank of England Decision in February?: 50+ bps Increase |
| No | 99.0c | 1,099 | 0.2c / 0.3c | 0.6c | $6.50 | Bank of England Decision in February?: 25 bps Decrease |
| Yes | 6.4c | 534 | 8.1c / 9.1c | 1.0c | $5.56 | 2028 Presidential Election: Maryland Winner: Republican Party |
| No | 24.1c | 626 | 72.0c / 73.0c | 0.9c | $5.55 | 2028 Presidential Election: Alaska Winner: Republican Party |
| No | 99.0c | 5,072 | 0.2c / 0.8c | 0.1c | $4.62 | Bank of Brazil Decision in March?: 50+ bps Increase |
| Yes | 8.2c | 441 | 10.0c / 11.0c | 1.0c | $4.29 | 2028 Presidential Election: Kentucky Winner: Democratic Party |
| No | 99.0c | 4,343 | 0.6c / 0.8c | 0.1c | $3.96 | Bank of Brazil Decision in January?: 25 bps Increase |
| Yes | 4.8c | 530 | 6.0c / 7.0c | 0.7c | $3.69 | 2028 Presidential Election: Illinois Winner: Republican Party |
| No | 13.5c | 296 | 82.0c / 84.0c | 1.2c | $3.60 | 2028 Presidential Election: Maine Winner: Democratic Party |
| No | 19.0c | 1,084 | 78.0c / 79.0c | 0.3c | $3.33 | 2028 Presidential Election: Mississippi Winner: Republican Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| politics_1000_20261207 (daily_event) | $1,000 | 15,000 | 4.5c | 82 | 49 | 49 | 2 of 6 |
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| finance_600_20261215 (daily_event) | $600 | 5,000 | 4.5c | 3 | 2 | 2 | 0 of 1 |
| politics_600_20261207 (daily_event) | $600 | 10,000 | 4.5c | 13 | 8 | 8 | 0 of 2 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| tech_400_20261215 (daily_event) | $400 | 5,000 | 4.5c | 12 | 2 | 2 | 0 of 1 |
| culture_400_20261215 (daily_event) | $400 | 10,000 | 4.5c | 90 | 9 | 9 | 0 of 2 |
| politics_400_20261207 (daily_event) | $400 | 10,000 | 4.5c | 31 | 18 | 18 | 0 of 1 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| weather_daily_rain_20261222 (day_of) | $200 | 7,500 | none | 19 | 5 | 1 | 1 of 3 |
| weather_daily_snow_20261222 (day_of) | $200 | 7,500 | none | 18 | 0 | 0 | 2 of 2 |
| tech_200_20261215 (daily_event) | $200 | 5,000 | 4.5c | 5 | 2 | 2 | 0 of 1 |
| finance_200_20261215 (daily_event) | $200 | 5,000 | 4.5c | 4 | 3 | 3 | 0 of 2 |
| macro_series_fomc_20261215 (daily_event) | $200 | 5,000 | 4.5c | 20 | 16 | 16 | 0 of 4 |
| culture_200_20261209 (daily_event) | $200 | 10,000 | 4.5c | 24 | 5 | 5 | 0 of 2 |
| politics_200_20261207 (daily_event) | $200 | 10,000 | 4.5c | 106 | 7 | 7 | 3 of 4 |
| tech_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 9 | 0 | 0 | 1 of 1 |
| tech_series_ai_rankings_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 50 | 0 | 0 | 5 of 5 |
| finance_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 6 | 1 | 1 | 1 of 2 |
| kpic_20261215 (daily_event) | $100 | 500 | 6c | 168 | 102 | 102 | 3 of 31 |
| culture_100_20261215 (daily_event) | $100 | 5,000 | 4.5c | 71 | 19 | 19 | 1 of 4 |
| politics_100_20261207 (daily_event) | $100 | 5,000 | 4.5c | 54 | 18 | 18 | 0 of 5 |
| weather_daily_high_temperature_20261222 (day_of) | $75 | 7,500 | none | 138 | 19 | 27 | 16 of 23 |
| tech_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 12 | 0 | 0 | 1 of 1 |
| macro_series_cpi_headline_20261215 (daily_event) | $60 | 1,000 | 4.5c | 20 | 17 | 17 | 0 of 2 |
| macro_series_us_gdp_20261215 (daily_event) | $60 | 1,000 | 4.5c | 15 | 6 | 6 | 0 of 2 |
| finance_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 11 | 1 | 1 | 0 of 1 |
| culture_60_20261215 (daily_event) | $60 | 2,000 | 4.5c | 108 | 78 | 78 | 0 of 6 |
| macro_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 20 | 14 | 14 | 0 of 2 |
| politics_60_20261207 (daily_event) | $60 | 2,000 | 4.5c | 201 | 35 | 35 | 22 of 28 |
| ski_resort_snowfall_20261222 (daily_event) | $50 | 7,500 | none | 555 | 465 | 424 | 7 of 59 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 17 | 12 | 16 | 0 of 4 |
| usgas_annual_high_low_20261110 (daily_event) | $50 | 1,000 | 6c | 8 | 0 | 0 | 2 of 2 |
| weather_daily_low_temperature_20261222 (day_of) | $40 | 7,500 | none | 36 | 0 | 1 | 5 of 6 |
| weather_daily_peak_wind_20261222 (day_of) | $40 | 7,500 | none | 42 | 4 | 3 | 5 of 7 |
| finance_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 18 | 2 | 2 | 2 of 3 |
| macro_series_jobs_report_20261215 (daily_event) | $40 | 1,000 | 4.5c | 11 | 8 | 8 | 0 of 2 |
| culture_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 105 | 46 | 46 | 1 of 8 |
| politics_40_20261207 (daily_event) | $40 | 2,000 | 4.5c | 37 | 2 | 2 | 6 of 8 |
| macro_series_cpi_core_20261215 (daily_event) | $30 | 500 | 4.5c | 20 | 16 | 16 | 0 of 2 |
| usgas_week_month_20261110 (daily_event) | $30 | 500 | 6c | 41 | 3 | 3 | 2 of 3 |
| macro_series_eggs_20261215 (daily_event) | $25 | 500 | 4.5c | 4 | 0 | 0 | 1 of 1 |
| tech_20_20261215 (daily_event) | $20 | 500 | 4.5c | 6 | 2 | 2 | 1 of 2 |
| tech_series_ai_rankings_20_20261215 (daily_event) | $20 | 500 | 4.5c | 298 | 2 | 2 | 28 of 30 |
| finance_20_20261215 (daily_event) | $20 | 500 | 4.5c | 3 | 0 | 0 | 1 of 1 |
| macro_series_treasury_yields_20261215 (daily_event) | $20 | 500 | 4.5c | 53 | 2 | 2 | 8 of 10 |
| culture_20_20261215 (daily_event) | $20 | 1,000 | 4.5c | 112 | 52 | 52 | 1 of 10 |
| culture_series_billboard_20261209 (daily_event) | $20 | 1,000 | 4.5c | 28 | 0 | 0 | 3 of 3 |
| culture_series_netflix_weekly_20261209 (daily_event) | $20 | 1,000 | 4.5c | 44 | 0 | 0 | 4 of 4 |
| culture_series_spotify_20261209 (daily_event) | $20 | 1,000 | 4.5c | 27 | 0 | 0 | 3 of 3 |
| culture_series_rotten_tomatoes_20261209 (daily_event) | $20 | 1,000 | 4.5c | 89 | 11 | 11 | 6 of 9 |
| politics_20_20261207 (daily_event) | $20 | 1,000 | 4.5c | 27 | 9 | 9 | 4 of 10 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 7 | 8 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 7 | 9 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 10 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 7 | 10 | 0 of 2 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 21 | 0 | 0 | 1 of 1 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 21 | 6 | 6 | 0 of 1 |
| tech_10_20261215 (daily_event) | $10 | 250 | 5.5c | 5 | 1 | 1 | 1 of 2 |
| macro_10_20261215 (daily_event) | $10 | 250 | 5.5c | 43 | 5 | 5 | 9 of 12 |
| macro_series_international_20261215 (daily_event) | $10 | 250 | 5.5c | 129 | 84 | 84 | 2 of 26 |
| finance_10_20261215 (daily_event) | $10 | 250 | 5.5c | 22 | 0 | 0 | 1 of 1 |
| culture_10_20261215 (daily_event) | $10 | 500 | 5.5c | 78 | 39 | 39 | 0 of 9 |
| politics_10_20261208-1 (daily_event) | $10 | 500 | 5.5c | 88 | 34 | 34 | 10 of 26 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 15 | 5 | 7 | 0 of 3 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 10 | 10 | 0 of 2 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 10 | 5 | 9 | 0 of 2 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 7 | 10 | 0 of 2 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 6 | 12 | 0 of 2 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 10 | 9 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 8 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 10 | 10 | 0 of 2 |
| tech_5_20261215 (daily_event) | $5 | 100 | 5.5c | 182 | 12 | 12 | 24 of 30 |
| culture_5_other_20261215 (daily_event) | $5 | 200 | 5.5c | 952 | 185 | 185 | 66 of 130 |
| finance_5_20261215 (daily_event) | $5 | 100 | 5.5c | 12 | 3 | 3 | 1 of 4 |
| macro_5_20261215 (daily_event) | $5 | 100 | 5.5c | 16 | 2 | 2 | 4 of 6 |
| culture_5_oscars_20261209 (daily_event) | $5 | 200 | 5.5c | 156 | 58 | 58 | 7 of 22 |
| politics_5_20261208 (daily_event) | $5 | 200 | 5.5c | 143 | 91 | 91 | 6 of 51 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 0 | 0 | 1 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 11 | 9 | 0 of 2 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 7 | 0 of 2 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 11 | 8 | 0 of 2 |
