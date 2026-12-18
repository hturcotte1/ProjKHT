# Polymarket US recorder: 2026-12-18 15:45 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,510; showing any quote: 4,833
- order books recorded: 4,833, of which 3,982 have orders on both sides
- recorded markets with a twin on polymarket.com: 508; with a two-sided book there too: 488
- twins where the US price is the cheaper one by more than the US fee: 103 (43 on the "Yes" side, 60 on the "No" side)
- took 487 seconds; 0 errors

Taking every one of these at the best US price would cost $226,474, and the gaps add up to $1,209.55. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 98.0c | 127,680 | 1.1c / 1.2c | 0.6c | $746.16 | Fed Decision in January: 50+ bps Increase |
| No | 99.0c | 68,201 | 0.4c / 0.5c | 0.4c | $266.73 | Fed Decision in January: 25 bps Decrease |
| No | 99.0c | 5,689 | 0.1c / 0.2c | 0.7c | $39.32 | Bank of Brazil Decision in January?: 50+ bps Decrease |
| No | 99.0c | 5,675 | 0.1c / 0.3c | 0.6c | $33.55 | Argentina Presidential Election Winner: Mauricio Macri |
| No | 98.0c | 1,444 | 0.3c / 0.4c | 1.4c | $19.99 | 2027 Wisconsin Supreme Court Election Winner: Lyndsey Brunette |
| No | 27.7c | 1,400 | 68.0c / 69.0c | 1.1c | $15.36 | 2028 Presidential Election: Michigan Winner: Democratic Party |
| No | 9.6c | 438 | 86.0c / 87.0c | 2.4c | $10.71 | 2028 Presidential Election: New Jersey Winner: Democratic Party |
| No | 99.0c | 5,342 | 0.5c / 0.7c | 0.2c | $10.21 | Bank of England Decision in February?: 50+ bps Decrease |
| No | 24.6c | 570 | 71.0c / 72.0c | 1.4c | $7.75 | 2028 Presidential Election: Alaska Winner: Republican Party |
| No | 99.0c | 2,448 | 0.2c / 0.6c | 0.3c | $7.13 | Bank of Canada Decision in March?: 50+ bps Decrease |
| No | 89.6c | 1,213 | 8.0c / 9.0c | 0.4c | $4.55 | 2028 Presidential Election: Colorado Winner: Republican Party |
| No | 99.0c | 4,590 | 0.4c / 0.8c | 0.1c | $4.18 | Best Chinese AI Company end of December?: Moonshot |
| No | 5.3c | 348 | 90.0c / 93.0c | 1.1c | $3.99 | 2028 Presidential Election: Hawaii Winner: Democratic Party |
| No | 10.1c | 379 | 87.0c / 88.0c | 0.9c | $3.42 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 99.0c | 500 | 0.1c / 0.3c | 0.6c | $2.96 | Second-Best Chinese AI Company end of December?: Meituan |
| No | 12.4c | 205 | 82.0c / 85.0c | 1.4c | $2.88 | 2028 Presidential Election: Maine Winner: Democratic Party |
| No | 99.0c | 2,318 | 0.7c / 0.8c | 0.1c | $2.11 | Fed Decision in March: 50+ bps Increase |
| No | 5.3c | 133 | 92.0c / 93.0c | 1.1c | $1.53 | 2028 Presidential Election: California Winner: Democratic Party |
| No | 96.0c | 1,926 | 0.8c / 3.5c | 0.1c | $1.49 | Bank of Japan Decision in March?: 50+ bps Increase |
| No | 34.7c | 82 | 60.0c / 61.0c | 1.8c | $1.48 | 2028 Presidential Election: Ohio Winner: Republican Party |
| No | 99.0c | 200 | 0.1c / 0.2c | 0.7c | $1.38 | World Happiness Report 2027: 2nd place: Israel |
| No | 99.0c | 200 | 0.1c / 0.2c | 0.7c | $1.38 | World Happiness Report 2027: 2nd place: Netherlands |
| Yes | 9.1c | 137 | 11.0c / 12.0c | 1.0c | $1.36 | 2028 Presidential Election: New Mexico Winner: Republican Party |
| Yes | 8.3c | 136 | 10.0c / 11.0c | 0.9c | $1.18 | 2028 Presidential Election: Kentucky Winner: Democratic Party |
| No | 9.8c | 516 | 88.0c / 89.0c | 0.2c | $1.18 | 2028 Presidential Election: Colorado Winner: Democratic Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| politics_1000_20261207 (daily_event) | $1,000 | 15,000 | 4.5c | 81 | 43 | 43 | 1 of 6 |
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| finance_600_20261215 (daily_event) | $600 | 5,000 | 4.5c | 3 | 2 | 2 | 0 of 1 |
| politics_600_20261207 (daily_event) | $600 | 10,000 | 4.5c | 13 | 8 | 8 | 0 of 2 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| tech_400_20261215 (daily_event) | $400 | 5,000 | 4.5c | 12 | 0 | 0 | 1 of 1 |
| culture_400_20261215 (daily_event) | $400 | 10,000 | 4.5c | 126 | 34 | 34 | 1 of 4 |
| politics_400_20261207 (daily_event) | $400 | 10,000 | 4.5c | 30 | 13 | 13 | 0 of 1 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| tech_200_20261215 (daily_event) | $200 | 5,000 | 4.5c | 5 | 1 | 1 | 0 of 1 |
| finance_200_20261215 (daily_event) | $200 | 5,000 | 4.5c | 4 | 1 | 1 | 1 of 2 |
| macro_series_fomc_20261215 (daily_event) | $200 | 5,000 | 4.5c | 15 | 2 | 2 | 2 of 3 |
| culture_200_20261209 (daily_event) | $200 | 10,000 | 4.5c | 33 | 12 | 12 | 1 of 3 |
| politics_200_20261207 (daily_event) | $200 | 10,000 | 4.5c | 105 | 2 | 2 | 3 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 0 | 5 | 11 of 15 |
| tech_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 14 | 3 | 3 | 1 of 2 |
| tech_series_ai_rankings_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 50 | 0 | 0 | 5 of 5 |
| finance_100_20261215 (daily_event) | $100 | 2,500 | 4.5c | 6 | 1 | 1 | 1 of 2 |
| kpic_20261215 (daily_event) | $100 | 500 | 6c | 147 | 95 | 95 | 1 of 28 |
| culture_100_20261215 (daily_event) | $100 | 5,000 | 4.5c | 72 | 32 | 32 | 1 of 4 |
| politics_100_20261207 (daily_event) | $100 | 5,000 | 4.5c | 53 | 13 | 13 | 1 of 5 |
| tech_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 12 | 1 | 1 | 0 of 1 |
| macro_series_cpi_headline_20261215 (daily_event) | $60 | 1,000 | 4.5c | 20 | 15 | 15 | 0 of 2 |
| macro_series_us_gdp_20261215 (daily_event) | $60 | 1,000 | 4.5c | 15 | 0 | 0 | 2 of 2 |
| finance_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 11 | 5 | 5 | 0 of 1 |
| culture_60_20261215 (daily_event) | $60 | 2,000 | 4.5c | 112 | 53 | 53 | 0 of 6 |
| macro_60_20261215 (daily_event) | $60 | 1,000 | 4.5c | 20 | 0 | 0 | 2 of 2 |
| politics_60_20261207 (daily_event) | $60 | 2,000 | 4.5c | 213 | 22 | 22 | 26 of 33 |
| metals_gold_updown_1h_20261110 (daily_event) | $60 | 3,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 14 | 19 | 0 of 5 |
| usgas_annual_high_low_20261110 (daily_event) | $50 | 1,000 | 6c | 8 | 0 | 0 | 2 of 2 |
| tech_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 3 | 1 | 1 | 0 of 1 |
| finance_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 18 | 4 | 4 | 1 of 3 |
| culture_40_20261215 (daily_event) | $40 | 1,000 | 4.5c | 132 | 46 | 46 | 3 of 9 |
| macro_series_jobs_report_20261215 (daily_event) | $40 | 1,000 | 4.5c | 11 | 1 | 1 | 1 of 2 |
| politics_40_20261207 (daily_event) | $40 | 2,000 | 4.5c | 38 | 7 | 7 | 5 of 8 |
| metals_silver_updown_1h_20261110 (daily_event) | $40 | 2,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| macro_series_cpi_core_20261215 (daily_event) | $30 | 500 | 4.5c | 20 | 10 | 10 | 0 of 2 |
| usgas_week_month_20261110 (daily_event) | $30 | 500 | 6c | 66 | 9 | 9 | 3 of 6 |
| macro_series_eggs_20261215 (daily_event) | $25 | 500 | 4.5c | 4 | 0 | 0 | 1 of 1 |
| tech_20_20261215 (daily_event) | $20 | 500 | 4.5c | 8 | 2 | 2 | 1 of 2 |
| tech_series_ai_rankings_20_20261215 (daily_event) | $20 | 500 | 4.5c | 298 | 40 | 40 | 20 of 30 |
| finance_20_20261215 (daily_event) | $20 | 500 | 4.5c | 3 | 1 | 1 | 0 of 1 |
| macro_series_treasury_yields_20261215 (daily_event) | $20 | 500 | 4.5c | 53 | 0 | 0 | 10 of 10 |
| culture_series_spotify_20261209 (daily_event) | $20 | 1,000 | 4.5c | 28 | 0 | 0 | 4 of 4 |
| culture_20_20261215 (daily_event) | $20 | 1,000 | 4.5c | 155 | 25 | 25 | 4 of 10 |
| culture_series_billboard_20261209 (daily_event) | $20 | 1,000 | 4.5c | 52 | 5 | 5 | 4 of 5 |
| culture_series_netflix_weekly_20261209 (daily_event) | $20 | 1,000 | 4.5c | 28 | 0 | 0 | 4 of 4 |
| culture_series_rotten_tomatoes_20261209 (daily_event) | $20 | 1,000 | 4.5c | 81 | 6 | 6 | 7 of 10 |
| politics_20_20261207 (daily_event) | $20 | 1,000 | 4.5c | 27 | 9 | 9 | 4 of 10 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 9 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 12 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 9 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 12 | 9 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 104 | 16 | 16 | 3 of 6 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 8 | 8 | 6 of 11 |
| tech_10_20261215 (daily_event) | $10 | 250 | 5.5c | 5 | 0 | 0 | 2 of 2 |
| culture_10_20261215 (daily_event) | $10 | 500 | 5.5c | 158 | 73 | 73 | 2 of 12 |
| macro_10_20261215 (daily_event) | $10 | 250 | 5.5c | 43 | 17 | 17 | 3 of 12 |
| macro_series_international_20261215 (daily_event) | $10 | 250 | 5.5c | 91 | 28 | 28 | 5 of 19 |
| finance_10_20261215 (daily_event) | $10 | 250 | 5.5c | 22 | 0 | 0 | 1 of 1 |
| politics_10_20261208-1 (daily_event) | $10 | 500 | 5.5c | 87 | 32 | 32 | 10 of 26 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 14 | 4 | 5 | 0 of 3 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 10 | 10 | 10 | 0 of 2 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 12 | 12 | 0 of 2 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 11 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 11 | 9 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 12 | 0 of 2 |
| tech_5_20261215 (daily_event) | $5 | 100 | 5.5c | 182 | 1 | 1 | 29 of 30 |
| culture_5_other_20261215 (daily_event) | $5 | 200 | 5.5c | 1,649 | 62 | 62 | 99 of 130 |
| finance_5_20261215 (daily_event) | $5 | 100 | 5.5c | 12 | 0 | 0 | 4 of 4 |
| macro_5_20261215 (daily_event) | $5 | 100 | 5.5c | 18 | 2 | 2 | 4 of 6 |
| culture_5_oscars_20261209 (daily_event) | $5 | 200 | 5.5c | 245 | 58 | 58 | 8 of 22 |
| politics_5_20261208 (daily_event) | $5 | 200 | 5.5c | 141 | 87 | 87 | 3 of 52 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 12 | 12 | 0 of 2 |
