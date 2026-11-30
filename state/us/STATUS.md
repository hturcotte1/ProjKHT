# Polymarket US recorder: 2026-11-30 10:35 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 8,439; showing any quote: 3,726
- order books recorded: 3,726, of which 2,711 have orders on both sides
- recorded markets with a twin on polymarket.com: 375; with a two-sided book there too: 343
- twins where the US price is the cheaper one by more than the US fee: 58 (33 on the "Yes" side, 25 on the "No" side)
- took 339 seconds; 0 errors

Taking every one of these at the best US price would cost $348,573, and the gaps add up to $2,653.84. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 97.0c | 171,303 | 1.7c / 1.8c | 0.9c | $1,507.29 | Fed Decision in December: 50+ bps Increase |
| No | 99.0c | 34,652 | 0.1c / 0.2c | 0.7c | $239.48 | Argentina Presidential Election Winner: Facundo Manes |
| No | 99.0c | 28,994 | 0.1c / 0.2c | 0.7c | $200.38 | Argentina Presidential Election Winner: Juan Grabois |
| No | 99.0c | 29,277 | 0.2c / 0.3c | 0.6c | $173.05 | Argentina Presidential Election Winner: Victoria Villarruel |
| No | 99.0c | 25,787 | 0.1c / 0.4c | 0.5c | $126.64 | Argentina Presidential Election Winner: Esteban Bullrich |
| Yes | 94.0c | 27,768 | 95.0c / 96.0c | 0.4c | $105.41 | Fed Decision in December: 25 bps Increase |
| No | 97.0c | 2,910 | 0.3c / 0.4c | 2.3c | $66.35 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 99.0c | 26,423 | 0.3c / 0.7c | 0.2c | $50.49 | Argentina Presidential Election Winner: Dante Gebel |
| No | 10.8c | 2,742 | 84.0c / 87.0c | 1.1c | $31.27 | 2028 Presidential Election: Utah Winner: Republican Party |
| Yes | 82.9c | 5,347 | 85.0c / 86.0c | 0.5c | $28.91 | 2028 Presidential Election: Minnesota Winner: Democratic Party |
| Yes | 9.1c | 8,289 | 10.2c / 10.7c | 0.2c | $15.76 | 2028 Presidential Election: Maryland Winner: Republican Party |
| Yes | 3.0c | 887 | 5.0c / 7.0c | 1.7c | $14.90 | 2028 Presidential Election: Rhode Island Winner: Republican Party |
| No | 10.0c | 1,823 | 88.5c / 88.6c | 0.4c | $7.48 | Prime Minister of Israel After the Next Election: Gadi Eizenkot |
| Yes | 12.0c | 369 | 15.1c / 16.9c | 1.9c | $7.15 | Argentina Presidential Election Winner: Sergio Massa |
| Yes | 95.0c | 1,027 | 96.2c / 96.3c | 0.7c | $6.96 | Another Fed Rate Hike in 2026?: Hike |
| No | 96.0c | 1,103 | 2.9c / 3.0c | 0.6c | $6.37 | Fed Decision in December: No Change |
| Yes | 8.8c | 128 | 14.0c / 15.0c | 4.3c | $5.51 | 2028 Presidential Election: Utah Winner: Democratic Party |
| No | 83.0c | 1,182 | 13.0c / 15.0c | 0.4c | $5.30 | TIME Person of the Year 2026: Annie Andrews |
| No | 8.9c | 231 | 87.0c / 88.0c | 2.2c | $5.11 | 2028 Presidential Election: New York Winner: Democratic Party |
| Yes | 7.5c | 126 | 12.0c / 13.0c | 3.7c | $4.72 | 2028 Presidential Election: Louisiana Winner: Democratic Party |
| Yes | 3.0c | 249 | 5.0c / 45.0c | 1.7c | $4.18 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| No | 5.7c | 208 | 90.0c / 92.0c | 1.7c | $3.56 | 2028 Presidential Election: South Dakota Winner: Republican Party |
| Yes | 4.0c | 138 | 7.0c / 87.0c | 2.6c | $3.54 | 2027 Minnesota Senate Republican Nominee: Harry Niska |
| Yes | 4.8c | 169 | 7.0c / 8.0c | 1.7c | $2.87 | 2028 Presidential Election: California Winner: Republican Party |
| No | 9.6c | 623 | 88.0c / 89.0c | 0.4c | $2.77 | 2028 Presidential Election: Louisiana Winner: Republican Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 186 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 114 | 79 | 79 | 3 of 28 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 37 | 20 | 35 | 0 of 2 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 32 | 23 | 27 | 0 of 6 |
| climate_20260924 (live) | $185 | 7,500 | none | 60 | 8 | 8 | 4 of 10 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 2 | 1 | 2 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 138 | 160 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 33 | 22 | 33 | 0 of 7 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 140 | 75 | 139 | 0 of 10 |
| finance_20261112 (daily_event) | $50 | 500 | none | 51 | 37 | 51 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 17 | 19 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 34 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 119 | 39 | 76 | 4 of 14 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 1,031 | 469 | 469 | 33 of 82 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 0 | 0 | 1 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 72 | 72 | 8 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 190 | 148 | 183 | 1 of 39 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 7 | 4 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 5 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 9 | 8 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 7 | 9 | 0 of 2 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 66 | 25 | 25 | 4 of 9 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 43 | 9 | 9 | 0 of 3 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 38 | 34 | 36 | 0 of 6 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 10 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 2 | 1 | 0 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 9 | 0 of 2 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 6 | 8 | 0 of 2 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 7 | 0 of 2 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 12 | 6 | 8 | 0 of 2 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 7 | 4 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 10 | 8 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 7 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| hormuz_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 9 | 8 | 0 of 2 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 6 | 6 | 1 of 2 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 12 | 8 | 8 | 0 of 2 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 2,200 | 0 | 0 | 279 of 279 |
