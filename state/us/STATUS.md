# Polymarket US recorder: 2026-12-07 02:53 UTC

Read-only. No orders are placed and no key is used. What this is for: docs/06_polymarket_us.md, section 8.

- open markets outside sports and crypto: 7,474; showing any quote: 4,148
- order books recorded: 4,148, of which 2,787 have orders on both sides
- recorded markets with a twin on polymarket.com: 462; with a two-sided book there too: 435
- twins where the US price is the cheaper one by more than the US fee: 54 (26 on the "Yes" side, 28 on the "No" side)
- took 436 seconds; 0 errors

Taking every one of these at the best US price would cost $348,271, and the gaps add up to $1,324.70. A gap is not a profit. On the history that exists, taking gaps like these lost money (docs/07_two_venues.md, section 4); they are recorded for the forward test fixed there.

The 25 largest by what the gap is worth at the size on offer:

| Buy on US | at | contracts there | polymarket.com bid / ask | gap after fee | gap x size | market |
|---|---:|---:|---:|---:|---:|---|
| No | 98.0c | 226,336 | 1.4c / 1.6c | 0.2c | $417.36 | Fed Decision in January: 50+ bps Increase |
| Yes | 98.0c | 35,694 | 98.7c / 98.8c | 0.5c | $172.90 | Another Fed Rate Hike in 2026?: Hike |
| No | 99.0c | 17,500 | 0.1c / 0.2c | 0.7c | $120.94 | Argentina Presidential Election Winner: Mauricio Macri |
| No | 99.0c | 16,500 | 0.2c / 0.3c | 0.6c | $97.53 | Argentina Presidential Election Winner: Facundo Manes |
| No | 99.0c | 19,566 | 0.2c / 0.4c | 0.5c | $96.09 | Argentina Presidential Election Winner: Juan Schiaretti |
| No | 9.4c | 4,617 | 87.0c / 88.0c | 1.7c | $76.79 | 2028 Presidential Election: Oregon Winner: Democratic Party |
| No | 11.7c | 4,494 | 85.0c / 86.0c | 1.2c | $52.29 | 2028 Presidential Election: Indiana Winner: Republican Party |
| No | 98.0c | 8,665 | 0.9c / 1.3c | 0.5c | $41.97 | GTA VI Online Released By...?: December 31, 2026 |
| No | 90.5c | 6,012 | 5.0c / 8.0c | 0.6c | $33.32 | 2028 Presidential Election: Missouri Winner: Democratic Party |
| No | 10.4c | 4,770 | 87.0c / 88.0c | 0.6c | $27.42 | 2028 Presidential Election: Kentucky Winner: Republican Party |
| No | 98.0c | 6,559 | 1.4c / 1.5c | 0.3c | $18.65 | Fed Decision in December: No Change |
| Yes | 3.5c | 433 | 7.0c / 8.0c | 3.1c | $13.55 | 2028 Presidential Election: Vermont Winner: Republican Party |
| Yes | 91.8c | 3,419 | 93.0c / 93.1c | 0.4c | $12.72 | 2028 Presidential Election: Connecticut Winner: Democratic Party |
| No | 8.0c | 575 | 87.0c / 89.0c | 2.2c | $12.60 | 2027 Minnesota Senate Special Election Winner: Democratic Party |
| No | 89.8c | 6,282 | 8.0c / 9.0c | 0.2c | $12.09 | 2028 Presidential Election: Colorado Winner: Republican Party |
| Yes | 89.5c | 2,538 | 91.0c / 92.0c | 0.5c | $11.84 | 2028 Presidential Election: Washington Winner: Democratic Party |
| No | 27.3c | 458 | 67.0c / 68.0c | 2.5c | $11.53 | 2028 Presidential Election: Michigan Winner: Democratic Party |
| Yes | 84.1c | 2,614 | 86.0c / 87.0c | 0.4c | $11.22 | 2028 Presidential Election: Virginia Winner: Democratic Party |
| No | 97.0c | 595 | 1.2c / 1.3c | 1.4c | $8.21 | Fed Decision in March: 50+ bps Increase |
| Yes | 2.0c | 288 | 5.0c / 9.0c | 2.8c | $8.02 | 2027 Minnesota Senate Democratic Nominee: John Hoffman |
| Yes | 12.0c | 118 | 19.0c / 21.0c | 5.8c | $6.90 | 2027 Minnesota Senate Republican Nominee: Tom Emmer |
| No | 94.0c | 324 | 3.2c / 3.4c | 2.0c | $6.42 | Fed Decision in April: 50+ bps Decrease |
| Yes | 5.0c | 140 | 10.0c / 14.0c | 4.5c | $6.25 | 2027 Minnesota Senate Democratic Nominee: Angie Craig |
| No | 98.0c | 1,025 | 1.1c / 1.2c | 0.6c | $5.99 | Fed Decision in March: 50+ bps Decrease |
| Yes | 10.7c | 243 | 14.0c / 15.0c | 2.2c | $5.46 | 2028 Presidential Election: Utah Winner: Democratic Party |

## Rewards for resting orders

Polymarket US pays people to leave orders near the best price (docs/08_rewards.md). A programme's pool is shared across all its markets. A side of a book is paid only while it holds the target size, and in programmes with a maximum spread only while both sides do, close together. This is how many would have been paid at the moment of this cycle.

