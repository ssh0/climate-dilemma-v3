<!-- Model version: v3.2-aerosol-2box-2pool | Coarse: run-bf0iss0x | Fine: run-zhe53uly | Zero-GHG: run-ji79zi_g | Zero-CO2: run-wp2nj_qu | Bal1: run-x6633mau | Bal2: run-lm4x9vuc -->

> **版情報**: 本監査は **`v3.2-aerosol-2box-2pool`**（10ストック・2プール炭素＋2層海洋＋エアロゾル冷却剥落、`run-bf0iss0x` / `run-zhe53uly`）に対する厳格監査結果です。v2.0 の記録は 本リポジトリ以前の旧アーカイブ版（別管理）です。

## 検証監査サマリー（`run-bf0iss0x`）

| 監査項目 | 結果 | 詳細 |
| --- | --- | --- |
| 実行完全性 | ok | 成功 49 / 失敗 0 / 時間超過 0 / 中断 0 / 未実行 0（予定 49） |
| モデル・承認区分 | exploratory | id=`climate_v3` / dt=0.125 Year (rk4) |
| 入力ハッシュ照合 | 一致 | 不一致: なし / 欠損: なし |
| 初期均衡点検（ストック） | transient / transient / transient / transient / transient / transient / transient / transient / transient / transient | 長期残留CO2プール（`perm_carbon`）: transient (net=1.154e+10); 短期循環CO2プール（`fast_carbon`）: transient (net=-4.746e+09); 大気中過剰CH4量(CO2e)（`excess_methane_co2e`）: transient (net=1.511e+08); 表層気温上昇(℃相当)（`warming_anomaly`）: transient (net=0.03206); 深層海洋水温上昇(℃相当)（`deep_ocean_warming`）: transient (net=0.00263); 適応防災ストック（`adaptation_shield`）: transient (net=0.004691); 国際協調(CO2価格カバー率)（`nation_coop`）: transient (net=0.001034); カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`）: transient (net=0.19); 企業グリーン転換シェア（`firm_green`）: transient (net=0.001531); 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`）: transient (net=3.909e-06) |
| ストック収支保存（台形積分） | 一部未検証 | 長期残留CO2プール（`perm_carbon`）: unverified_missing_stock (stock未出力); 短期循環CO2プール（`fast_carbon`）: unverified_missing_stock (stock未出力); 大気中過剰CH4量(CO2e)（`excess_methane_co2e`）: unverified_missing_flows (methane_decay); 表層気温上昇(℃相当)（`warming_anomaly`）: unverified_missing_flows (warming_increase, warming_decay); 深層海洋水温上昇(℃相当)（`deep_ocean_warming`）: unverified_missing_stock (stock未出力); 適応防災ストック（`adaptation_shield`）: unverified_missing_flows (adaptation_build, adaptation_depreciation); 国際協調(CO2価格カバー率)（`nation_coop`）: unverified_missing_flows (nation_join_flow, nation_defect_flow); カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`）: unverified_missing_flows (price_increase_flow, price_decay_flow); 企業グリーン転換シェア（`firm_green`）: unverified_missing_flows (firm_adopt_flow, firm_revert_flow); 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`）: unverified_missing_flows (cum_cost_inflow) |
| 非負点検（ストック） | 問題なし | 負のストックなし |
| 時間刻み半減収束 (`0.125→0.0625`) | 許容内 / 順位不変 | 大気中過剰CO2量（`excess_carbon`）: 最大差 6.967e+05 (tol=1.000e+07, OK); 年間CO2排出量（`co2_emissions`）: 最大差 1.995e+05 (tol=1.000e+06, OK); 大気中過剰CH4量(CO2e)（`excess_methane_co2e`）: 最大差 3.682e+04 (tol=5.000e+06, OK); 年間CH4排出量(CO2e)（`methane_emissions`）: 最大差 6.957e+03 (tol=1.000e+06, OK); 年間N2O排出量(CO2e)（`n2o_emissions`）: 最大差 1.417e+03 (tol=1.000e+06, OK); 表層気温上昇(℃相当)（`warming_anomaly`）: 最大差 6.524e-07 (tol=1.000e-02, OK); 適応防災ストック（`adaptation_shield`）: 最大差 5.210e-08 (tol=1.000e-02, OK); 国際協調(CO2価格カバー率)（`nation_coop`）: 最大差 1.357e-06 (tol=1.000e-02, OK); カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`）: 最大差 7.992e-06 (tol=1.000e-02, OK); 企業グリーン転換シェア（`firm_green`）: 最大差 1.779e-06 (tol=1.000e-02, OK); 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`）: 最大差 1.242e-08 (tol=1.000e-02, OK); 体感被害指数（`felt_damage`）: 最大差 3.250e-07 (tol=1.000e-02, OK); 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`）: 最大差 9.077e-08 (tol=1.000e-02, OK); 適応投資額(GDP比)（`adaptation_spend_gdp_share`）: 最大差 7.256e-10 (tol=1.000e-02, OK); 途上国資金移転(GDP比)（`climate_transfer_gdp_share`）: 最大差 4.401e-09 (tol=1.000e-02, OK); 南北負担格差指数（`inequity_burden_index`）: 最大差 3.432e-06 (tol=1.000e-02, OK) |
| 実測適合（Theil分解, `baseline`） | 算出済 | 大気中過剰CO2量（`excess_carbon`）: U=0.004 (U^M=0.167, U^S=0.095, U^C=0.738, 優勢=U_C); 年間CO2排出量（`co2_emissions`）: U=0.013 (U^M=0.140, U^S=0.008, U^C=0.852, 優勢=U_C); 大気中過剰CH4量(CO2e)（`excess_methane_co2e`）: U=0.007 (U^M=0.009, U^S=0.330, U^C=0.661, 優勢=U_C); 年間CH4排出量(CO2e)（`methane_emissions`）: U=0.009 (U^M=0.184, U^S=0.289, U^C=0.528, 優勢=U_C); 年間N2O排出量(CO2e)（`n2o_emissions`）: U=0.005 (U^M=0.008, U^S=0.000, U^C=0.992, 優勢=U_C); 表層気温上昇(℃相当)（`warming_anomaly`）: U=0.052 (U^M=0.004, U^S=0.002, U^C=0.994, 優勢=U_C); 国際協調(CO2価格カバー率)（`nation_coop`）: U=0.170 (U^M=0.260, U^S=0.469, U^C=0.271, 優勢=U_S); カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`）: U=0.139 (U^M=0.010, U^S=0.310, U^C=0.679, 優勢=U_C); 企業グリーン転換シェア（`firm_green`）: U=0.333 (U^M=0.157, U^S=0.808, U^C=0.035, 優勢=U_S) |

### 基準ケースとの差分・逆転時点

