# Polymarket US recorder: 2027-01-01 09:30 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,521; showing any quote: 5,480
- order books recorded: 5,480, of which 4,319 have orders on both sides
- recorded markets with a twin on polymarket.com: 800; with a two-sided book there too: 762
- twins where the US price is the cheaper one by more than the US fee: 100 (43 on the "Yes" side, 57 on the "No" side)
- took 500 seconds; 0 errors

Taking every one of these at the best US price would cost $372,244, and the gaps add up to $991.69. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 99.0c | 307,651 | 0.6c / 0.7c | 0.2c | $587.92 | Fed Decision in March: 50+ bps Decrease |
| No | 99.0c | 36,379 | 0.1c / 0.2c | 0.7c | $251.42 | 2027 Minnesota Senate Democratic Nominee: Dean Phillips |
| No | 5.4c | 1,106 | 92.9c / 93.0c | 1.0c | $11.48 | 2028 Presidential Election: Vermont Winner: Democratic Party |
| No | 12.8c | 274 | 63.0c / 82.0c | 4.0c | $10.88 | 2028 Presidential Election: Virginia Winner: Democratic Party |
| Yes | 34.0c | 538 | 38.0c / 39.0c | 1.5c | $8.25 | 2027 Mississippi Governor Election Winner: Democratic Party |
| Yes | 24.6c | 333 | 29.0c / 30.0c | 2.4c | $7.85 | 2028 Presidential Election: Michigan Winner: Republican Party |
| Yes | 92.1c | 3,299 | 93.1c / 93.2c | 0.2c | $6.59 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| No | 24.0c | 608 | 72.0c / 73.0c | 1.0c | $6.04 | 2028 Presidential Election: Alaska Winner: Republican Party |
| No | 8.3c | 199 | 86.0c / 88.0c | 2.9c | $5.70 | 2028 Presidential Election: New Jersey Winner: Democratic Party |
| No | 99.0c | 890 | 0.2c / 0.3c | 0.6c | $5.26 | Bank of Mexico Decision in March?: 50+ bps Increase |
| Yes | 30.7c | 797 | 33.7c / 33.8c | 0.7c | $5.26 | 2028 Presidential Election: Georgia Winner: Republican Party |
| No | 99.0c | 796 | 0.2c / 0.3c | 0.6c | $4.70 | Bank of Brazil Decision in January?: 50+ bps Decrease |
| No | 30.0c | 247 | 64.0c / 66.0c | 1.7c | $4.18 | 2028 Presidential Election: Pennsylvania Winner: Democratic Party |
| Yes | 16.0c | 796 | 18.0c / 19.0c | 0.5c | $4.15 | 2028 Nevada Senate Republican Primary Winner: Adam Laxalt |
| No | 99.0c | 699 | 0.2c / 0.3c | 0.6c | $4.13 | Bank of England Decision in February?: 50+ bps Decrease |
| No | 99.0c | 688 | 0.2c / 0.3c | 0.6c | $4.07 | Bank of England Decision in February?: 50+ bps Increase |
| No | 7.5c | 533 | 90.0c / 91.0c | 0.7c | $3.93 | 2028 Presidential Election: Maryland Winner: Democratic Party |
| No | 36.0c | 258 | 59.0c / 60.0c | 1.5c | $3.78 | 2027 Mississippi Governor Election Winner: Republican Party |
| No | 99.0c | 514 | 0.1c / 0.2c | 0.7c | $3.55 | Which Company Has #1 AI Model end of January? (Style Control On): Moonshot |
| No | 99.0c | 573 | 0.2c / 0.3c | 0.6c | $3.39 | Bank of England Decision in February?: 25 bps Decrease |
| No | 99.0c | 479 | 0.1c / 0.2c | 0.7c | $3.31 | Best Chinese AI Company end of January?: Meituan |
| No | 99.0c | 468 | 0.1c / 0.2c | 0.7c | $3.23 | Which Company Has #1 AI Model end of January? (Style Control On): Z.ai |
| No | 99.0c | 467 | 0.1c / 0.2c | 0.7c | $3.23 | Which Company Has #1 AI Model end of January? (Style Control On): Alibaba |
| Yes | 92.0c | 1,440 | 93.0c / 94.0c | 0.2c | $2.74 | Bank of Canada Decision in January?: No Change |
| Yes | 7.3c | 560 | 8.5c / 9.5c | 0.5c | $2.55 | 2028 Presidential Election: Alabama Winner: Democratic Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| politics_1000_20270101 (daily_event) | $1,000 | 15,000 | none | 66 | 49 | 66 | 0 of 5 |
| finance_600_20270101 (daily_event) | $600 | 5,000 | none | 2 | 2 | 2 | 0 of 1 |
| politics_600_20270101 (daily_event) | $600 | 10,000 | none | 12 | 8 | 12 | 0 of 2 |
| politics_400_20270101 (daily_event) | $400 | 10,000 | none | 31 | 31 | 31 | 0 of 1 |
| culture_400_20270101 (daily_event) | $400 | 10,000 | none | 90 | 46 | 87 | 0 of 2 |
| tech_200_20270101 (daily_event) | $200 | 5,000 | none | 4 | 4 | 4 | 0 of 1 |
| finance_200_20270101 (daily_event) | $200 | 5,000 | none | 2 | 2 | 2 | 0 of 1 |
| politics_200_20270101 (daily_event) | $200 | 10,000 | none | 43 | 43 | 43 | 0 of 2 |
| macro_series_fomc_20270101 (daily_event) | $200 | 5,000 | none | 20 | 18 | 20 | 0 of 4 |
| culture_200_20270101 (daily_event) | $200 | 10,000 | none | 23 | 7 | 23 | 0 of 2 |
| weather_daily_rain_20261222 (day_of) | $200 | 7,500 | none | 16 | 2 | 2 | 1 of 2 |
| weather_daily_snow_20261222 (day_of) | $200 | 7,500 | none | 21 | 1 | 0 | 2 of 3 |
| tech_series_ai_rankings_100_20270101 (daily_event) | $100 | 2,500 | none | 60 | 12 | 17 | 4 of 6 |
| politics_100_20270101 (daily_event) | $100 | 5,000 | none | 53 | 53 | 52 | 0 of 5 |
| finance_100_20270101 (daily_event) | $100 | 2,500 | none | 4 | 4 | 4 | 0 of 2 |
| kpic_20270101 (daily_event) | $100 | 500 | none | 158 | 152 | 157 | 0 of 30 |
| culture_100_20270101 (daily_event) | $100 | 5,000 | none | 71 | 43 | 71 | 0 of 4 |
| weather_daily_high_temperature_20261222 (day_of) | $75 | 7,500 | none | 120 | 4 | 8 | 13 of 20 |
| politics_60_20270101 (daily_event) | $60 | 2,000 | none | 187 | 186 | 180 | 1 of 24 |
| macro_series_cpi_headline_20270101 (daily_event) | $60 | 1,000 | none | 20 | 19 | 20 | 0 of 2 |
| macro_series_us_gdp_20270101 (daily_event) | $60 | 1,000 | none | 15 | 15 | 14 | 0 of 2 |
| culture_60_20270101 (daily_event) | $60 | 2,000 | none | 107 | 96 | 107 | 0 of 6 |
| macro_60_20270101 (daily_event) | $60 | 1,000 | none | 20 | 20 | 20 | 0 of 2 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 16 | 12 | 15 | 0 of 4 |
| ski_resort_snowfall_20261222 (daily_event) | $50 | 7,500 | none | 496 | 108 | 113 | 1 of 51 |
| finance_40_20270101 (daily_event) | $40 | 1,000 | none | 4 | 4 | 4 | 0 of 1 |
| politics_40_20270101 (daily_event) | $40 | 2,000 | none | 24 | 17 | 23 | 0 of 6 |
| macro_series_jobs_report_20270101 (daily_event) | $40 | 1,000 | none | 11 | 10 | 11 | 0 of 2 |
| culture_40_20270101 (daily_event) | $40 | 1,000 | none | 105 | 71 | 105 | 0 of 8 |
| weather_daily_low_temperature_20261222 (day_of) | $40 | 7,500 | none | 36 | 0 | 3 | 4 of 6 |
| weather_daily_peak_wind_20261222 (day_of) | $40 | 7,500 | none | 36 | 0 | 0 | 6 of 6 |
| usgas_week_month_20270101 (daily_event) | $30 | 500 | none | 41 | 15 | 31 | 0 of 3 |
| macro_series_cpi_core_20270101 (daily_event) | $30 | 500 | none | 20 | 18 | 19 | 0 of 2 |
| macro_series_eggs_20270101 (daily_event) | $25 | 500 | none | 4 | 4 | 4 | 0 of 1 |
| tech_20_20270101 (daily_event) | $20 | 500 | none | 5 | 5 | 5 | 0 of 2 |
| tech_series_ai_rankings_20_20270101 (daily_event) | $20 | 500 | none | 298 | 119 | 140 | 16 of 30 |
| finance_20_20270101 (daily_event) | $20 | 500 | none | 2 | 2 | 2 | 0 of 1 |
| culture_series_billboard_20270101 (daily_event) | $20 | 1,000 | none | 28 | 12 | 26 | 0 of 3 |
| culture_series_netflix_weekly_20270101 (daily_event) | $20 | 1,000 | none | 44 | 8 | 30 | 0 of 4 |
| politics_20_20270101 (daily_event) | $20 | 1,000 | none | 12 | 12 | 12 | 0 of 6 |
| macro_series_treasury_yields_20270101 (daily_event) | $20 | 500 | none | 128 | 127 | 128 | 0 of 18 |
| culture_series_rotten_tomatoes_20270101 (daily_event) | $20 | 1,000 | none | 89 | 75 | 86 | 0 of 9 |
| culture_series_spotify_20270101 (daily_event) | $20 | 1,000 | none | 12 | 1 | 2 | 1 of 2 |
| culture_20_20270101 (daily_event) | $20 | 1,000 | none | 112 | 102 | 112 | 0 of 10 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 10 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 11 | 12 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 12 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 6 | 12 | 0 of 2 |
| gas_state_20270101 (daily_event) | $15 | 500 | none | 21 | 9 | 13 | 0 of 1 |
| diesel_day_week_month_20270101 (daily_event) | $15 | 500 | none | 21 | 8 | 16 | 0 of 1 |
| tech_10_20270101 (daily_event) | $10 | 250 | none | 3 | 3 | 1 | 0 of 2 |
| politics_10_20270101 (daily_event) | $10 | 500 | none | 75 | 58 | 75 | 0 of 19 |
| macro_10_20270101 (daily_event) | $10 | 250 | none | 31 | 19 | 27 | 0 of 10 |
| macro_series_international_20270101 (daily_event) | $10 | 250 | none | 132 | 123 | 131 | 0 of 27 |
| culture_10_20270101 (daily_event) | $10 | 500 | none | 77 | 48 | 77 | 0 of 9 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 7 | 5 | 1 | 0 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 16 | 15 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 16 | 11 | 16 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 17 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 18 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 9 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 9 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 11 | 0 of 2 |
| tech_5_20270101 (daily_event) | $5 | 100 | none | 173 | 172 | 137 | 0 of 25 |
| culture_5_other_20270101 (daily_event) | $5 | 200 | none | 951 | 676 | 915 | 0 of 130 |
| finance_5_20270101 (daily_event) | $5 | 100 | none | 8 | 8 | 8 | 0 of 3 |
| politics_5_20270101 (daily_event) | $5 | 200 | none | 141 | 110 | 135 | 0 of 49 |
| macro_5_20270101 (daily_event) | $5 | 100 | none | 2 | 2 | 2 | 0 of 2 |
| culture_5_oscars_20270101 (daily_event) | $5 | 200 | none | 156 | 138 | 155 | 0 of 22 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 2 | 1 | 1 | 1 of 2 |
| hormuz_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 18 | 12 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 15 | 0 of 3 |
