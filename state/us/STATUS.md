# Polymarket US recorder: 2027-01-01 17:46 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,791; showing any quote: 5,704
- order books recorded: 5,704, of which 4,432 have orders on both sides
- recorded markets with a twin on polymarket.com: 801; with a two-sided book there too: 763
- twins where the US price is the cheaper one by more than the US fee: 101 (43 on the "Yes" side, 58 on the "No" side)
- took 500 seconds; 0 errors

Taking every one of these at the best US price would cost $332,493, and the gaps add up to $1,072.78. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 99.0c | 275,774 | 0.6c / 0.7c | 0.2c | $527.00 | Fed Decision in March: 50+ bps Decrease |
| No | 99.0c | 36,529 | 0.1c / 0.2c | 0.7c | $252.45 | 2027 Minnesota Senate Democratic Nominee: Dean Phillips |
| No | 98.0c | 4,248 | 0.3c / 0.4c | 1.4c | $58.82 | 2027 Wisconsin Supreme Court Election Winner: Lyndsey Brunette |
| Yes | 13.0c | 800 | 17.0c / 19.0c | 2.8c | $22.05 | 2028 New York Senate Republican Primary Winner: Nick LaLota |
| No | 29.0c | 581 | 65.0c / 66.0c | 2.7c | $15.90 | 2028 Presidential Election: Georgia Winner: Democratic Party |
| Yes | 12.0c | 800 | 15.0c / 23.0c | 1.8c | $14.71 | 2028 Arizona Senate Republican Primary Winner: Eli Crane |
| No | 12.8c | 365 | 68.0c / 82.0c | 4.0c | $14.52 | 2028 Presidential Election: Virginia Winner: Democratic Party |
| No | 5.4c | 1,016 | 92.9c / 93.0c | 1.0c | $10.55 | 2028 Presidential Election: Vermont Winner: Democratic Party |
| Yes | 8.0c | 800 | 10.0c / 12.0c | 1.2c | $9.52 | 2028 Arizona Senate Republican Primary Winner: Doug Ducey |
| Yes | 24.6c | 399 | 29.0c / 30.0c | 2.4c | $9.41 | 2028 Presidential Election: Michigan Winner: Republican Party |
| Yes | 18.6c | 519 | 22.0c / 23.0c | 1.7c | $8.99 | 2028 Presidential Election: Mississippi Winner: Democratic Party |
| No | 99.0c | 1,360 | 0.2c / 0.3c | 0.6c | $8.04 | Bank of Mexico Decision in March?: 50+ bps Increase |
| Yes | 92.1c | 3,663 | 93.1c / 93.2c | 0.2c | $7.31 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| No | 99.0c | 976 | 0.1c / 0.2c | 0.7c | $6.74 | Bank of England Decision in February?: 50+ bps Decrease |
| No | 8.3c | 225 | 86.0c / 88.0c | 2.9c | $6.44 | 2028 Presidential Election: New Jersey Winner: Democratic Party |
| No | 24.0c | 641 | 72.0c / 73.0c | 1.0c | $6.36 | 2028 Presidential Election: Alaska Winner: Republican Party |
| Yes | 13.0c | 800 | 15.0c / 20.0c | 0.8c | $6.05 | 2028 Arizona Senate Republican Primary Winner: Blake Masters |
| Yes | 30.7c | 849 | 33.7c / 33.8c | 0.7c | $5.60 | 2028 Presidential Election: Georgia Winner: Republican Party |
| No | 99.0c | 923 | 0.2c / 0.3c | 0.6c | $5.46 | Bank of England Decision in February?: 25 bps Decrease |
| No | 7.5c | 679 | 89.0c / 91.0c | 0.7c | $5.01 | 2028 Presidential Election: Maryland Winner: Democratic Party |
| No | 30.0c | 283 | 64.0c / 66.0c | 1.7c | $4.78 | 2028 Presidential Election: Pennsylvania Winner: Democratic Party |
| No | 99.0c | 790 | 0.2c / 0.3c | 0.6c | $4.67 | Bank of England Decision in February?: 50+ bps Increase |
| No | 99.0c | 606 | 0.1c / 0.2c | 0.7c | $4.19 | Best Chinese AI Company end of January?: Meituan |
| Yes | 7.3c | 852 | 8.5c / 9.5c | 0.5c | $3.88 | 2028 Presidential Election: Alabama Winner: Democratic Party |
| Yes | 34.0c | 248 | 38.0c / 39.0c | 1.5c | $3.80 | 2027 Mississippi Governor Election Winner: Democratic Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| politics_1000_20270101 (daily_event) | $1,000 | 15,000 | none | 66 | 49 | 66 | 0 of 5 |
| finance_600_20270101 (daily_event) | $600 | 5,000 | none | 2 | 2 | 2 | 0 of 1 |
| politics_600_20270101 (daily_event) | $600 | 10,000 | none | 12 | 8 | 12 | 0 of 2 |
| politics_400_20270101 (daily_event) | $400 | 10,000 | none | 31 | 31 | 31 | 0 of 1 |
| culture_400_20270101 (daily_event) | $400 | 10,000 | none | 90 | 48 | 87 | 0 of 2 |
| tech_200_20270101 (daily_event) | $200 | 5,000 | none | 4 | 4 | 4 | 0 of 1 |
| finance_200_20270101 (daily_event) | $200 | 5,000 | none | 2 | 2 | 2 | 0 of 1 |
| politics_200_20270101 (daily_event) | $200 | 10,000 | none | 43 | 43 | 43 | 0 of 2 |
| macro_series_fomc_20270101 (daily_event) | $200 | 5,000 | none | 20 | 18 | 20 | 0 of 4 |
| culture_200_20270101 (daily_event) | $200 | 10,000 | none | 23 | 8 | 23 | 0 of 2 |
| weather_daily_rain_20261222 (day_of) | $200 | 7,500 | none | 24 | 6 | 5 | 1 of 3 |
| weather_daily_snow_20261222 (day_of) | $200 | 7,500 | none | 24 | 1 | 0 | 2 of 3 |
| usgas_daily_ladder_20261110 (daily_event) | $200 | 800 | none | 17 | 10 | 10 | 0 of 1 |
| tech_series_ai_rankings_100_20270101 (daily_event) | $100 | 2,500 | none | 60 | 11 | 19 | 4 of 6 |
| politics_100_20270101 (daily_event) | $100 | 5,000 | none | 53 | 51 | 52 | 0 of 5 |
| finance_100_20270101 (daily_event) | $100 | 2,500 | none | 4 | 4 | 4 | 0 of 2 |
| kpic_20270101 (daily_event) | $100 | 500 | none | 158 | 150 | 157 | 0 of 30 |
| culture_100_20270101 (daily_event) | $100 | 5,000 | none | 71 | 45 | 71 | 0 of 4 |
| weather_daily_high_temperature_20261222 (day_of) | $75 | 7,500 | none | 180 | 0 | 16 | 24 of 30 |
| politics_60_20270101 (daily_event) | $60 | 2,000 | none | 187 | 185 | 180 | 1 of 24 |
| macro_series_cpi_headline_20270101 (daily_event) | $60 | 1,000 | none | 20 | 19 | 20 | 0 of 2 |
| macro_series_us_gdp_20270101 (daily_event) | $60 | 1,000 | none | 15 | 15 | 14 | 0 of 2 |
| culture_60_20270101 (daily_event) | $60 | 2,000 | none | 107 | 96 | 107 | 0 of 6 |
| macro_60_20270101 (daily_event) | $60 | 1,000 | none | 20 | 20 | 20 | 0 of 2 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 16 | 12 | 15 | 0 of 4 |
| ski_resort_snowfall_20261222 (daily_event) | $50 | 7,500 | none | 495 | 126 | 107 | 1 of 51 |
| finance_40_20270101 (daily_event) | $40 | 1,000 | none | 4 | 4 | 4 | 0 of 1 |
| politics_40_20270101 (daily_event) | $40 | 2,000 | none | 25 | 18 | 24 | 0 of 6 |
| macro_series_jobs_report_20270101 (daily_event) | $40 | 1,000 | none | 11 | 10 | 11 | 0 of 2 |
| culture_40_20270101 (daily_event) | $40 | 1,000 | none | 105 | 72 | 105 | 0 of 8 |
| weather_daily_low_temperature_20261222 (day_of) | $40 | 7,500 | none | 54 | 0 | 5 | 6 of 9 |
| weather_daily_peak_wind_20261222 (day_of) | $40 | 7,500 | none | 54 | 0 | 0 | 9 of 9 |
| usgas_week_month_20270101 (daily_event) | $30 | 500 | none | 69 | 41 | 58 | 0 of 6 |
| macro_series_cpi_core_20270101 (daily_event) | $30 | 500 | none | 20 | 18 | 19 | 0 of 2 |
| macro_series_eggs_20270101 (daily_event) | $25 | 500 | none | 4 | 4 | 4 | 0 of 1 |
| tech_20_20270101 (daily_event) | $20 | 500 | none | 5 | 5 | 5 | 0 of 2 |
| tech_series_ai_rankings_20_20270101 (daily_event) | $20 | 500 | none | 298 | 127 | 140 | 16 of 30 |
| finance_20_20270101 (daily_event) | $20 | 500 | none | 2 | 2 | 2 | 0 of 1 |
| culture_series_billboard_20270101 (daily_event) | $20 | 1,000 | none | 28 | 12 | 26 | 0 of 3 |
| culture_series_netflix_weekly_20270101 (daily_event) | $20 | 1,000 | none | 44 | 7 | 36 | 0 of 4 |
| culture_series_spotify_20270101 (daily_event) | $20 | 1,000 | none | 26 | 1 | 2 | 2 of 3 |
| politics_20_20270101 (daily_event) | $20 | 1,000 | none | 12 | 12 | 12 | 0 of 6 |
| macro_series_treasury_yields_20270101 (daily_event) | $20 | 500 | none | 128 | 122 | 123 | 0 of 18 |
| culture_series_rotten_tomatoes_20270101 (daily_event) | $20 | 1,000 | none | 110 | 76 | 86 | 1 of 11 |
| culture_20_20270101 (daily_event) | $20 | 1,000 | none | 112 | 102 | 112 | 0 of 10 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 10 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 10 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 12 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 6 | 12 | 0 of 2 |
| diesel_day_week_month_20270101 (daily_event) | $15 | 500 | none | 84 | 47 | 64 | 0 of 4 |
| gas_state_20270101 (daily_event) | $15 | 500 | none | 32 | 18 | 22 | 0 of 2 |
| tech_10_20270101 (daily_event) | $10 | 250 | none | 3 | 3 | 2 | 0 of 2 |
| politics_10_20270101 (daily_event) | $10 | 500 | none | 75 | 61 | 75 | 0 of 19 |
| macro_10_20270101 (daily_event) | $10 | 250 | none | 31 | 20 | 28 | 0 of 10 |
| macro_series_international_20270101 (daily_event) | $10 | 250 | none | 132 | 122 | 132 | 0 of 27 |
| culture_10_20270101 (daily_event) | $10 | 500 | none | 77 | 49 | 77 | 0 of 9 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 7 | 6 | 1 | 0 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 16 | 15 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 16 | 11 | 16 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 17 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 9 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 9 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 12 | 0 of 2 |
| tech_5_20270101 (daily_event) | $5 | 100 | none | 173 | 173 | 137 | 0 of 25 |
| culture_5_other_20270101 (daily_event) | $5 | 200 | none | 951 | 704 | 924 | 0 of 130 |
| finance_5_20270101 (daily_event) | $5 | 100 | none | 8 | 8 | 8 | 0 of 3 |
| politics_5_20270101 (daily_event) | $5 | 200 | none | 141 | 111 | 135 | 0 of 49 |
| macro_5_20270101 (daily_event) | $5 | 100 | none | 2 | 2 | 2 | 0 of 2 |
| culture_5_oscars_20270101 (daily_event) | $5 | 200 | none | 156 | 138 | 156 | 0 of 22 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 2 | 1 | 1 | 1 of 2 |
| hormuz_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 18 | 12 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 15 | 0 of 3 |