| ケース | 変数 | 基準最終 | ケース最終 | Δ最終 | パターン | 逆転時点 |
| --- | --- | ---: | ---: | ---: | --- | --- |
| `case-001` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.655e+12 | -3.488e+11 | `consistently_below` | なし |
| `case-001` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.914e+10 | -9.609e+09 | `consistently_below` | なし |
| `case-001` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.316e+11 | -1.319e+09 | `consistently_below` | なし |
| `case-001` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.242e+10 | -1.256e+08 | `consistently_below` | なし |
| `case-001` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.114e+09 | -2.592e+07 | `consistently_below` | なし |
| `case-001` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.673 | -0.28 | `crossover_down` | t=47.62 |
| `case-001` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5044 | -0.01498 | `crossover_down` | t=52.38 |
| `case-001` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9787 | +0.1055 | `consistently_above` | なし |
| `case-001` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.191 | +0.8044 | `crossover_up` | t=37.25 |
| `case-001` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5429 | +0.191 | `consistently_above` | なし |
| `case-001` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02439 | +0.01 | `consistently_above` | なし |
| `case-001` | 体感被害指数（`felt_damage`） | 1.455 | 1.309 | -0.1453 | `crossover_down` | t=47.38 |
| `case-001` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01772 | +0.008075 | `consistently_above` | なし |
| `case-001` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002135 | -0.0002273 | `crossover_down` | t=47.5 |
| `case-001` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0002258 | +0.0001241 | `consistently_above` | なし |
| `case-001` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.34 | -0.2229 | `consistently_below` | なし |
| `case-002` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.659e+12 | -3.453e+11 | `consistently_below` | なし |
| `case-002` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.922e+10 | -9.527e+09 | `consistently_below` | なし |
| `case-002` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.93e+10 | -4.366e+10 | `consistently_below` | なし |
| `case-002` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.415e+09 | -4.134e+09 | `consistently_below` | なし |
| `case-002` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.287e+09 | -8.529e+08 | `consistently_below` | なし |
| `case-002` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.487 | -0.4664 | `multi_crossover` | t=38, t=41.88 |
| `case-002` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4925 | -0.02686 | `multi_crossover` | t=39.12, t=43.38 |
| `case-002` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9766 | +0.1034 | `consistently_above` | なし |
| `case-002` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.174 | +0.7875 | `crossover_up` | t=37.25 |
| `case-002` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5416 | +0.1896 | `consistently_above` | なし |
| `case-002` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02467 | +0.01029 | `consistently_above` | なし |
| `case-002` | 体感被害指数（`felt_damage`） | 1.455 | 1.212 | -0.2427 | `multi_crossover` | t=38, t=41.88 |
| `case-002` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01814 | +0.008489 | `consistently_above` | なし |
| `case-002` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.001984 | -0.0003791 | `multi_crossover` | t=38, t=41.88 |
| `case-002` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0002232 | +0.0001215 | `consistently_above` | なし |
| `case-002` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.309 | -0.2538 | `consistently_below` | なし |
| `case-004` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 2.01e+12 | +5.752e+09 | `crossover_up` | t=38.5 |
| `case-004` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.871e+10 | -3.579e+07 | `multi_crossover` | t=36.25, t=38, t=100.9 |
| `case-004` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 9.551e+10 | -3.745e+10 | `consistently_below` | なし |
| `case-004` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.989e+09 | -3.56e+09 | `consistently_below` | なし |
| `case-004` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.406e+09 | -7.345e+08 | `consistently_below` | なし |
| `case-004` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.791 | -0.1621 | `consistently_below` | なし |
| `case-004` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5107 | -0.008732 | `consistently_below` | なし |
| `case-004` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.871 | -0.002218 | `crossover_down` | t=38.25 |
| `case-004` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 0.3885 | +0.001681 | `multi_crossover` | t=38.12, t=42.25, t=99.25 |
| `case-004` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.3533 | +0.001383 | `multi_crossover` | t=36.88, t=95.12 |
| `case-004` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.01456 | +0.0001743 | `consistently_above` | なし |
| `case-004` | 体感被害指数（`felt_damage`） | 1.455 | 1.371 | -0.08324 | `consistently_below` | なし |
| `case-004` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01008 | +0.0004353 | `consistently_above` | なし |
| `case-004` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002232 | -0.0001309 | `consistently_below` | なし |
| `case-004` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0001018 | +1.237e-07 | `multi_crossover` | t=38.88, t=104.6 |
| `case-004` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.535 | -0.02743 | `consistently_below` | なし |
| `case-005` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.655e+12 | -3.494e+11 | `consistently_below` | なし |
| `case-005` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.914e+10 | -9.609e+09 | `consistently_below` | なし |
| `case-005` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.316e+11 | -1.319e+09 | `consistently_below` | なし |
| `case-005` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.242e+10 | -1.256e+08 | `consistently_below` | なし |
| `case-005` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.114e+09 | -2.592e+07 | `consistently_below` | なし |
| `case-005` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.673 | -0.2807 | `crossover_down` | t=47.62 |
| `case-005` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5044 | -0.01502 | `crossover_down` | t=52.38 |
| `case-005` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9787 | +0.1055 | `consistently_above` | なし |
| `case-005` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.191 | +0.8043 | `crossover_up` | t=37.25 |
| `case-005` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5429 | +0.191 | `consistently_above` | なし |
| `case-005` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02441 | +0.01003 | `consistently_above` | なし |
| `case-005` | 体感被害指数（`felt_damage`） | 1.455 | 1.309 | -0.1456 | `crossover_down` | t=47.25 |
| `case-005` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01772 | +0.008075 | `consistently_above` | なし |
| `case-005` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002135 | -0.0002278 | `crossover_down` | t=47.5 |
| `case-005` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.001411 | +0.00131 | `consistently_above` | なし |
| `case-005` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.223 | -0.3396 | `consistently_below` | なし |
| `case-006` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.658e+12 | -3.459e+11 | `consistently_below` | なし |
| `case-006` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.922e+10 | -9.527e+09 | `consistently_below` | なし |
| `case-006` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.93e+10 | -4.366e+10 | `consistently_below` | なし |
| `case-006` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.415e+09 | -4.134e+09 | `consistently_below` | なし |
| `case-006` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.287e+09 | -8.529e+08 | `consistently_below` | なし |
| `case-006` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.486 | -0.467 | `multi_crossover` | t=38, t=41.88 |
| `case-006` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4925 | -0.0269 | `multi_crossover` | t=39.12, t=43.38 |
| `case-006` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9766 | +0.1034 | `consistently_above` | なし |
| `case-006` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.174 | +0.7874 | `crossover_up` | t=37.25 |
| `case-006` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5416 | +0.1896 | `consistently_above` | なし |
| `case-006` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.0247 | +0.01031 | `consistently_above` | なし |
| `case-006` | 体感被害指数（`felt_damage`） | 1.455 | 1.211 | -0.243 | `multi_crossover` | t=38, t=41.88 |
| `case-006` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01814 | +0.008489 | `consistently_above` | なし |
| `case-006` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.001983 | -0.0003796 | `multi_crossover` | t=38, t=41.88 |
| `case-006` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.001395 | +0.001293 | `consistently_above` | なし |
| `case-006` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.192 | -0.3708 | `consistently_below` | なし |
| `case-007` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.994e+12 | -1.027e+10 | `crossover_down` | t=36.12 |
| `case-007` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.847e+10 | -2.728e+08 | `multi_crossover` | t=35.88, t=67.12, t=86.75 |
| `case-007` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.329e+11 | -2.046e+07 | `consistently_below` | なし |
| `case-007` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.255e+10 | -3.426e+06 | `multi_crossover` | t=35.38, t=68.75, t=88.5 |
| `case-007` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.139e+09 | -7.068e+05 | `multi_crossover` | t=35.38, t=68.75, t=88.5 |
| `case-007` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.945 | -0.007834 | `multi_crossover` | t=36.12, t=48.75 |
| `case-007` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.519 | -0.0004063 | `crossover_down` | t=53 |
| `case-007` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.8847 | +0.01146 | `multi_crossover` | t=62, t=86.62 |
| `case-007` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 0.3903 | +0.003486 | `multi_crossover` | t=40.5, t=72.12, t=93.25 |
| `case-007` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.3559 | +0.003927 | `multi_crossover` | t=67.5, t=85.88 |
| `case-007` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.01463 | +0.0002476 | `consistently_above` | なし |
| `case-007` | 体感被害指数（`felt_damage`） | 1.455 | 1.451 | -0.004002 | `multi_crossover` | t=36.12, t=48.5 |
| `case-007` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.009792 | +0.0001453 | `multi_crossover` | t=35.25, t=68.12, t=86.88 |
| `case-007` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002356 | -6.309e-06 | `multi_crossover` | t=36.25, t=48.5 |
| `case-007` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0006416 | +0.0005398 | `consistently_above` | なし |
| `case-007` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.487 | -0.07625 | `consistently_below` | なし |
| `case-008` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 2.001e+12 | -2.725e+09 | `crossover_down` | t=36.25 |
| `case-008` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.858e+10 | -1.621e+08 | `multi_crossover` | t=35.88, t=55, t=99.5 |
| `case-008` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 9.541e+10 | -3.756e+10 | `consistently_below` | なし |
| `case-008` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.964e+09 | -3.586e+09 | `consistently_below` | なし |
| `case-008` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.4e+09 | -7.398e+08 | `consistently_below` | なし |
| `case-008` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.784 | -0.1693 | `consistently_below` | なし |
| `case-008` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5103 | -0.009151 | `consistently_below` | なし |
| `case-008` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.8768 | +0.003546 | `multi_crossover` | t=52.12, t=104 |
| `case-008` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 0.3895 | +0.002664 | `multi_crossover` | t=40.5, t=59.12, t=100.2 |
| `case-008` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.3552 | +0.00324 | `multi_crossover` | t=55, t=95.12 |
| `case-008` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.01479 | +0.000401 | `consistently_above` | なし |
| `case-008` | 体感被害指数（`felt_damage`） | 1.455 | 1.368 | -0.08696 | `consistently_below` | なし |
| `case-008` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01015 | +0.0005049 | `consistently_above` | なし |
| `case-008` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002226 | -0.0001367 | `consistently_below` | なし |
| `case-008` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0006385 | +0.0005368 | `consistently_above` | なし |
| `case-008` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.461 | -0.1022 | `consistently_below` | なし |
| `case-009` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.57e+12 | -4.344e+11 | `consistently_below` | なし |
| `case-009` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.742e+10 | -1.133e+10 | `consistently_below` | なし |
| `case-009` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.643e+09 | `consistently_below` | なし |
| `case-009` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.554e+08 | `consistently_below` | なし |
| `case-009` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.206e+07 | `consistently_below` | なし |
| `case-009` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.594 | -0.3591 | `crossover_down` | t=46.38 |
| `case-009` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4997 | -0.01968 | `crossover_down` | t=51.25 |
| `case-009` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9963 | +0.1231 | `consistently_above` | なし |
| `case-009` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.234 | +1.847 | `crossover_up` | t=35.62 |
| `case-009` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5625 | +0.2106 | `consistently_above` | なし |
| `case-009` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02722 | +0.01283 | `consistently_above` | なし |
| `case-009` | 体感被害指数（`felt_damage`） | 1.455 | 1.268 | -0.1868 | `crossover_down` | t=46.12 |
| `case-009` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01922 | +0.009571 | `consistently_above` | なし |
| `case-009` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002071 | -0.0002918 | `crossover_down` | t=46.25 |
| `case-009` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004027 | +0.000301 | `consistently_above` | なし |
| `case-009` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.289 | -0.2741 | `crossover_down` | t=36.12 |
| `case-010` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.571e+12 | -4.335e+11 | `consistently_below` | なし |
| `case-010` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.744e+10 | -1.13e+10 | `consistently_below` | なし |
| `case-010` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.681e+10 | -4.615e+10 | `consistently_below` | なし |
| `case-010` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.188e+09 | -4.362e+09 | `consistently_below` | なし |
| `case-010` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.24e+09 | -8.999e+08 | `consistently_below` | なし |
| `case-010` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.396 | -0.5576 | `multi_crossover` | t=35.38, t=42.75 |
| `case-010` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4864 | -0.03299 | `crossover_down` | t=45.62 |
| `case-010` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9961 | +0.1229 | `consistently_above` | なし |
| `case-010` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.232 | +1.845 | `crossover_up` | t=35.62 |
| `case-010` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5619 | +0.21 | `consistently_above` | なし |
| `case-010` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02762 | +0.01323 | `consistently_above` | なし |
| `case-010` | 体感被害指数（`felt_damage`） | 1.455 | 1.163 | -0.2912 | `multi_crossover` | t=35.38, t=42.62 |
| `case-010` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01972 | +0.01007 | `consistently_above` | なし |
| `case-010` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.001909 | -0.000454 | `multi_crossover` | t=35.38, t=42.75 |
| `case-010` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004029 | +0.0003012 | `consistently_above` | なし |
| `case-010` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.254 | -0.309 | `crossover_down` | t=36.12 |
| `case-011` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.701e+12 | -3.028e+11 | `consistently_below` | なし |
| `case-011` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.147e+10 | -7.272e+09 | `consistently_below` | なし |
| `case-011` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.314e+11 | -1.606e+09 | `consistently_below` | なし |
| `case-011` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.24e+10 | -1.518e+08 | `consistently_below` | なし |
| `case-011` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.109e+09 | -3.132e+07 | `consistently_below` | なし |
| `case-011` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.707 | -0.2465 | `crossover_down` | t=46.25 |
| `case-011` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5061 | -0.0133 | `crossover_down` | t=51.12 |
| `case-011` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.993 | +0.1198 | `consistently_above` | なし |
| `case-011` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.015 | +1.628 | `crossover_up` | t=35.5 |
| `case-011` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4367 | +0.08477 | `consistently_above` | なし |
| `case-011` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02226 | +0.007881 | `consistently_above` | なし |
| `case-011` | 体感被害指数（`felt_damage`） | 1.455 | 1.327 | -0.1274 | `crossover_down` | t=45.88 |
| `case-011` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01483 | +0.005188 | `consistently_above` | なし |
| `case-011` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002163 | -0.0001996 | `crossover_down` | t=46 |
| `case-011` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004478 | +0.0003461 | `consistently_above` | なし |
| `case-011` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.375 | -0.188 | `crossover_down` | t=36.5 |
| `case-012` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.699e+12 | -3.05e+11 | `consistently_below` | なし |
| `case-012` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.138e+10 | -7.363e+09 | `consistently_below` | なし |
| `case-012` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.7e+10 | -4.596e+10 | `consistently_below` | なし |
| `case-012` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.206e+09 | -4.344e+09 | `consistently_below` | なし |
| `case-012` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.244e+09 | -8.962e+08 | `consistently_below` | なし |
| `case-012` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.506 | -0.4468 | `multi_crossover` | t=35.5, t=42.38 |
| `case-012` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4935 | -0.02592 | `crossover_down` | t=44.88 |
| `case-012` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9927 | +0.1195 | `consistently_above` | なし |
| `case-012` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.02 | +1.633 | `crossover_up` | t=35.5 |
| `case-012` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4396 | +0.08765 | `consistently_above` | なし |
| `case-012` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02277 | +0.008385 | `consistently_above` | なし |
| `case-012` | 体感被害指数（`felt_damage`） | 1.455 | 1.223 | -0.2319 | `multi_crossover` | t=35.5, t=42.25 |
| `case-012` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01545 | +0.005799 | `consistently_above` | なし |
| `case-012` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002 | -0.0003627 | `multi_crossover` | t=35.5, t=42.25 |
| `case-012` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.000447 | +0.0003453 | `consistently_above` | なし |
| `case-012` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.337 | -0.2256 | `crossover_down` | t=36.5 |
| `case-013` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.57e+12 | -4.345e+11 | `consistently_below` | なし |
| `case-013` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.742e+10 | -1.133e+10 | `consistently_below` | なし |
| `case-013` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.643e+09 | `consistently_below` | なし |
| `case-013` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.554e+08 | `consistently_below` | なし |
| `case-013` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.206e+07 | `consistently_below` | なし |
| `case-013` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.594 | -0.3592 | `crossover_down` | t=46.38 |
| `case-013` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4997 | -0.01969 | `crossover_down` | t=51.25 |
| `case-013` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9963 | +0.1231 | `consistently_above` | なし |
| `case-013` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.234 | +1.847 | `crossover_up` | t=35.75 |
| `case-013` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5625 | +0.2106 | `consistently_above` | なし |
| `case-013` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02722 | +0.01283 | `consistently_above` | なし |
| `case-013` | 体感被害指数（`felt_damage`） | 1.455 | 1.268 | -0.1868 | `crossover_down` | t=46.12 |
| `case-013` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01922 | +0.009571 | `consistently_above` | なし |
| `case-013` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002071 | -0.0002919 | `crossover_down` | t=46.25 |
| `case-013` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002517 | +0.002415 | `consistently_above` | なし |
| `case-013` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.099 | -0.4639 | `consistently_below` | なし |
| `case-014` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.571e+12 | -4.336e+11 | `consistently_below` | なし |
| `case-014` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.744e+10 | -1.13e+10 | `consistently_below` | なし |
| `case-014` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.681e+10 | -4.615e+10 | `consistently_below` | なし |
| `case-014` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.188e+09 | -4.362e+09 | `consistently_below` | なし |
| `case-014` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.24e+09 | -8.999e+08 | `consistently_below` | なし |
| `case-014` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.396 | -0.5576 | `multi_crossover` | t=35.38, t=42.75 |
| `case-014` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4864 | -0.033 | `crossover_down` | t=45.62 |
| `case-014` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9961 | +0.1229 | `consistently_above` | なし |
| `case-014` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.232 | +1.845 | `crossover_up` | t=35.75 |
| `case-014` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5619 | +0.21 | `consistently_above` | なし |
| `case-014` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02762 | +0.01324 | `consistently_above` | なし |
| `case-014` | 体感被害指数（`felt_damage`） | 1.455 | 1.163 | -0.2912 | `multi_crossover` | t=35.38, t=42.62 |
| `case-014` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01972 | +0.01007 | `consistently_above` | なし |
| `case-014` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.001909 | -0.0004541 | `multi_crossover` | t=35.38, t=42.75 |
| `case-014` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002518 | +0.002417 | `consistently_above` | なし |
| `case-014` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.062 | -0.5008 | `consistently_below` | なし |
| `case-015` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.701e+12 | -3.029e+11 | `consistently_below` | なし |
| `case-015` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.147e+10 | -7.272e+09 | `consistently_below` | なし |
| `case-015` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.314e+11 | -1.606e+09 | `consistently_below` | なし |
| `case-015` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.24e+10 | -1.518e+08 | `consistently_below` | なし |
| `case-015` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.109e+09 | -3.132e+07 | `consistently_below` | なし |
| `case-015` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.707 | -0.2466 | `crossover_down` | t=46.25 |
| `case-015` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5061 | -0.01331 | `crossover_down` | t=51 |
| `case-015` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.993 | +0.1198 | `consistently_above` | なし |
| `case-015` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.015 | +1.628 | `crossover_up` | t=35.62 |
| `case-015` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4367 | +0.08477 | `consistently_above` | なし |
| `case-015` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02227 | +0.007886 | `consistently_above` | なし |
| `case-015` | 体感被害指数（`felt_damage`） | 1.455 | 1.327 | -0.1274 | `crossover_down` | t=45.88 |
| `case-015` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01483 | +0.005188 | `consistently_above` | なし |
| `case-015` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002163 | -0.0001998 | `crossover_down` | t=46 |
| `case-015` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002799 | +0.002697 | `consistently_above` | なし |
| `case-015` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.139 | -0.4239 | `consistently_below` | なし |
| `case-016` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.699e+12 | -3.052e+11 | `consistently_below` | なし |
| `case-016` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.138e+10 | -7.363e+09 | `consistently_below` | なし |
| `case-016` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.7e+10 | -4.596e+10 | `consistently_below` | なし |
| `case-016` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.206e+09 | -4.344e+09 | `consistently_below` | なし |
| `case-016` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.244e+09 | -8.962e+08 | `consistently_below` | なし |
| `case-016` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.506 | -0.4469 | `multi_crossover` | t=35.5, t=42.38 |
| `case-016` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4935 | -0.02593 | `crossover_down` | t=44.88 |
| `case-016` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9927 | +0.1195 | `consistently_above` | なし |
| `case-016` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.02 | +1.633 | `crossover_up` | t=35.62 |
| `case-016` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4396 | +0.08765 | `consistently_above` | なし |
| `case-016` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02277 | +0.008391 | `consistently_above` | なし |
| `case-016` | 体感被害指数（`felt_damage`） | 1.455 | 1.223 | -0.232 | `multi_crossover` | t=35.5, t=42.25 |
| `case-016` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01545 | +0.0058 | `consistently_above` | なし |
| `case-016` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002 | -0.0003628 | `multi_crossover` | t=35.5, t=42.25 |
| `case-016` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002794 | +0.002692 | `consistently_above` | なし |
| `case-016` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.1 | -0.463 | `consistently_below` | なし |
| `case-017` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.558e+12 | -4.463e+11 | `consistently_below` | なし |
| `case-017` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.726e+10 | -1.149e+10 | `consistently_below` | なし |
| `case-017` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.663e+09 | `consistently_below` | なし |
| `case-017` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.573e+08 | `consistently_below` | なし |
| `case-017` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.245e+07 | `consistently_below` | なし |
| `case-017` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.583 | -0.3706 | `crossover_down` | t=46.12 |
| `case-017` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.499 | -0.02038 | `crossover_down` | t=51 |
| `case-017` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9983 | +0.1251 | `consistently_above` | なし |
| `case-017` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.351 | +1.964 | `crossover_up` | t=35.38 |
| `case-017` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5644 | +0.2125 | `consistently_above` | なし |
| `case-017` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02756 | +0.01317 | `consistently_above` | なし |
| `case-017` | 体感被害指数（`felt_damage`） | 1.455 | 1.262 | -0.1928 | `crossover_down` | t=45.75 |
| `case-017` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01934 | +0.009695 | `consistently_above` | なし |
| `case-017` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002061 | -0.0003012 | `crossover_down` | t=46 |
| `case-017` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004237 | +0.000322 | `consistently_above` | なし |
| `case-017` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.283 | -0.2802 | `crossover_down` | t=36.12 |
| `case-018` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.559e+12 | -4.454e+11 | `consistently_below` | なし |
| `case-018` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.728e+10 | -1.147e+10 | `consistently_below` | なし |
| `case-018` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.63e+10 | -4.666e+10 | `consistently_below` | なし |
| `case-018` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.14e+09 | -4.409e+09 | `consistently_below` | なし |
| `case-018` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.23e+09 | -9.097e+08 | `consistently_below` | なし |
| `case-018` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.382 | -0.5713 | `crossover_down` | t=42.75 |
| `case-018` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4855 | -0.03395 | `crossover_down` | t=45.75 |
| `case-018` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9982 | +0.125 | `consistently_above` | なし |
| `case-018` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.351 | +1.964 | `crossover_up` | t=35.38 |
| `case-018` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5638 | +0.2119 | `consistently_above` | なし |
| `case-018` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02797 | +0.01358 | `consistently_above` | なし |
| `case-018` | 体感被害指数（`felt_damage`） | 1.455 | 1.156 | -0.2985 | `crossover_down` | t=42.62 |
| `case-018` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01985 | +0.0102 | `consistently_above` | なし |
| `case-018` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.001897 | -0.0004653 | `crossover_down` | t=42.75 |
| `case-018` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004242 | +0.0003225 | `consistently_above` | なし |
| `case-018` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.247 | -0.3158 | `crossover_down` | t=36.12 |
| `case-019` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.684e+12 | -3.206e+11 | `consistently_below` | なし |
| `case-019` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.119e+10 | -7.561e+09 | `consistently_below` | なし |
| `case-019` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.656e+09 | `consistently_below` | なし |
| `case-019` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.566e+08 | `consistently_below` | なし |
| `case-019` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.231e+07 | `consistently_below` | なし |
| `case-019` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.691 | -0.2625 | `crossover_down` | t=45.88 |
| `case-019` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5052 | -0.01425 | `crossover_down` | t=50.75 |
| `case-019` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9975 | +0.1242 | `consistently_above` | なし |
| `case-019` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.301 | +1.915 | `crossover_up` | t=35.38 |
| `case-019` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4401 | +0.08821 | `consistently_above` | なし |
| `case-019` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02277 | +0.008385 | `consistently_above` | なし |
| `case-019` | 体感被害指数（`felt_damage`） | 1.455 | 1.319 | -0.1357 | `crossover_down` | t=45.5 |
| `case-019` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01505 | +0.005403 | `consistently_above` | なし |
| `case-019` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.00215 | -0.0002126 | `crossover_down` | t=45.62 |
| `case-019` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0005092 | +0.0004075 | `consistently_above` | なし |
| `case-019` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.36 | -0.2029 | `crossover_down` | t=36.38 |
| `case-020` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.681e+12 | -3.23e+11 | `consistently_below` | なし |
| `case-020` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.109e+10 | -7.655e+09 | `consistently_below` | なし |
| `case-020` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.634e+10 | -4.662e+10 | `consistently_below` | なし |
| `case-020` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.144e+09 | -4.405e+09 | `consistently_below` | なし |
| `case-020` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.231e+09 | -9.088e+08 | `consistently_below` | なし |
| `case-020` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.488 | -0.4657 | `crossover_down` | t=42.38 |
| `case-020` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4922 | -0.02719 | `crossover_down` | t=45.25 |
| `case-020` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9974 | +0.1242 | `consistently_above` | なし |
| `case-020` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.302 | +1.915 | `crossover_up` | t=35.38 |
| `case-020` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4431 | +0.09118 | `consistently_above` | なし |
| `case-020` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02329 | +0.008904 | `consistently_above` | なし |
| `case-020` | 体感被害指数（`felt_damage`） | 1.455 | 1.213 | -0.2418 | `crossover_down` | t=42.25 |
| `case-020` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01567 | +0.006028 | `consistently_above` | なし |
| `case-020` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.001985 | -0.0003781 | `crossover_down` | t=42.38 |
| `case-020` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0005072 | +0.0004055 | `consistently_above` | なし |
| `case-020` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.321 | -0.2413 | `crossover_down` | t=36.38 |
| `case-021` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.558e+12 | -4.463e+11 | `consistently_below` | なし |
| `case-021` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.726e+10 | -1.149e+10 | `consistently_below` | なし |
| `case-021` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.663e+09 | `consistently_below` | なし |
| `case-021` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.573e+08 | `consistently_below` | なし |
| `case-021` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.245e+07 | `consistently_below` | なし |
| `case-021` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.583 | -0.3706 | `crossover_down` | t=46.12 |
| `case-021` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.499 | -0.02038 | `crossover_down` | t=51 |
| `case-021` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9983 | +0.1251 | `consistently_above` | なし |
| `case-021` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.351 | +1.964 | `crossover_up` | t=35.5 |
| `case-021` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5644 | +0.2125 | `consistently_above` | なし |
| `case-021` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02756 | +0.01318 | `consistently_above` | なし |
| `case-021` | 体感被害指数（`felt_damage`） | 1.455 | 1.262 | -0.1928 | `crossover_down` | t=45.75 |
| `case-021` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01934 | +0.009695 | `consistently_above` | なし |
| `case-021` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002061 | -0.0003012 | `crossover_down` | t=46 |
| `case-021` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002648 | +0.002547 | `consistently_above` | なし |
| `case-021` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.085 | -0.4781 | `crossover_down` | t=35.38 |
| `case-022` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.559e+12 | -4.455e+11 | `consistently_below` | なし |
| `case-022` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.728e+10 | -1.147e+10 | `consistently_below` | なし |
| `case-022` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.63e+10 | -4.666e+10 | `consistently_below` | なし |
| `case-022` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.14e+09 | -4.409e+09 | `consistently_below` | なし |
| `case-022` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.23e+09 | -9.097e+08 | `consistently_below` | なし |
| `case-022` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.382 | -0.5713 | `crossover_down` | t=42.75 |
| `case-022` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4855 | -0.03395 | `crossover_down` | t=45.75 |
| `case-022` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9982 | +0.125 | `consistently_above` | なし |
| `case-022` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.351 | +1.964 | `crossover_up` | t=35.5 |
| `case-022` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5638 | +0.2119 | `consistently_above` | なし |
| `case-022` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02797 | +0.01359 | `consistently_above` | なし |
| `case-022` | 体感被害指数（`felt_damage`） | 1.455 | 1.156 | -0.2985 | `crossover_down` | t=42.62 |
| `case-022` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01985 | +0.0102 | `consistently_above` | なし |
| `case-022` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.001897 | -0.0004653 | `crossover_down` | t=42.75 |
| `case-022` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002651 | +0.002549 | `consistently_above` | なし |
| `case-022` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.047 | -0.5157 | `crossover_down` | t=35.38 |
| `case-023` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.684e+12 | -3.206e+11 | `consistently_below` | なし |
| `case-023` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.119e+10 | -7.561e+09 | `consistently_below` | なし |
| `case-023` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.656e+09 | `consistently_below` | なし |
| `case-023` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.566e+08 | `consistently_below` | なし |
| `case-023` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.231e+07 | `consistently_below` | なし |
| `case-023` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.691 | -0.2625 | `crossover_down` | t=45.88 |
| `case-023` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5052 | -0.01425 | `crossover_down` | t=50.75 |
| `case-023` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9975 | +0.1242 | `consistently_above` | なし |
| `case-023` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.301 | +1.915 | `crossover_up` | t=35.38 |
| `case-023` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4401 | +0.08821 | `consistently_above` | なし |
| `case-023` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02277 | +0.008387 | `consistently_above` | なし |
| `case-023` | 体感被害指数（`felt_damage`） | 1.455 | 1.319 | -0.1357 | `crossover_down` | t=45.5 |
| `case-023` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01505 | +0.005403 | `consistently_above` | なし |
| `case-023` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.00215 | -0.0002126 | `crossover_down` | t=45.62 |
| `case-023` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.003183 | +0.003081 | `consistently_above` | なし |
| `case-023` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.099 | -0.464 | `crossover_down` | t=35.5 |
| `case-024` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.681e+12 | -3.23e+11 | `consistently_below` | なし |
| `case-024` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.109e+10 | -7.655e+09 | `consistently_below` | なし |
| `case-024` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.634e+10 | -4.662e+10 | `consistently_below` | なし |
| `case-024` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.144e+09 | -4.405e+09 | `consistently_below` | なし |
| `case-024` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.231e+09 | -9.088e+08 | `consistently_below` | なし |
| `case-024` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.487 | -0.4657 | `crossover_down` | t=42.38 |
| `case-024` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.4922 | -0.0272 | `crossover_down` | t=45.25 |
| `case-024` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9974 | +0.1242 | `consistently_above` | なし |
| `case-024` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.302 | +1.915 | `crossover_up` | t=35.38 |
| `case-024` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4431 | +0.09119 | `consistently_above` | なし |
| `case-024` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02329 | +0.008906 | `consistently_above` | なし |
| `case-024` | 体感被害指数（`felt_damage`） | 1.455 | 1.213 | -0.2418 | `crossover_down` | t=42.25 |
| `case-024` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01567 | +0.006028 | `consistently_above` | なし |
| `case-024` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.001985 | -0.0003781 | `crossover_down` | t=42.38 |
| `case-024` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.00317 | +0.003068 | `consistently_above` | なし |
| `case-024` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.059 | -0.5035 | `crossover_down` | t=35.38 |
| `case-025` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.665e+12 | -3.387e+11 | `consistently_below` | なし |
| `case-025` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.94e+10 | -9.346e+09 | `consistently_below` | なし |
| `case-025` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.317e+11 | -1.289e+09 | `consistently_below` | なし |
| `case-025` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.243e+10 | -1.229e+08 | `consistently_below` | なし |
| `case-025` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.115e+09 | -2.535e+07 | `consistently_below` | なし |
| `case-025` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.682 | -0.2713 | `crossover_down` | t=47.62 |
| `case-025` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5705 | +0.05107 | `consistently_above` | なし |
| `case-025` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9755 | +0.1023 | `consistently_above` | なし |
| `case-025` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.141 | +0.7544 | `crossover_up` | t=37.25 |
| `case-025` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5374 | +0.1855 | `consistently_above` | なし |
| `case-025` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02456 | +0.01017 | `consistently_above` | なし |
| `case-025` | 体感被害指数（`felt_damage`） | 1.455 | 1.208 | -0.2469 | `consistently_below` | なし |
| `case-025` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01746 | +0.007811 | `consistently_above` | なし |
| `case-025` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002783 | +0.0004206 | `consistently_above` | なし |
| `case-025` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0002188 | +0.0001171 | `consistently_above` | なし |
| `case-025` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.329 | -0.2333 | `crossover_down` | t=36.12 |
| `case-026` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.669e+12 | -3.347e+11 | `consistently_below` | なし |
| `case-026` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.95e+10 | -9.25e+09 | `consistently_below` | なし |
| `case-026` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.953e+10 | -4.343e+10 | `consistently_below` | なし |
| `case-026` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.434e+09 | -4.115e+09 | `consistently_below` | なし |
| `case-026` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.291e+09 | -8.49e+08 | `consistently_below` | なし |
| `case-026` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.497 | -0.4563 | `multi_crossover` | t=38, t=41.88 |
| `case-026` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5585 | +0.03911 | `consistently_above` | なし |
| `case-026` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9728 | +0.09958 | `consistently_above` | なし |
| `case-026` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.124 | +0.7367 | `crossover_up` | t=37.25 |
| `case-026` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5359 | +0.1839 | `consistently_above` | なし |
| `case-026` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02479 | +0.01041 | `consistently_above` | なし |
| `case-026` | 体感被害指数（`felt_damage`） | 1.455 | 1.12 | -0.334 | `consistently_below` | なし |
| `case-026` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01786 | +0.008211 | `consistently_above` | なし |
| `case-026` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002583 | +0.0002202 | `consistently_above` | なし |
| `case-026` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0002161 | +0.0001144 | `consistently_above` | なし |
| `case-026` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.299 | -0.2635 | `crossover_down` | t=36 |
| `case-027` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 2.186e+12 | +1.822e+11 | `consistently_above` | なし |
| `case-027` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 3.393e+10 | +5.18e+09 | `crossover_up` | t=35.5 |
| `case-027` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.339e+11 | +8.884e+08 | `consistently_above` | なし |
| `case-027` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.263e+10 | +8.163e+07 | `consistently_above` | なし |
| `case-027` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.157e+09 | +1.684e+07 | `consistently_above` | なし |
| `case-027` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 3.084 | +0.1307 | `crossover_up` | t=52 |
| `case-027` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5915 | +0.07214 | `consistently_above` | なし |
| `case-027` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.7552 | -0.118 | `consistently_below` | なし |
| `case-027` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 0.2826 | -0.1042 | `crossover_down` | t=41 |
| `case-027` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.2652 | -0.08676 | `consistently_below` | なし |
| `case-027` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.0115 | -0.002884 | `crossover_down` | t=41.88 |
| `case-027` | 体感被害指数（`felt_damage`） | 1.455 | 1.395 | -0.05982 | `consistently_below` | なし |
| `case-027` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.006753 | -0.002893 | `consistently_below` | なし |
| `case-027` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.003217 | +0.000854 | `consistently_above` | なし |
| `case-027` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 7.861e-05 | -2.311e-05 | `consistently_below` | なし |
| `case-027` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.656 | +0.09277 | `consistently_above` | なし |
| `case-028` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 2.193e+12 | +1.885e+11 | `consistently_above` | なし |
| `case-028` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 3.395e+10 | +5.206e+09 | `crossover_up` | t=35.5 |
| `case-028` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.019e+11 | -3.104e+10 | `consistently_below` | なし |
| `case-028` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 9.581e+09 | -2.969e+09 | `consistently_below` | なし |
| `case-028` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.527e+09 | -6.125e+08 | `consistently_below` | なし |
| `case-028` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.946 | -0.006712 | `consistently_below` | なし |
| `case-028` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5847 | +0.06526 | `consistently_above` | なし |
| `case-028` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.7517 | -0.1215 | `consistently_below` | なし |
| `case-028` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 0.2828 | -0.1041 | `crossover_down` | t=41.12 |
| `case-028` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.2654 | -0.08651 | `consistently_below` | なし |
| `case-028` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.01159 | -0.002799 | `crossover_down` | t=43.12 |
| `case-028` | 体感被害指数（`felt_damage`） | 1.455 | 1.332 | -0.1229 | `consistently_below` | なし |
| `case-028` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.007063 | -0.002584 | `crossover_down` | t=38.75 |
| `case-028` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.003069 | +0.0007068 | `consistently_above` | なし |
| `case-028` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 7.842e-05 | -2.33e-05 | `consistently_below` | なし |
| `case-028` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.635 | +0.07197 | `consistently_above` | なし |
| `case-029` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.665e+12 | -3.394e+11 | `consistently_below` | なし |
| `case-029` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.94e+10 | -9.346e+09 | `consistently_below` | なし |
| `case-029` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.317e+11 | -1.289e+09 | `consistently_below` | なし |
| `case-029` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.243e+10 | -1.229e+08 | `consistently_below` | なし |
| `case-029` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.115e+09 | -2.535e+07 | `consistently_below` | なし |
| `case-029` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.681 | -0.272 | `crossover_down` | t=47.62 |
| `case-029` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5704 | +0.05102 | `consistently_above` | なし |
| `case-029` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9755 | +0.1023 | `consistently_above` | なし |
| `case-029` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.141 | +0.7543 | `crossover_up` | t=37.25 |
| `case-029` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5374 | +0.1855 | `consistently_above` | なし |
| `case-029` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02458 | +0.0102 | `consistently_above` | なし |
| `case-029` | 体感被害指数（`felt_damage`） | 1.455 | 1.207 | -0.2473 | `consistently_below` | なし |
| `case-029` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01746 | +0.00781 | `consistently_above` | なし |
| `case-029` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002783 | +0.0004199 | `consistently_above` | なし |
| `case-029` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.001368 | +0.001266 | `consistently_above` | なし |
| `case-029` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.213 | -0.3503 | `consistently_below` | なし |
| `case-030` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.669e+12 | -3.354e+11 | `consistently_below` | なし |
| `case-030` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.95e+10 | -9.25e+09 | `consistently_below` | なし |
| `case-030` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.953e+10 | -4.343e+10 | `consistently_below` | なし |
| `case-030` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.434e+09 | -4.115e+09 | `consistently_below` | なし |
| `case-030` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.291e+09 | -8.49e+08 | `consistently_below` | なし |
| `case-030` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.496 | -0.4569 | `multi_crossover` | t=38, t=41.88 |
| `case-030` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5585 | +0.03906 | `consistently_above` | なし |
| `case-030` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9728 | +0.09957 | `consistently_above` | なし |
| `case-030` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.123 | +0.7366 | `crossover_up` | t=37.25 |
| `case-030` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5359 | +0.1839 | `consistently_above` | なし |
| `case-030` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02482 | +0.01043 | `consistently_above` | なし |
| `case-030` | 体感被害指数（`felt_damage`） | 1.455 | 1.12 | -0.3343 | `consistently_below` | なし |
| `case-030` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01786 | +0.008211 | `consistently_above` | なし |
| `case-030` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002582 | +0.0002195 | `consistently_above` | なし |
| `case-030` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.00135 | +0.001249 | `consistently_above` | なし |
| `case-030` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.182 | -0.3805 | `consistently_below` | なし |
| `case-031` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 2.141e+12 | +1.369e+11 | `multi_crossover` | t=36.5, t=41.12 |
| `case-031` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 3.296e+10 | +4.216e+09 | `multi_crossover` | t=36.12, t=39.88 |
| `case-031` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.337e+11 | +7.009e+08 | `crossover_up` | t=42.88 |
| `case-031` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.261e+10 | +6.545e+07 | `multi_crossover` | t=35.38, t=41 |
| `case-031` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.153e+09 | +1.35e+07 | `multi_crossover` | t=35.5, t=41 |
| `case-031` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 3.051 | +0.09808 | `multi_crossover` | t=36.5, t=40.62, t=53.88 |
| `case-031` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.59 | +0.07057 | `consistently_above` | なし |
| `case-031` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.7867 | -0.08652 | `crossover_down` | t=41.38 |
| `case-031` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 0.2944 | -0.09245 | `consistently_below` | なし |
| `case-031` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.2799 | -0.07207 | `crossover_down` | t=38.62 |
| `case-031` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.01231 | -0.002073 | `crossover_down` | t=46 |
| `case-031` | 体感被害指数（`felt_damage`） | 1.455 | 1.38 | -0.07478 | `consistently_below` | なし |
| `case-031` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.007221 | -0.002426 | `multi_crossover` | t=35.38, t=39.75 |
| `case-031` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.003182 | +0.000819 | `consistently_above` | なし |
| `case-031` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0005135 | +0.0004117 | `consistently_above` | なし |
| `case-031` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.571 | +0.007983 | `crossover_up` | t=73.12 |
| `case-032` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 2.15e+12 | +1.458e+11 | `multi_crossover` | t=36.5, t=40.88 |
| `case-032` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 3.297e+10 | +4.225e+09 | `multi_crossover` | t=36.12, t=39.62 |
| `case-032` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.002e+11 | -3.274e+10 | `consistently_below` | なし |
| `case-032` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 9.428e+09 | -3.122e+09 | `consistently_below` | なし |
| `case-032` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.496e+09 | -6.44e+08 | `consistently_below` | なし |
| `case-032` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.909 | -0.04409 | `consistently_below` | なし |
| `case-032` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5827 | +0.06331 | `consistently_above` | なし |
| `case-032` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.7836 | -0.08956 | `crossover_down` | t=41 |
| `case-032` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 0.2947 | -0.09211 | `consistently_below` | なし |
| `case-032` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.2804 | -0.0715 | `crossover_down` | t=38.5 |
| `case-032` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.01236 | -0.00202 | `crossover_down` | t=47.5 |
| `case-032` | 体感被害指数（`felt_damage`） | 1.455 | 1.314 | -0.1402 | `consistently_below` | なし |
| `case-032` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.007561 | -0.002085 | `crossover_down` | t=41.5 |
| `case-032` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.003029 | +0.0006666 | `consistently_above` | なし |
| `case-032` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0005126 | +0.0004109 | `consistently_above` | なし |
| `case-032` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.547 | -0.01539 | `consistently_below` | なし |
| `case-033` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.574e+12 | -4.301e+11 | `consistently_below` | なし |
| `case-033` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.755e+10 | -1.12e+10 | `consistently_below` | なし |
| `case-033` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.642e+09 | `consistently_below` | なし |
| `case-033` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.553e+08 | `consistently_below` | なし |
| `case-033` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.204e+07 | `consistently_below` | なし |
| `case-033` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.598 | -0.3553 | `crossover_down` | t=46.38 |
| `case-033` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5654 | +0.04596 | `consistently_above` | なし |
| `case-033` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9961 | +0.1228 | `consistently_above` | なし |
| `case-033` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.228 | +1.842 | `crossover_up` | t=35.62 |
| `case-033` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5585 | +0.2066 | `consistently_above` | なし |
| `case-033` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02754 | +0.01316 | `consistently_above` | なし |
| `case-033` | 体感被害指数（`felt_damage`） | 1.455 | 1.168 | -0.2866 | `multi_crossover` | t=36.25, t=41.88 |
| `case-033` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01907 | +0.00942 | `consistently_above` | なし |
| `case-033` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002692 | +0.0003296 | `consistently_above` | なし |
| `case-033` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004047 | +0.000303 | `consistently_above` | なし |
| `case-033` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.274 | -0.2887 | `crossover_down` | t=36.25 |
| `case-034` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.575e+12 | -4.292e+11 | `consistently_below` | なし |
| `case-034` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.757e+10 | -1.117e+10 | `consistently_below` | なし |
| `case-034` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.682e+10 | -4.614e+10 | `consistently_below` | なし |
| `case-034` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.189e+09 | -4.36e+09 | `consistently_below` | なし |
| `case-034` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.24e+09 | -8.996e+08 | `consistently_below` | なし |
| `case-034` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.4 | -0.5537 | `multi_crossover` | t=35.38, t=42.75 |
| `case-034` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5518 | +0.03236 | `consistently_above` | なし |
| `case-034` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9959 | +0.1226 | `consistently_above` | なし |
| `case-034` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.226 | +1.839 | `crossover_up` | t=35.62 |
| `case-034` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5579 | +0.2059 | `consistently_above` | なし |
| `case-034` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.0279 | +0.01352 | `consistently_above` | なし |
| `case-034` | 体感被害指数（`felt_damage`） | 1.455 | 1.074 | -0.3806 | `multi_crossover` | t=37.12, t=39.25 |
| `case-034` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01956 | +0.009917 | `consistently_above` | なし |
| `case-034` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002477 | +0.0001139 | `consistently_above` | なし |
| `case-034` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004049 | +0.0003032 | `consistently_above` | なし |
| `case-034` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.24 | -0.3232 | `crossover_down` | t=36.25 |
| `case-035` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.729e+12 | -2.749e+11 | `consistently_below` | なし |
| `case-035` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.234e+10 | -6.401e+09 | `consistently_below` | なし |
| `case-035` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.314e+11 | -1.59e+09 | `consistently_below` | なし |
| `case-035` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.24e+10 | -1.503e+08 | `consistently_below` | なし |
| `case-035` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.109e+09 | -3.101e+07 | `consistently_below` | なし |
| `case-035` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.729 | -0.2237 | `crossover_down` | t=46.12 |
| `case-035` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.573 | +0.05361 | `consistently_above` | なし |
| `case-035` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9914 | +0.1182 | `consistently_above` | なし |
| `case-035` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.935 | +1.548 | `crossover_up` | t=35.5 |
| `case-035` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4103 | +0.05841 | `consistently_above` | なし |
| `case-035` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02186 | +0.007473 | `consistently_above` | なし |
| `case-035` | 体感被害指数（`felt_damage`） | 1.455 | 1.23 | -0.2242 | `multi_crossover` | t=36.88, t=41.25 |
| `case-035` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.014 | +0.004355 | `consistently_above` | なし |
| `case-035` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002835 | +0.0004726 | `consistently_above` | なし |
| `case-035` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004475 | +0.0003458 | `consistently_above` | なし |
| `case-035` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.378 | -0.1852 | `crossover_down` | t=36.75 |
| `case-036` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.727e+12 | -2.776e+11 | `consistently_below` | なし |
| `case-036` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.225e+10 | -6.499e+09 | `consistently_below` | なし |
| `case-036` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.709e+10 | -4.587e+10 | `consistently_below` | なし |
| `case-036` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.214e+09 | -4.335e+09 | `consistently_below` | なし |
| `case-036` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.246e+09 | -8.944e+08 | `consistently_below` | なし |
| `case-036` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.529 | -0.424 | `multi_crossover` | t=35.5, t=42.25 |
| `case-036` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5603 | +0.04092 | `consistently_above` | なし |
| `case-036` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9911 | +0.1179 | `consistently_above` | なし |
| `case-036` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.941 | +1.554 | `crossover_up` | t=35.5 |
| `case-036` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4134 | +0.06151 | `consistently_above` | なし |
| `case-036` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02233 | +0.007949 | `consistently_above` | なし |
| `case-036` | 体感被害指数（`felt_damage`） | 1.455 | 1.136 | -0.3182 | `consistently_below` | なし |
| `case-036` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01462 | +0.004969 | `consistently_above` | なし |
| `case-036` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002619 | +0.0002559 | `consistently_above` | なし |
| `case-036` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.000447 | +0.0003453 | `consistently_above` | なし |
| `case-036` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.34 | -0.2228 | `crossover_down` | t=36.62 |
| `case-037` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.574e+12 | -4.301e+11 | `consistently_below` | なし |
| `case-037` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.755e+10 | -1.12e+10 | `consistently_below` | なし |
| `case-037` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.642e+09 | `consistently_below` | なし |
| `case-037` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.553e+08 | `consistently_below` | なし |
| `case-037` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.204e+07 | `consistently_below` | なし |
| `case-037` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.598 | -0.3553 | `crossover_down` | t=46.38 |
| `case-037` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5654 | +0.04596 | `consistently_above` | なし |
| `case-037` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9961 | +0.1228 | `consistently_above` | なし |
| `case-037` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.228 | +1.842 | `crossover_up` | t=35.75 |
| `case-037` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5585 | +0.2066 | `consistently_above` | なし |
| `case-037` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02754 | +0.01316 | `consistently_above` | なし |
| `case-037` | 体感被害指数（`felt_damage`） | 1.455 | 1.168 | -0.2866 | `multi_crossover` | t=36.25, t=41.88 |
| `case-037` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01907 | +0.00942 | `consistently_above` | なし |
| `case-037` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002692 | +0.0003295 | `consistently_above` | なし |
| `case-037` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002529 | +0.002428 | `consistently_above` | なし |
| `case-037` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.079 | -0.4839 | `consistently_below` | なし |
| `case-038` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.575e+12 | -4.292e+11 | `consistently_below` | なし |
| `case-038` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.757e+10 | -1.117e+10 | `consistently_below` | なし |
| `case-038` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.682e+10 | -4.614e+10 | `consistently_below` | なし |
| `case-038` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.189e+09 | -4.36e+09 | `consistently_below` | なし |
| `case-038` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.24e+09 | -8.996e+08 | `consistently_below` | なし |
| `case-038` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.399 | -0.5537 | `multi_crossover` | t=35.38, t=42.75 |
| `case-038` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5518 | +0.03236 | `consistently_above` | なし |
| `case-038` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9959 | +0.1226 | `consistently_above` | なし |
| `case-038` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.226 | +1.839 | `crossover_up` | t=35.75 |
| `case-038` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5579 | +0.2059 | `consistently_above` | なし |
| `case-038` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02791 | +0.01352 | `consistently_above` | なし |
| `case-038` | 体感被害指数（`felt_damage`） | 1.455 | 1.074 | -0.3806 | `multi_crossover` | t=37.12, t=39.25 |
| `case-038` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01956 | +0.009917 | `consistently_above` | なし |
| `case-038` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002476 | +0.0001138 | `consistently_above` | なし |
| `case-038` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002531 | +0.002429 | `consistently_above` | なし |
| `case-038` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.043 | -0.52 | `consistently_below` | なし |
| `case-039` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.729e+12 | -2.751e+11 | `consistently_below` | なし |
| `case-039` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.234e+10 | -6.401e+09 | `consistently_below` | なし |
| `case-039` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.314e+11 | -1.59e+09 | `consistently_below` | なし |
| `case-039` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.24e+10 | -1.503e+08 | `consistently_below` | なし |
| `case-039` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.109e+09 | -3.101e+07 | `consistently_below` | なし |
| `case-039` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.729 | -0.2239 | `crossover_down` | t=46.12 |
| `case-039` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.573 | +0.0536 | `consistently_above` | なし |
| `case-039` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9914 | +0.1182 | `consistently_above` | なし |
| `case-039` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.935 | +1.548 | `crossover_up` | t=35.62 |
| `case-039` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4103 | +0.05841 | `consistently_above` | なし |
| `case-039` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02186 | +0.007479 | `consistently_above` | なし |
| `case-039` | 体感被害指数（`felt_damage`） | 1.455 | 1.23 | -0.2243 | `multi_crossover` | t=36.88, t=41.25 |
| `case-039` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.014 | +0.004355 | `consistently_above` | なし |
| `case-039` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002835 | +0.0004724 | `consistently_above` | なし |
| `case-039` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002797 | +0.002695 | `consistently_above` | なし |
| `case-039` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.13 | -0.433 | `consistently_below` | なし |
| `case-040` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.726e+12 | -2.778e+11 | `consistently_below` | なし |
| `case-040` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.225e+10 | -6.499e+09 | `consistently_below` | なし |
| `case-040` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.709e+10 | -4.587e+10 | `consistently_below` | なし |
| `case-040` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.214e+09 | -4.335e+09 | `consistently_below` | なし |
| `case-040` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.246e+09 | -8.944e+08 | `consistently_below` | なし |
| `case-040` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.529 | -0.4242 | `multi_crossover` | t=35.5, t=42.25 |
| `case-040` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5603 | +0.04091 | `consistently_above` | なし |
| `case-040` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9911 | +0.1179 | `consistently_above` | なし |
| `case-040` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 1.941 | +1.554 | `crossover_up` | t=35.62 |
| `case-040` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4134 | +0.06152 | `consistently_above` | なし |
| `case-040` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02234 | +0.007955 | `consistently_above` | なし |
| `case-040` | 体感被害指数（`felt_damage`） | 1.455 | 1.136 | -0.3183 | `consistently_below` | なし |
| `case-040` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01462 | +0.004969 | `consistently_above` | なし |
| `case-040` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002618 | +0.0002557 | `consistently_above` | なし |
| `case-040` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002794 | +0.002692 | `consistently_above` | なし |
| `case-040` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.091 | -0.4719 | `consistently_below` | なし |
| `case-041` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.562e+12 | -4.421e+11 | `consistently_below` | なし |
| `case-041` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.738e+10 | -1.136e+10 | `consistently_below` | なし |
| `case-041` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.663e+09 | `consistently_below` | なし |
| `case-041` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.573e+08 | `consistently_below` | なし |
| `case-041` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.245e+07 | `consistently_below` | なし |
| `case-041` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.586 | -0.3669 | `crossover_down` | t=46.12 |
| `case-041` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5646 | +0.04524 | `consistently_above` | なし |
| `case-041` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9982 | +0.125 | `consistently_above` | なし |
| `case-041` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.35 | +1.963 | `crossover_up` | t=35.38 |
| `case-041` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5605 | +0.2086 | `consistently_above` | なし |
| `case-041` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02789 | +0.0135 | `consistently_above` | なし |
| `case-041` | 体感被害指数（`felt_damage`） | 1.455 | 1.162 | -0.2921 | `multi_crossover` | t=35.62, t=42 |
| `case-041` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01919 | +0.009546 | `consistently_above` | なし |
| `case-041` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.00268 | +0.000317 | `consistently_above` | なし |
| `case-041` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0004266 | +0.0003248 | `consistently_above` | なし |
| `case-041` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.268 | -0.2951 | `crossover_down` | t=36.25 |
| `case-042` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.563e+12 | -4.413e+11 | `consistently_below` | なし |
| `case-042` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.74e+10 | -1.134e+10 | `consistently_below` | なし |
| `case-042` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.63e+10 | -4.666e+10 | `consistently_below` | なし |
| `case-042` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.14e+09 | -4.409e+09 | `consistently_below` | なし |
| `case-042` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.23e+09 | -9.097e+08 | `consistently_below` | なし |
| `case-042` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.386 | -0.5676 | `crossover_down` | t=42.75 |
| `case-042` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5508 | +0.03136 | `consistently_above` | なし |
| `case-042` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9982 | +0.125 | `consistently_above` | なし |
| `case-042` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.349 | +1.962 | `crossover_up` | t=35.38 |
| `case-042` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5598 | +0.2079 | `consistently_above` | なし |
| `case-042` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02826 | +0.01387 | `consistently_above` | なし |
| `case-042` | 体感被害指数（`felt_damage`） | 1.455 | 1.067 | -0.3873 | `multi_crossover` | t=36, t=39.88 |
| `case-042` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.0197 | +0.01005 | `consistently_above` | なし |
| `case-042` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002461 | +9.865e-05 | `consistently_above` | なし |
| `case-042` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.000427 | +0.0003253 | `consistently_above` | なし |
| `case-042` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.232 | -0.3303 | `crossover_down` | t=36.25 |
| `case-043` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.71e+12 | -2.946e+11 | `consistently_below` | なし |
| `case-043` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.2e+10 | -6.746e+09 | `consistently_below` | なし |
| `case-043` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.654e+09 | `consistently_below` | なし |
| `case-043` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.564e+08 | `consistently_below` | なし |
| `case-043` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.227e+07 | `consistently_below` | なし |
| `case-043` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.712 | -0.2411 | `crossover_down` | t=45.75 |
| `case-043` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.572 | +0.05257 | `consistently_above` | なし |
| `case-043` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9971 | +0.1239 | `consistently_above` | なし |
| `case-043` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.286 | +1.899 | `crossover_up` | t=35.38 |
| `case-043` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4144 | +0.06247 | `consistently_above` | なし |
| `case-043` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.0224 | +0.008017 | `consistently_above` | なし |
| `case-043` | 体感被害指数（`felt_damage`） | 1.455 | 1.222 | -0.2323 | `multi_crossover` | t=35.75, t=41.5 |
| `case-043` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01425 | +0.004608 | `consistently_above` | なし |
| `case-043` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002816 | +0.0004538 | `consistently_above` | なし |
| `case-043` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0005254 | +0.0004237 | `consistently_above` | なし |
| `case-043` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.359 | -0.2041 | `crossover_down` | t=37.25 |
| `case-044` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.707e+12 | -2.974e+11 | `consistently_below` | なし |
| `case-044` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.19e+10 | -6.848e+09 | `consistently_below` | なし |
| `case-044` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.636e+10 | -4.66e+10 | `consistently_below` | なし |
| `case-044` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.146e+09 | -4.403e+09 | `consistently_below` | なし |
| `case-044` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.231e+09 | -9.085e+08 | `consistently_below` | なし |
| `case-044` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.509 | -0.4446 | `crossover_down` | t=42.38 |
| `case-044` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5589 | +0.03952 | `consistently_above` | なし |
| `case-044` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9971 | +0.1238 | `consistently_above` | なし |
| `case-044` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.287 | +1.901 | `crossover_up` | t=35.38 |
| `case-044` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4176 | +0.06569 | `consistently_above` | なし |
| `case-044` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02289 | +0.008509 | `consistently_above` | なし |
| `case-044` | 体感被害指数（`felt_damage`） | 1.455 | 1.127 | -0.3279 | `multi_crossover` | t=36.25, t=39.5 |
| `case-044` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01488 | +0.005237 | `consistently_above` | なし |
| `case-044` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002596 | +0.0002336 | `consistently_above` | なし |
| `case-044` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.0005233 | +0.0004216 | `consistently_above` | なし |
| `case-044` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.32 | -0.2427 | `multi_crossover` | t=36.62, t=37, t=37.12 |
| `case-045` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.562e+12 | -4.421e+11 | `consistently_below` | なし |
| `case-045` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.738e+10 | -1.136e+10 | `consistently_below` | なし |
| `case-045` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.663e+09 | `consistently_below` | なし |
| `case-045` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.573e+08 | `consistently_below` | なし |
| `case-045` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.245e+07 | `consistently_below` | なし |
| `case-045` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.586 | -0.3669 | `crossover_down` | t=46.12 |
| `case-045` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5646 | +0.04524 | `consistently_above` | なし |
| `case-045` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9982 | +0.125 | `consistently_above` | なし |
| `case-045` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.35 | +1.963 | `crossover_up` | t=35.5 |
| `case-045` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5605 | +0.2086 | `consistently_above` | なし |
| `case-045` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02789 | +0.0135 | `consistently_above` | なし |
| `case-045` | 体感被害指数（`felt_damage`） | 1.455 | 1.162 | -0.2921 | `multi_crossover` | t=35.62, t=42 |
| `case-045` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01919 | +0.009546 | `consistently_above` | なし |
| `case-045` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.00268 | +0.0003169 | `consistently_above` | なし |
| `case-045` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002666 | +0.002564 | `consistently_above` | なし |
| `case-045` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.064 | -0.4988 | `crossover_down` | t=35.5 |
| `case-046` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.563e+12 | -4.413e+11 | `consistently_below` | なし |
| `case-046` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 1.74e+10 | -1.134e+10 | `consistently_below` | なし |
| `case-046` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.63e+10 | -4.666e+10 | `consistently_below` | なし |
| `case-046` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.14e+09 | -4.409e+09 | `consistently_below` | なし |
| `case-046` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.23e+09 | -9.097e+08 | `consistently_below` | なし |
| `case-046` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.386 | -0.5676 | `crossover_down` | t=42.75 |
| `case-046` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5508 | +0.03136 | `consistently_above` | なし |
| `case-046` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9982 | +0.125 | `consistently_above` | なし |
| `case-046` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.349 | +1.962 | `crossover_up` | t=35.5 |
| `case-046` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.5598 | +0.2079 | `consistently_above` | なし |
| `case-046` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.02826 | +0.01388 | `consistently_above` | なし |
| `case-046` | 体感被害指数（`felt_damage`） | 1.455 | 1.067 | -0.3873 | `multi_crossover` | t=36, t=39.88 |
| `case-046` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.0197 | +0.01005 | `consistently_above` | なし |
| `case-046` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002461 | +9.862e-05 | `consistently_above` | なし |
| `case-046` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.002669 | +0.002567 | `consistently_above` | なし |
| `case-046` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.027 | -0.5356 | `crossover_down` | t=35.5 |
| `case-047` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.71e+12 | -2.947e+11 | `consistently_below` | なし |
| `case-047` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.2e+10 | -6.746e+09 | `consistently_below` | なし |
| `case-047` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 1.313e+11 | -1.654e+09 | `consistently_below` | なし |
| `case-047` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 1.239e+10 | -1.564e+08 | `consistently_below` | なし |
| `case-047` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 4.108e+09 | -3.227e+07 | `consistently_below` | なし |
| `case-047` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.712 | -0.2411 | `crossover_down` | t=45.75 |
| `case-047` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.572 | +0.05257 | `consistently_above` | なし |
| `case-047` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9971 | +0.1239 | `consistently_above` | なし |
| `case-047` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.286 | +1.899 | `crossover_up` | t=35.38 |
| `case-047` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4144 | +0.06247 | `consistently_above` | なし |
| `case-047` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.0224 | +0.008019 | `consistently_above` | なし |
| `case-047` | 体感被害指数（`felt_damage`） | 1.455 | 1.222 | -0.2323 | `multi_crossover` | t=35.75, t=41.5 |
| `case-047` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01425 | +0.004608 | `consistently_above` | なし |
| `case-047` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002816 | +0.0004538 | `consistently_above` | なし |
| `case-047` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.003284 | +0.003182 | `consistently_above` | なし |
| `case-047` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.078 | -0.485 | `crossover_down` | t=35.62 |
| `case-048` | 大気中過剰CO2量（`excess_carbon`） | 2.004e+12 | 1.707e+12 | -2.975e+11 | `consistently_below` | なし |
| `case-048` | 年間CO2排出量（`co2_emissions`） | 2.875e+10 | 2.19e+10 | -6.848e+09 | `consistently_below` | なし |
| `case-048` | 大気中過剰CH4量(CO2e)（`excess_methane_co2e`） | 1.33e+11 | 8.636e+10 | -4.66e+10 | `consistently_below` | なし |
| `case-048` | 年間CH4排出量(CO2e)（`methane_emissions`） | 1.255e+10 | 8.146e+09 | -4.403e+09 | `consistently_below` | なし |
| `case-048` | 年間N2O排出量(CO2e)（`n2o_emissions`） | 4.14e+09 | 3.231e+09 | -9.085e+08 | `consistently_below` | なし |
| `case-048` | 表層気温上昇(℃相当)（`warming_anomaly`） | 2.953 | 2.509 | -0.4446 | `crossover_down` | t=42.38 |
| `case-048` | 適応防災ストック（`adaptation_shield`） | 0.5194 | 0.5589 | +0.03952 | `consistently_above` | なし |
| `case-048` | 国際協調(CO2価格カバー率)（`nation_coop`） | 0.8732 | 0.9971 | +0.1238 | `consistently_above` | なし |
| `case-048` | カバー対象炭素価格(1.0=$100/t)（`carbon_price_norm`） | 0.3868 | 2.287 | +1.901 | `crossover_up` | t=35.38 |
| `case-048` | 企業グリーン転換シェア（`firm_green`） | 0.3519 | 0.4176 | +0.06569 | `consistently_above` | なし |
| `case-048` | 累積政策費用ストック(75年正規化)（`cum_policy_cost_norm`） | 0.01438 | 0.0229 | +0.008511 | `consistently_above` | なし |
| `case-048` | 体感被害指数（`felt_damage`） | 1.455 | 1.127 | -0.3279 | `multi_crossover` | t=36.25, t=39.5 |
| `case-048` | 緩和実施費用(GDP比)（`mitigation_cost_gdp_share`） | 0.009647 | 0.01488 | +0.005237 | `consistently_above` | なし |
| `case-048` | 適応投資額(GDP比)（`adaptation_spend_gdp_share`） | 0.002363 | 0.002596 | +0.0002335 | `consistently_above` | なし |
| `case-048` | 途上国資金移転(GDP比)（`climate_transfer_gdp_share`） | 0.0001017 | 0.003271 | +0.003169 | `consistently_above` | なし |
| `case-048` | 南北負担格差指数（`inequity_burden_index`） | 1.563 | 1.039 | -0.524 | `crossover_down` | t=35.5 |