| Programme | Pool | Target size | Max spread | Markets | Bid sides paid | Ask sides paid | Events with nobody paid |
|---|---:|---:|---:|---:|---:|---:|---:|
| metals_gold_updown_1d_20261110 (daily_event) | $1,000 | 5,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| metals_silver_updown_1d_20261110 (daily_event) | $750 | 3,000 | 3c | 1 | 1 | 1 | 0 of 1 |
| energy_wti_up_down_1d_20261121 (daily_event) | $500 | 2,500 | 3c | 1 | 1 | 1 | 0 of 1 |
| presidential_election_20261028 (daily_event) | $500 | 20,000 | none | 202 | 186 | 202 | 0 of 10 |
| energy_natgas_up_down_1d_20261121 (daily_event) | $250 | 1,250 | 3c | 1 | 1 | 1 | 0 of 1 |
| kpic_20261116 (daily_event) | $250 | 500 | 6c | 131 | 94 | 94 | 3 of 28 |
| politics_high_20261031 (daily_event) | $225 | 10,000 | none | 4 | 4 | 4 | 0 of 1 |
| finance_nvda_jenhua_20261112 (daily_event) | $200 | 2,500 | none | 18 | 18 | 18 | 0 of 4 |
| climate_20260924 (live) | $185 | 7,500 | none | 90 | 2 | 16 | 10 of 15 |
| finance_nvda_kimpow_20261112 (daily_event) | $100 | 500 | none | 1 | 1 | 1 | 0 of 1 |
| politics_mid_20261109 (daily_event) | $75 | 5,000 | none | 178 | 118 | 173 | 0 of 20 |
| macro_high_20260924 (daily_event) | $75 | 5,000 | none | 48 | 29 | 44 | 0 of 10 |
| culture_high_20260924 (daily_event) | $75 | 500 | none | 134 | 73 | 134 | 0 of 7 |
| metals_gold_updown_1h_20261110 (daily_event) | $60 | 3,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| finance_20261112 (daily_event) | $50 | 500 | none | 54 | 41 | 54 | 0 of 10 |
| climate_politics_science_strategic_20261013 (daily_event) | $50 | 3,000 | none | 19 | 16 | 18 | 0 of 5 |
| macro_strategic_20261012 (daily_event) | $50 | 3,000 | none | 39 | 36 | 39 | 0 of 11 |
| technology_20260924 (daily_event) | $50 | 1,000 | none | 108 | 37 | 67 | 4 of 13 |
| metals_silver_updown_1h_20261110 (daily_event) | $40 | 2,000 | 3c | 1 | 0 | 0 | 1 of 1 |
| culture_low_20260924_v2 (daily_event) | $40 | 500 | 6c | 945 | 468 | 468 | 16 of 73 |
| energy_wti_up_down_1h_20261121 (daily_event) | $30 | 1,500 | 3c | 1 | 0 | 0 | 1 of 1 |
| politics_trump_approval_weekly_20261019 (daily_event) | $30 | 2,000 | none | 8 | 5 | 7 | 0 of 1 |
| presidential_2028_state_winners_20261028 (daily_event) | $25 | 2,000 | 5c | 100 | 98 | 98 | 0 of 50 |
| politics_low_20261031 (daily_event) | $20 | 2,000 | none | 181 | 147 | 174 | 0 of 36 |
| mandeb_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 4 | 0 of 2 |
| mandeb_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 8 | 3 | 0 of 2 |
| hormuz_peak_day_20261116 (daily_event) | $17 | 2,500 | none | 12 | 10 | 4 | 0 of 2 |
| hormuz_weekly_20261116 (daily_event) | $17 | 2,500 | none | 12 | 6 | 9 | 0 of 2 |
| energy_natgas_up_down_1h_20261121 (daily_event) | $15 | 750 | 3c | 1 | 0 | 0 | 1 of 1 |
| diesel_day_week_month_20261110 (daily_event) | $15 | 500 | 6c | 106 | 54 | 54 | 2 of 6 |
| gas_state_20261110 (daily_event) | $15 | 500 | 6c | 98 | 24 | 24 | 5 of 11 |
| macro_low_20260924 (daily_event) | $15 | 5,000 | none | 86 | 46 | 65 | 0 of 10 |
| geopolitics_20260924 (daily_event) | $15 | 2,000 | none | 10 | 10 | 10 | 0 of 2 |
| science_20260924 (daily_event) | $10 | 10,000 | none | 3 | 1 | 2 | 1 of 2 |
| mandeb_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 14 | 16 | 0 of 3 |
| mandeb_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 16 | 0 of 3 |
| hormuz_7dma_monthend_20261116 (daily_event) | $8 | 1,500 | none | 18 | 13 | 16 | 0 of 3 |
| hormuz_7dma_high_20261116 (daily_event) | $8 | 1,500 | none | 18 | 12 | 17 | 0 of 3 |
| malacca_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 8 | 5 | 0 of 2 |
| panama_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 10 | 4 | 0 of 2 |
| suez_weekly_20261116 (daily_event) | $8 | 1,500 | none | 12 | 9 | 6 | 0 of 2 |
| mandeb_zero_20261116 (daily_event) | $3 | 1,000 | none | 1 | 1 | 1 | 0 of 1 |
| malacca_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 15 | 14 | 0 of 3 |
| panama_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 17 | 14 | 0 of 3 |
| suez_7dma_monthend_20261116 (daily_event) | $3 | 1,000 | none | 18 | 14 | 15 | 0 of 3 |
| politics_t4_coverage_20261103 (daily_event) | $2 | 2,000 | 6c | 1,243 | 0 | 0 | 158 of 158 |
