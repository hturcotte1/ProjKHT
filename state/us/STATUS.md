# Polymarket US recorder: 2027-01-02 10:52 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,752; showing any quote: 5,649
- order books recorded: 5,649, of which 4,598 have orders on both sides
- recorded markets with a twin on polymarket.com: 800; with a two-sided book there too: 775
- twins where the US price is the cheaper one by more than the US fee: 104 (47 on the "Yes" side, 57 on the "No" side)
- took 500 seconds; 0 errors

Taking every one of these at the best US price would cost $439,862, and the gaps add up to $1,147.07. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 99.0c | 305,672 | 0.7c / 0.8c | 0.1c | $278.47 | Fed Decision in March: 50+ bps Decrease |
| No | 99.0c | 47,144 | 0.2c / 0.4c | 0.5c | $231.52 | 2027 Minnesota Senate Democratic Nominee: Doug Chapin |
| No | 94.0c | 33,962 | 4.0c / 5.0c | 0.4c | $128.92 | Fed Decision in June: 25 bps Decrease |
| No | 98.0c | 4,225 | 0.3c / 0.4c | 1.4c | $58.50 | 2027 Wisconsin Supreme Court Election Winner: Lyndsey Brunette |
| No | 99.0c | 17,284 | 0.1c / 0.6c | 0.3c | $50.31 | 2027 Minnesota Senate Democratic Nominee: Al Franken |
| No | 99.0c | 5,040 | 0.1c / 0.2c | 0.7c | $34.83 | Which Company Has #1 AI Model end of January? (Style Control On): Z.ai |
| No | 99.0c | 5,040 | 0.1c / 0.2c | 0.7c | $34.83 | Which Company Has #1 AI Model end of January? (Style Control On): Alibaba |
| No | 99.0c | 5,040 | 0.1c / 0.2c | 0.7c | $34.83 | Which Company Has #1 AI Model end of January? (Style Control On): Moonshot |
| Yes | 16.0c | 800 | 21.0c / 23.0c | 3.5c | $28.17 | 2028 Nevada Senate Republican Primary Winner: Adam Laxalt |
| Yes | 18.0c | 800 | 22.0c / 23.0c | 2.4c | $19.01 | 2028 Arizona Senate Republican Primary Winner: Abe Hamadeh |
| No | 86.0c | 883 | 8.0c / 10.8c | 1.9c | $16.57 | Argentina Presidential Election Winner: Sergio Massa |
| No | 5.4c | 1,463 | 92.9c / 93.0c | 1.0c | $15.19 | 2028 Presidential Election: Vermont Winner: Democratic Party |
| Yes | 21.0c | 915 | 24.0c / 27.0c | 1.2c | $10.75 | Will CoreWeave (CRWV) beat Q4 2026 quarterly earnings?: GAAP EPS Above -$0.61 |
| No | 8.3c | 371 | 87.0c / 88.0c | 2.9c | $10.61 | 2028 Presidential Election: New Jersey Winner: Democratic Party |
| Yes | 34.0c | 416 | 39.0c / 40.0c | 2.5c | $10.54 | 2027 Mississippi Governor Election Winner: Democratic Party |
| No | 24.0c | 1,060 | 72.0c / 73.0c | 1.0c | $10.53 | 2028 Presidential Election: Alaska Winner: Republican Party |
| No | 99.0c | 1,541 | 0.2c / 0.3c | 0.6c | $9.11 | Bank of England Decision in February?: 50+ bps Increase |
| Yes | 92.1c | 4,498 | 93.1c / 93.2c | 0.2c | $8.98 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| Yes | 30.7c | 1,249 | 33.7c / 33.8c | 0.7c | $8.24 | 2028 Presidential Election: Georgia Winner: Republican Party |
| Yes | 24.6c | 341 | 29.0c / 30.0c | 2.4c | $8.05 | 2028 Presidential Election: Michigan Winner: Republican Party |
| No | 99.0c | 1,350 | 0.2c / 0.3c | 0.6c | $7.98 | Bank of Mexico Decision in March?: 50+ bps Increase |
| No | 99.0c | 1,325 | 0.1c / 0.3c | 0.6c | $7.83 | Bank of England Decision in February?: 25 bps Decrease |
| Yes | 11.0c | 400 | 14.0c / 17.0c | 1.9c | $7.69 | 2028 Utah Senate Democratic Primary Winner: Erin Mendenhall |
| Yes | 18.6c | 423 | 22.0c / 23.0c | 1.7c | $7.33 | 2028 Presidential Election: Mississippi Winner: Democratic Party |
| Yes | 6.4c | 699 | 8.0c / 8.4c | 0.9c | $6.58 | 2028 Presidential Election: Maryland Winner: Republican Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| politics_1000_20270101 (daily_event) | $1,000 | 15,000 | none | 66 | 50 | 66 | 0 of 5 |
| finance_600_20270101 (daily_event) | $600 | 5,000 | none | 2 | 2 | 2 | 0 of 1 |
| politics_600_20270101 (daily_event) | $600 | 10,000 | none | 12 | 8 | 12 | 0 of 2 |
| politics_400_20270101 (daily_event) | $400 | 10,000 | none | 31 | 31 | 31 | 0 of 1 |
| culture_400_20270101 (daily_event) | $400 | 10,000 | none | 90 | 51 | 89 | 0 of 2 |
| tech_200_20270101 (daily_event) | $200 | 5,000 | none | 4 | 4 | 4 | 0 of 1 |
| finance_200_20270101 (daily_event) | $200 | 5,000 | none | 19 | 4 | 4 | 0 of 4 |
| politics_200_20270101 (daily_event) | $200 | 10,000 | none | 43 | 43 | 43 | 0 of 2 |
| macro_series_fomc_20270101 (daily_event) | $200 | 5,000 | none | 20 | 18 | 20 | 0 of 4 |
| culture_200_20270101 (daily_event) | $200 | 10,000 | none | 23 | 8 | 23 | 0 of 2 |
| weather_daily_rain_20261222 (day_of) | $200 | 7,500 | none | 16 | 2 | 3 | 0 of 2 |
| weather_daily_snow_20261222 (day_of) | $200 | 7,500 | none | 16 | 1 | 0 | 1 of 2 |
| usgas_daily_ladder_20261110 (daily_event) | $200 | 800 | none | 17 | 17 | 17 | 0 of 1 |
| tech_series_ai_rankings_100_20270101 (daily_event) | $100 | 2,500 | none | 60 | 19 | 19 | 4 of 6 |
| politics_100_20270101 (daily_event) | $100 | 5,000 | none | 53 | 53 | 53 | 0 of 5 |
| finance_100_20270101 (daily_event) | $100 | 2,500 | none | 4 | 4 | 4 | 0 of 2 |
| kpic_20270101 (daily_event) | $100 | 500 | none | 158 | 150 | 158 | 0 of 30 |
| culture_100_20270101 (daily_event) | $100 | 5,000 | none | 71 | 43 | 71 | 0 of 4 |
| weather_daily_high_temperature_20261222 (day_of) | $75 | 7,500 | none | 180 | 0 | 1 | 29 of 30 |
| politics_60_20270101 (daily_event) | $60 | 2,000 | none | 181 | 180 | 180 | 1 of 23 |
| macro_series_cpi_headline_20270101 (daily_event) | $60 | 1,000 | none | 20 | 19 | 20 | 0 of 2 |
| macro_series_us_gdp_20270101 (daily_event) | $60 | 1,000 | none | 15 | 14 | 13 | 0 of 2 |
| culture_60_20270101 (daily_event) | $60 | 2,000 | none | 107 | 96 | 107 | 0 of 6 |
| macro_60_20270101 (daily_event) | $60 | 1,000 | none | 20 | 20 | 20 | 0 of 2 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 16 | 12 | 15 | 0 of 4 |
| ski_resort_snowfall_20261222 (daily_event) | $50 | 7,500 | none | 495 | 145 | 164 | 1 of 51 |
| finance_40_20270101 (daily_event) | $40 | 1,000 | none | 4 | 4 | 4 | 0 of 1 |
| politics_40_20270101 (daily_event) | $40 | 2,000 | none | 25 | 18 | 24 | 0 of 6 |
| macro_series_jobs_report_20270101 (daily_event) | $40 | 1,000 | none | 11 | 11 | 11 | 0 of 2 |
| culture_40_20270101 (daily_event) | $40 | 1,000 | none | 105 | 76 | 105 | 0 of 8 |
| weather_daily_low_temperature_20261222 (day_of) | $40 | 7,500 | none | 54 | 0 | 0 | 9 of 9 |
| weather_daily_peak_wind_20261222 (day_of) | $40 | 7,500 | none | 36 | 0 | 0 | 6 of 6 |
| usgas_week_month_20270101 (daily_event) | $30 | 500 | none | 69 | 42 | 57 | 0 of 6 |
| macro_series_cpi_core_20270101 (daily_event) | $30 | 500 | none | 20 | 17 | 19 | 0 of 2 |
| macro_series_eggs_20270101 (daily_event) | $25 | 500 | none | 4 | 4 | 4 | 0 of 1 |
| tech_20_20270101 (daily_event) | $20 | 500 | none | 5 | 5 | 5 | 0 of 2 |
| tech_series_ai_rankings_20_20270101 (daily_event) | $20 | 500 | none | 298 | 138 | 140 | 16 of 30 |
| finance_20_20270101 (daily_event) | $20 | 500 | none | 2 | 2 | 2 | 0 of 1 |
| culture_series_billboard_20270101 (daily_event) | $20 | 1,000 | none | 28 | 12 | 26 | 0 of 3 |
| culture_series_netflix_weekly_20270101 (daily_event) | $20 | 1,000 | none | 44 | 4 | 38 | 0 of 4 |
| culture_series_spotify_20270101 (daily_event) | $20 | 1,000 | none | 14 | 14 | 14 | 0 of 1 |
| politics_20_20270101 (daily_event) | $20 | 1,000 | none | 12 | 12 | 12 | 0 of 6 |
| macro_series_treasury_yields_20270101 (daily_event) | $20 | 500 | none | 128 | 125 | 124 | 0 of 18 |
| culture_series_rotten_tomatoes_20270101 (daily_event) | $20 | 1,000 | none | 120 | 107 | 116 | 0 of 12 |
| culture_20_20270101 (daily_event) | $20 | 1,000 | none | 112 | 102 | 112 | 0 of 10 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 10 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 11 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 12 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 7 | 12 | 0 of 2 |
| diesel_day_week_month_20270101 (daily_event) | $15 | 500 | none | 84 | 51 | 58 | 1 of 4 |
| gas_state_20270101 (daily_event) | $15 | 500 | none | 32 | 20 | 22 | 0 of 2 |
| tech_10_20270101 (daily_event) | $10 | 250 | none | 1 | 1 | 1 | 0 of 1 |
| politics_10_20270101 (daily_event) | $10 | 500 | none | 75 | 61 | 75 | 0 of 19 |
| macro_10_20270101 (daily_event) | $10 | 250 | none | 31 | 20 | 29 | 0 of 10 |
| macro_series_international_20270101 (daily_event) | $10 | 250 | none | 132 | 124 | 131 | 0 of 27 |
| culture_10_20270101 (daily_event) | $10 | 500 | none | 77 | 52 | 77 | 0 of 9 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 7 | 5 | 1 | 0 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 15 | 15 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 16 | 11 | 16 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 17 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 9 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 8 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 10 | 0 of 2 |
| tech_5_20270101 (daily_event) | $5 | 100 | none | 173 | 173 | 144 | 0 of 25 |
| culture_5_other_20270101 (daily_event) | $5 | 200 | none | 951 | 815 | 890 | 1 of 130 |
| finance_5_20270101 (daily_event) | $5 | 100 | none | 8 | 8 | 8 | 0 of 3 |
| politics_5_20270101 (daily_event) | $5 | 200 | none | 141 | 112 | 137 | 0 of 49 |
| macro_5_20270101 (daily_event) | $5 | 100 | none | 2 | 2 | 2 | 0 of 2 |
| culture_5_oscars_20270101 (daily_event) | $5 | 200 | none | 156 | 141 | 156 | 0 of 22 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 2 | 1 | 2 | 0 of 2 |
| hormuz_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 18 | 13 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 16 | 15 | 0 of 3 |
