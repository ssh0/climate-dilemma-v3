# データ来歴台帳（v3.0 拡張版｜9一次年次系列 + マクロGDP）

- 取得日時（UTC）: `2026-12-28T06:02:10.892717+00:00` / スクリプト: [`prepare_data_v3.py`](../prepare_data_v3.py)
- 対象期間: **1990–2024年・年次35点**（全9系列＋世界銀行実質GDPに欠測なし）。
- 区分厳守: 実測データ（`observed_*.csv`）と、文献アンカー・仮定値（費用・公平性重み・UNEP/IEA見通し）を完全に分離。

## 1. 一次データソース（SHA256記録）

| キー | ファイル | 由来 | SHA256（先頭12桁） |
| --- | --- | --- | --- |
| `noaa_gml_co2` | `co2_annmean_gl.txt` | v2.0キャッシュ複製 | `6ac1e59e2507` |
| `gcb_2025` | `global-carbon-budget-2025-global-carbon-budget.csv` | v2.0キャッシュ複製 | `f6560f6d9ac5` |
| `hadcrut5` | `hadcrut5_global_annual.csv` | v2.0キャッシュ複製 | `a1441ab5aef8` |
| `gistemp_v4` | `gistemp_v4_glb.csv` | v2.0キャッシュ複製 | `013cf13e48b7` |
| `rff_carbon_pricing` | `owid_carbon_price_vs_share.csv` | v2.0キャッシュ複製 | `fddb9731f3d9` |
| `rff_carbon_pricing_meta` | `rff_carbon_pricing_meta` | v2.0キャッシュ複製 | `78d6cc26e0e6` |
| `owid_energy_ember` | `owid_energy_world_subset.csv` | v2.0キャッシュ複製 | `7841c019e4fb` |
| `noaa_gml_ch4` | `ch4_annmean_gl.txt` | v3.0新規取得 | `11742cda0d5f` |
| `owid_ch4_emissions` | `owid_methane_emissions.csv` | v3.0新規取得 | `5883255ad4e8` |
| `owid_n2o_emissions` | `owid_n2o_emissions.csv` | v3.0新規取得 | `8a177e6a042e` |
| `wb_gdp_const2015` | `wb_gdp_ny_gdp_mktp_kd.json` | v3.0新規取得 | `21f7220ef0e5` |
| `owid_co2_ghg` | `owid_co2_income_subset.csv` | v3.0新規取得 | `f659db45a92b` |

## 2. 新規追加5項目の主要実測スナップショット

- **NOAA GML CH₄（濃度）**: 1990年 `1714.43 ppb`（過剰 `76.14 GtCO₂e`）→ 2024年 `1929.47 ppb`（過剰 `92.64 GtCO₂e`）。換算: `(ppb - 722.0) × 2.75 Mt/ppb × 27.9 GWP100 / 1000 = 0.076725 GtCO₂e/ppb`。
- **OWID CH₄ / N₂O 排出（GWP100 CO₂e）**: CH₄ `7.32 → 9.50 GtCO₂e/年`、N₂O `2.27 → 2.94 GtCO₂e/年`。
- **RFF 炭素価格水準（2025 USD/tCO₂）**: 1990年 `$1.13` → 2015年 `$9.51` → 2024年 **`$23.07`**（カバー率 `0.2914`、世界平均実効価格換算 **`$6.72/tCO₂`**）。
- **世界銀行実質GDP（2015年不変USD, `NY.GDP.MKTP.KD`）**: 世界全体 `36.05T` → `97.01T`、グローバルサウス（LMY）比率 **`18.6% → 38.4%`**。
- **累積CO₂の歴史的責任（OWID, LULUCF含む）**: 高所得国（HIC）の累積排出シェアは 1990年 `64.5%`（人口 `19.3%`）→ 2023年 **`55.0%`**（人口 `15.6%`）。

## 3. 文献アンカー・仮定（観測ではない項目）

| ID | 出典 | 内容 | 区分 |
| --- | --- | --- | --- |
| `ipcc_ar6_wg3_mitigation_cost` | IPCC AR6 WG3 (2022) Ch.3 / SPM | 1.3%–3.0% of World GDP in 2050 under C1/C3 deep mitigation (~0.1–0.2% in 2024) | `literature_anchor_assumption` |
| `cpi_unep_adaptation_finance_2024` | UNEP Adaptation Gap Report 2024 / Climate Policy Initiative (CPI) | ~$80–90B/yr global tracked adaptation finance (~0.09% of 2024 World GDP; needs estimated ~$215–387B/yr for developing countries alone) | `literature_anchor_assumption` |
| `north_south_damage_and_cbam_incidence` | Literature stylized assumption (e.g., Burke et al. / UNCTAD CBAM exposure assessments) | south_mitig_share=0.45, south_adapt_need_share=0.72, south_damage_mult=1.35, north_damage_mult=0.70, inequity_threshold=1.5 | `stylized_equity_assumption` |
| `unep_iea_policy_anchors` | IEA WEO-2024 STEPS / UNEP EGR 2024 | E_CO2(2030)=41 Gt, E_CO2(2050)=34 Gt, H(2100)=2.85 degC | `synthetic_regularization_assumption` |
