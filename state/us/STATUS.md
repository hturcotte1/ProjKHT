# Polymarket US recorder: 2026-11-30 01:30 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 8,596; showing any quote: 3,887
- order books recorded: 3,887, of which 2,757 have orders on both sides
- recorded markets with a twin on polymarket.com: 385; with a two-sided book there too: 354
- twins where the US price is the cheaper one by more than the US fee: 54 (34 on the "Yes" side, 20 on the "No" side)
- took 425 seconds; 0 errors

Taking every one of these at the best US price would cost $347,543, and the gaps add up to $2,567.39. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 97.0c | 170,997 | 1.7c / 1.8c | 0.9c | $1,504.60 | Fed Decision in December: 50+ bps Increase |
| No | 99.0c | 34,640 | 0.1c / 0.2c | 0.7c | $239.40 | Argentina Presidential Election Winner: Facundo Manes |
| No | 99.0c | 28,982 | 0.1c / 0.2c | 0.7c | $200.30 | Argentina Presidential Election Winner: Juan Grabois |
| No | 99.0c | 29,263 | 0.2c / 0.3c | 0.6c | $172.97 | Argentina Presidential Election Winner: Victoria Villarruel |
| No | 99.0c | 25,775 | 0.1c / 0.4c | 0.5c | $126.58 | Argentina Presidential Election Winner: Esteban Bullrich |
| No | 99.0c | 28,642 | 0.4c / 0.6c | 0.3c | $83.38 | Prime Minister of Israel After the Next Election: Avigdor Lieberman |
| No | 99.0c | 26,411 | 0.4c / 0.7c | 0.2c | $50.47 | Argentina Presidential Election Winner: Dante Gebel |
| No | 10.8c | 2,481 | 83.0c / 87.0c | 1.1c | $28.29 | 2028 Presidential Election: Utah Winner: Republican Party |
| Yes | 82.9c | 3,799 | 85.0c / 86.0c | 0.5c | $20.54 | 2028 Presidential Election: Minnesota Winner: Democratic Party |
| Yes | 8.8c | 424 | 14.0c / 15.0c | 4.3c | $18.29 | 2028 Presidential Election: Utah Winner: Democratic Party |
| Yes | 3.0c | 887 | 5.0c / 7.0c | 1.7c | $14.90 | 2028 Presidential Election: Rhode Island Winner: Republican Party |
| Yes | 9.1c | 7,288 | 10.2c / 10.7c | 0.2c | $13.85 | 2028 Presidential Election: Maryland Winner: Republican Party |
| Yes | 95.0c | 2,678 | 95.9c / 96.1c | 0.4c | $10.11 | Another Fed Rate Hike in 2026?: Hike |
| Yes | 4.8c | 531 | 7.0c / 8.0c | 1.7c | $9.01 | 2028 Presidential Election: California Winner: Republican Party |
| No | 19.0c | 310 | 74.0c / 77.0c | 2.3c | $7.15 | US Birth Rate in 2026? (Per 1000 Women): 51.5+ |
| Yes | 7.5c | 189 | 12.0c / 13.0c | 3.7c | $7.06 | 2028 Presidential Election: Louisiana Winner: Democratic Party |
| Yes | 1.7c | 120 | 7.0c / 7.1c | 5.1c | $6.13 | 2028 Presidential Election: Delaware Winner: Republican Party |
| Yes | 12.0c | 276 | 14.9c / 16.9c | 1.7c | $4.79 | Argentina Presidential Election Winner: Sergio Massa |
| No | 8.9c | 192 | 87.0c / 88.0c | 2.2c | $4.25 | 2028 Presidential Election: New York Winner: Democratic Party |
| Yes | 6.8c | 116 | 11.0c / 12.0c | 3.5c | $4.06 | 2028 Presidential Election: Oregon Winner: Republican Party |
| Yes | 31.6c | 893 | 34.4c / 34.5c | 0.4c | $3.77 | 2028 Presidential Election: Georgia Winner: Republican Party |
| Yes | 3.0c | 211 | 5.0c / 48.0c | 1.7c | $3.54 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 9.6c | 730 | 88.0c / 89.0c | 0.4c | $3.25 | 2028 Presidential Election: Louisiana Winner: Republican Party |
| Yes | 4.0c | 86 | 8.0c / 89.0c | 3.6c | $3.06 | 2027 Minnesota Senate Republican Nominee: Harry Niska |
| No | 5.7c | 154 | 90.0c / 92.0c | 1.7c | $2.63 | 2028 Presidential Election: South Dakota Winner: Republican Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 186 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 114 | 78 | 78 | 3 of 28 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 37 | 20 | 34 | 0 of 2 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 32 | 24 | 28 | 0 of 6 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 2 | 16 | 10 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 2 | 1 | 2 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 141 | 158 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 33 | 23 | 33 | 0 of 7 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 140 | 76 | 140 | 0 of 10 |
| finance_20261112 (daily_event) | $50 | 500 | none | 51 | 36 | 51 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 17 | 19 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 34 | 38 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 119 | 41 | 75 | 4 of 14 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 1,027 | 490 | 490 | 29 of 82 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 0 | 0 | 1 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 93 | 93 | 1 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 190 | 150 | 184 | 1 of 39 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 5 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 5 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 7 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 4 | 8 | 0 of 2 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 127 | 36 | 36 | 4 of 7 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 32 | 32 | 5 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 104 | 39 | 81 | 0 of 11 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 10 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 2 | 1 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 10 | 0 of 2 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 7 | 10 | 0 of 2 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 7 | 9 | 0 of 2 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 6 | 10 | 0 of 2 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 6 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 5 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 4 | 8 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| hormuz_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 8 | 8 | 0 of 2 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 6 | 6 | 1 of 2 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 9 | 9 | 0 of 2 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 2,200 | 0 | 0 | 279 of 279 |
