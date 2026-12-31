"""Build compact 10-stock v3.2 XMILE drafts (<=128 scalar vars, Ruleset v3, flat IFs) from calibrated_params_v3.json.

Upgrades v3.1 with:
  - Joos (2013) 2-pool carbon cycle: `perm_carbon` + `fast_carbon` (Aux `excess_carbon`)
  - Geoffroy (2013) 2-box ocean thermal inertia: `warming_anomaly` + `deep_ocean_warming`
  - IPCC AR6 WG1 net aerosol cooling & CEDS clean-air desulfurization unmasking

Generates:
  - climate_v3               (dt=0.125, 48-case 5-lever factorial + bal1/bal2 10-stock slices)
  - climate_v3_fine          (dt=0.0625, 48-case factorial)
  - climate_v3_zero_ghg      (dt=0.125, zero_ghg_test=1, grid={})
  - climate_v3_zero_co2_only (dt=0.125, zero_co2_only_test=1, grid={})
"""
from __future__ import annotations

import json
from pathlib import Path
import simlin

import model_spec_v3 as ms

BASE = Path(__file__).resolve().parent
WS = BASE / "sd_workspace"
G = ms.G


def doc(ja: str, en: str) -> str:
    return f"@label ja {ja}\n@label en {en}"


def s2(z: str) -> str:
    return f"IF {z} >= 0 THEN 1 - 1 / (2 * (1 + {z} + {z} * {z})) ELSE 1 / (2 * (1 - {z} + {z} * {z}))"


def r(val: float) -> str:
    return repr(float(val))


def build_model(path: Path, dt: float, name: str, p: dict[str, float],
                zero_ghg: float = 0.0, zero_co2_only: float = 0.0) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    zero_co2_sw = max(zero_ghg, zero_co2_only)
    apC = r(p["a_perm_C"])
    amC = r(1.0 - p["a_perm_C"])
    oex = r(p["ocean_exch"])
    waer = r(p["aer_forcing_w"])
    cp0 = p["C0"] * p["c_perm0_frac"]
    cf0 = p["C0"] * (1.0 - p["c_perm0_frac"])
    ces = r(p["china_ets_share"])
    hc = r(p["hist_cbam"]); ha = r(p["hist_adapt"]); hcr = r(p["hist_crowd"])
    hch4 = r(p["hist_ch4_push"]); htr = r(p["hist_transfer"])
    cbl = r(p["cbam_leak_on"]); cbc = r(p["cbam_club_on"]); cblk = r(p["cbam_bite_link"])
    cbite = r(p["china_ets_price_bite"])
    cpo = r(p["crowd_payoff_on"]); cbo = r(p["crowd_budget_on"]); efo = r(p["equity_feedback_on"])
    g0 = r(p["gdp_1990"]); gs = r(p["gdp_span"]); sg0 = r(p["s_gdp_1990"]); sgs = r(p["s_gdp_span"])
    ppio = r(p["p_pioneer_norm"]); pnic = r(p["p_niche_scale"]); pent = r(p["p_entrant_norm"]); pdg = r(p["p_dilute_gain"])
    pfloor = r(p["price_floor_norm"]); pspan = r(p["p_max_norm"] - p["price_floor_norm"])

    cbam_leak_expr = f"({hc} + {cbl} * (cbam_eff - {hc}))"
    cbam_club_expr = f"({hc} + {cbc} * (cbam_eff - {hc}))"
    p_broad_expr = f"({pfloor} + {pspan} * ({s2('price_scaled')}))"
    rev_gdp_expr = "(gt_price_to_tusd * co2_emissions * effective_carbon_price_norm / world_gdp_tusd)"

    with simlin.Project.new(name=name, sim_stop=110, dt=dt, time_units="Year") as project:
        project.set_sim_specs(sim_method="rk4")
        model = project.get_model()
        with model.edit() as (_, patch):
            S = simlin.Stock
            patch.upsert(S("perm_carbon", r(cp0 * G), inflows=("perm_carbon_inflow",), outflows=("perm_carbon_outflow",),
                           units="TonneCO2", documentation=doc("長期残留CO2プール", "Permanent CO2 pool")))
            patch.upsert(S("fast_carbon", r(cf0 * G), inflows=("fast_carbon_inflow",), outflows=("fast_carbon_outflow",),
                           units="TonneCO2", documentation=doc("短期循環CO2プール", "Fast CO2 pool")))
            patch.upsert(S("excess_methane_co2e", r(p["M0"] * G), inflows=("methane_emissions",), outflows=("methane_decay",),
                           units="TonneCO2e", documentation=doc("大気中過剰CH4量(CO2e)", "Excess CH4 (CO2e)")))
            patch.upsert(S("warming_anomaly", r(p["H0"]), inflows=("warming_increase",), outflows=("warming_decay",),
                           units="Dimensionless", documentation=doc("表層気温上昇(℃相当)", "Surface warming anomaly")))
            patch.upsert(S("deep_ocean_warming", r(p["Hd0"]), inflows=("deep_ocean_inflow",), outflows=("deep_ocean_outflow",),
                           units="Dimensionless", documentation=doc("深層海洋水温上昇(℃相当)", "Deep ocean warming")))
            patch.upsert(S("adaptation_shield", r(p["A0"]), inflows=("adaptation_build",), outflows=("adaptation_depreciation",),
                           units="Dimensionless", documentation=doc("適応防災ストック", "Adaptation shield")))
            patch.upsert(S("nation_coop", r(p["xN0"]), inflows=("nation_join_flow",), outflows=("nation_defect_flow",),
                           units="Dimensionless", documentation=doc("国際協調(CO2価格カバー率)", "Nation coop")))
            patch.upsert(S("carbon_price_norm", r(p["P0"]), inflows=("price_increase_flow",), outflows=("price_decay_flow",),
                           units="Dimensionless", documentation=doc("カバー対象炭素価格(1.0=$100/t)", "Carbon price norm")))
            patch.upsert(S("firm_green", r(p["xF0"]), inflows=("firm_adopt_flow",), outflows=("firm_revert_flow",),
                           units="Dimensionless", documentation=doc("企業グリーン転換シェア", "Firm green")))
            patch.upsert(S("cum_policy_cost_norm", r(p["cum_cost0"]), inflows=("cum_cost_inflow",), outflows=(),
                           units="Dimensionless", documentation=doc("累積政策費用ストック(75年正規化)", "Cumulative cost norm")))

            F = simlin.Flow
            flows = [
                ("perm_carbon_inflow", f"{apC} * co2_emissions", "TonneCO2/Year", "長期CO2プール流入", "Perm CO2 inflow"),
                ("perm_carbon_outflow", "perm_carbon / tau_perm_carbon", "TonneCO2/Year", "長期CO2プール減衰", "Perm CO2 outflow"),
                ("fast_carbon_inflow", f"{amC} * co2_emissions", "TonneCO2/Year", "短期CO2プール流入", "Fast CO2 inflow"),
                ("fast_carbon_outflow", "fast_carbon / tau_fast_carbon", "TonneCO2/Year", "短期CO2プール吸収", "Fast CO2 outflow"),
                ("methane_emissions",
                 f"unabated_ch4 * (1 - ch4_abate_frac) * (1 - {r(zero_ghg)} * policy_phase)",
                 "TonneCO2e/Year", "年間CH4排出量(CO2e)", "CH4 emissions"),
                ("methane_decay", "excess_methane_co2e / ch4_lifetime_years",
                 "TonneCO2e/Year", "CH4大気分解量(CO2e)", "CH4 decay"),
                ("warming_increase", f"(equilibrium_warming + {oex} * deep_ocean_warming) / warming_delay_years",
                 "Dimensionless/Year", "表層昇温率", "Surface warming increase"),
                ("warming_decay", f"(1 + {oex}) * warming_anomaly / warming_delay_years",
                 "Dimensionless/Year", "表層放熱・深層輸送率", "Surface warming decay"),
                ("deep_ocean_inflow", "warming_anomaly / deep_ocean_delay_years",
                 "Dimensionless/Year", "深層加熱率", "Deep ocean inflow"),
                ("deep_ocean_outflow", "deep_ocean_warming / deep_ocean_delay_years",
                 "Dimensionless/Year", "深層緩和率", "Deep ocean outflow"),
                ("adaptation_build", "(adaptation_spend_gdp_share / adapt_capital_gdp_scale) * (1 - adaptation_shield)",
                 "Dimensionless/Year", "適応投資整備率", "Adaptation build"),
                ("adaptation_depreciation", "adaptation_shield * (1 + 0.25 * warming_anomaly) / adapt_life_years",
                 "Dimensionless/Year", "適応設備損耗率", "Adaptation depreciation"),
                ("nation_join_flow",
                 "(china_ets_committed + (1 - china_ets_committed) * nation_target_prob) / nation_adjust_years + china_ets_rate * unpriced_pool_ratio",
                 "Dimensionless/Year", "協調参加率", "Nation join"),
                ("nation_defect_flow", "nation_coop / nation_adjust_years",
                 "Dimensionless/Year", "協調離脱率", "Nation defect"),
                ("price_increase_flow", "price_target_norm / price_adjust_years",
                 "Dimensionless/Year", "炭素価格引上率", "Price increase"),
                ("price_decay_flow",
                 f"carbon_price_norm / price_adjust_years + {pdg} * (nation_expand_pos / (nation_adjust_years * (nation_coop + 0.008))) * price_exc_entrant",
                 "Dimensionless/Year", "炭素価格減衰・参入希釈率", "Price decay + dilution"),
                ("firm_adopt_flow", "firm_target_prob / firm_adjust_years",
                 "Dimensionless/Year", "企業転換率", "Firm adopt"),
                ("firm_revert_flow", "firm_green / firm_adjust_years",
                 "Dimensionless/Year", "企業回帰率", "Firm revert"),
                ("cum_cost_inflow", "(mitigation_cost_gdp_share + adaptation_spend_gdp_share) / cost_horizon_years",
                 "Dimensionless/Year", "累積費用増加率", "Cumulative cost inflow"),
            ]
            for item in flows:
                patch.upsert(F(item[0], item[1], units=item[2], documentation=doc(item[3], item[4])))

            consts = [
                # Exposed experiment parameters (8)
                ("cbam_strength", r(p["hist_cbam"]), "Dimensionless", "CBAM強度(2025〜)", "CBAM strength"),
                ("adapt_propensity", r(p["hist_adapt"]), "Dimensionless", "適応偏重(2025〜)", "Adapt propensity"),
                ("crowding_out_weight", r(p["hist_crowd"]), "Dimensionless", "財源競合度(2025〜)", "Crowding out"),
                ("methane_policy_push", r(p["hist_ch4_push"]), "Dimensionless", "メタン専用対策(2025〜)", "CH4 policy push"),
                ("climate_transfer_share", r(p["hist_transfer"]), "Dimensionless", "途上国資金還流率(2025〜)", "Transfer share"),
                ("equity_backlash_w", r(p["equity_backlash_w"]), "Dimensionless", "不公平反発係数", "Equity backlash"),
                ("hard_abate_cost", r(p["macc"]), "Dimensionless", "難削減コスト曲率", "Hard abate cost"),
                ("ecs_co2", r(p["ecs_co2"]), "Dimensionless", "CO2平衡気候感度(℃/倍増)", "CO2 ECS"),
                # Dimensional constants (33)
                ("preindustrial_carbon", r(p["C_PI"] * G), "TonneCO2", "産業革命前CO2量", "Pre-industrial CO2"),
                ("tau_perm_carbon", r(p["tau_perm_C"]), "Year", "長期CO2プール寿命", "Perm CO2 tau"),
                ("tau_fast_carbon", r(p["tau_fast_C"]), "Year", "短期CO2プール寿命", "Fast CO2 tau"),
                ("ch4_lifetime_years", r(p["ch4_lifetime"]), "Year", "CH4大気寿命", "CH4 lifetime"),
                ("ref_ch4_co2e", r(p["ref_ch4_co2e"] * G), "TonneCO2e", "CH4参照過剰量(2024)", "Ref CH4"),
                ("ref_n2o_em", r(p["ref_n2o_em"] * G), "TonneCO2e/Year", "N2O参照排出量(2024)", "Ref N2O"),
                ("ref_co2_1990", r(p["ref_co2_1990"] * G), "TonneCO2/Year", "1990CO2排出基準", "Ref CO2 1990"),
                ("warming_delay_years", r(p["tau_H"]), "Year", "表層海洋熱応答時定数", "Surface ocean tau"),
                ("deep_ocean_delay_years", r(p["tau_deep"]), "Year", "深層海洋熱応答時定数", "Deep ocean tau"),
                ("aer_desulf_years", r(p["aer_desulf_yr"]), "Year", "脱硫クリーン化半減年", "Aerosol desulf half-year"),
                ("tipping_carbon", r(p["tip_C"] * G), "TonneCO2", "ティッピング閾値", "Tipping carbon"),
                ("tipping_scale_carbon", r(p["tip_scale"] * G), "TonneCO2", "ティッピング尺度", "Tipping scale"),
                ("co2_intensity_1990", r(p["i0_co2"] * G), "TonneCO2/Year", "1990CO2原単位(×$1T)", "CO2 intensity 1990"),
                ("co2_aeei_horizon", r(p["co2_aeei_horizon"]), "Year", "CO2省エネ改善時定数", "CO2 AEEI horizon"),
                ("base_ch4_1990", r(p["E0_ch4"] * G), "TonneCO2e/Year", "1990無対策CH4", "Base CH4 1990"),
                ("ch4_gdp_slope", r(p["k_ch4"] * G), "TonneCO2e/Year", "CH4需要GDP傾き", "CH4 GDP slope"),
                ("base_n2o_1990", r(p["E0_n2o"] * G), "TonneCO2e/Year", "1990無対策N2O", "Base N2O 1990"),
                ("n2o_gdp_slope", r(p["k_n2o"] * G), "TonneCO2e/Year", "N2O需要GDP傾き", "N2O GDP slope"),
                ("gdp_lin_yr", r(p["gdp_lin_yr"]), "Year", "GDP初期勢い年数", "GDP linear term"),
                ("gdp_half_yr", r(p["gdp_half_yr"]), "Year", "GDP成長半飽和年", "GDP half year"),
                ("s_gdp_half_yr", r(p["s_gdp_half_yr"]), "Year", "サウス比率半飽和年", "South half year"),
                ("gt_price_to_tusd", r(0.1 / G), "Year/TonneCO2", "CO2×$100/t→$T換算", "CO2 to $T"),
                ("gt_ch4_to_tusd", r(0.1 / G), "Year/TonneCO2e", "非CO2×$100/t→$T換算", "NonCO2 to $T"),
                ("policy_start_year", r(p["policy_year"]), "Year", "施策開始(2025)", "Policy start"),
                ("policy_ramp_years", r(p["ramp"]), "Year", "施策移行年数", "Policy ramp"),
                ("adapt_capital_gdp_scale", r(p["adapt_capital_gdp_scale"]), "Year", "適応資本化尺度(年)", "Adapt capital scale"),
                ("adapt_life_years", r(p["adapt_life"]), "Year", "適応設備耐用年数", "Adapt lifetime"),
                ("cost_horizon_years", r(p["cost_horizon_years"]), "Year", "累積費用正規化期間", "Cost horizon"),
                ("price_adjust_years", r(p["price_adjust_years"]), "Year", "価格調整年数", "Price adjust years"),
                ("nation_adjust_years", r(p["tau_N"]), "Year", "国家調整年数", "Nation adjust"),
                ("firm_adjust_years", r(p["tau_F"]), "Year", "企業調整年数", "Firm adjust"),
                ("china_ets_start_year", r(p["china_ets_start"]), "Year", "中国ETS開始(2020)", "China ETS start"),
                ("china_ets_rollout_years", r(p["china_ets_dur"]), "Year", "中国ETS期間", "China ETS dur"),
            ]
            for item in consts:
                patch.upsert(simlin.Aux(item[0], item[1], units=item[2], documentation=doc(item[3], item[4])))

            auxs = [
                ("excess_carbon", "perm_carbon + fast_carbon", "TonneCO2", "大気中過剰CO2量", "Excess CO2"),
                ("policy_phase_raw", "IF time <= policy_start_year THEN 0 ELSE (time - policy_start_year) / policy_ramp_years", "Dimensionless", "施策移行(未飽和)", "Phase raw"),
                ("policy_phase", "IF policy_phase_raw >= 1 THEN 1 ELSE policy_phase_raw", "Dimensionless", "施策移行フェーズ", "Policy phase"),
                ("cbam_eff", f"{hc} + policy_phase * (cbam_strength - {hc})", "Dimensionless", "実効CBAM強度", "CBAM eff"),
                ("adapt_propensity_eff", f"{ha} + policy_phase * (adapt_propensity - {ha})", "Dimensionless", "実効適応偏重", "Adapt eff"),
                ("crowd_eff", f"{hcr} + policy_phase * (crowding_out_weight - {hcr})", "Dimensionless", "実効財源競合", "Crowd eff"),
                ("ch4_push_eff", f"{hch4} + policy_phase * (methane_policy_push - {hch4})", "Dimensionless", "実効CH4対策", "CH4 push eff"),
                ("transfer_eff", f"{htr} + policy_phase * (climate_transfer_share - {htr})", "Dimensionless", "実効資金還流率", "Transfer eff"),
                ("world_gdp_tusd", f"{g0} + {gs} * (time * (time + gdp_lin_yr)) / (time * (time + gdp_lin_yr) + gdp_half_yr * gdp_half_yr)", "Dimensionless", "世界実質GDP($T)", "World GDP"),
                ("south_gdp_share", f"{sg0} + {sgs} * time * time / (time * time + s_gdp_half_yr * s_gdp_half_yr)", "Dimensionless", "サウスGDP比率", "South GDP share"),
                ("china_u_raw", "IF time <= china_ets_start_year THEN 0 ELSE (time - china_ets_start_year) / china_ets_rollout_years", "Dimensionless", "中国ETS進行(未飽和)", "China u raw"),
                ("china_u", "IF china_u_raw >= 1 THEN 1 ELSE china_u_raw", "Dimensionless", "中国ETS進行", "China u"),
                ("china_ets_committed", f"IF china_u <= 0.5 THEN {ces} * 2 * china_u * china_u ELSE {ces} * (1 - 2 * (1 - china_u) * (1 - china_u))", "Dimensionless", "中国ETS確定率", "China committed"),
                ("china_ets_rate", f"{ces} * (IF china_u <= 0.5 THEN 4 * china_u ELSE 4 * (1 - china_u)) / china_ets_rollout_years", "Dimensionless/Year", "中国ETS加入レート", "China rate"),
                ("unpriced_pool_ratio", "IF 1 - nation_coop >= 0 THEN (1 - nation_coop) / (1 - china_ets_committed) ELSE 0", "Dimensionless", "未カバープール比率", "Unpriced pool"),
                ("cbam_upgrade_raw", f"IF cbam_eff <= {hc} THEN 0 ELSE (cbam_eff - {hc}) / 0.82", "Dimensionless", "クラブ連動比(未飽和)", "CBAM upg raw"),
                ("cbam_upgrade", "IF cbam_upgrade_raw >= 1 THEN 1 ELSE cbam_upgrade_raw", "Dimensionless", "クラブ連動比", "CBAM upg"),
                ("china_bite_eff", f"{cbite} + {cblk} * (1 - {cbite}) * cbam_upgrade", "Dimensionless", "中国ETS実効強度", "China bite eff"),
                ("nation_coop_eff", "IF nation_coop - (1 - china_bite_eff) * china_ets_committed >= 0 THEN nation_coop - (1 - china_bite_eff) * china_ets_committed ELSE 0", "Dimensionless", "実効協調率", "Nation eff"),
                ("carbon_price_pos", "IF carbon_price_norm >= 0 THEN carbon_price_norm ELSE 0", "Dimensionless", "炭素価格(非負)", "Price pos"),
                ("effective_carbon_price_norm", "nation_coop_eff * carbon_price_pos", "Dimensionless", "世界平均実効炭素価格($100/t)", "Effective carbon price"),
                ("effective_price_signal", f"effective_carbon_price_norm / (effective_carbon_price_norm + {r(p['price_half_norm'])})", "Dimensionless", "実効価格シグナル", "Effective price signal"),
                ("unabated_co2", "world_gdp_tusd * co2_intensity_1990 / ((1 + time / co2_aeei_horizon) * (1 + time / co2_aeei_horizon))", "TonneCO2/Year", "無対策CO2排出(Kaya)", "Unabated CO2"),
                ("unabated_ch4", f"base_ch4_1990 + ch4_gdp_slope * (world_gdp_tusd - {g0})", "TonneCO2e/Year", "無対策CH4排出(GDP連動)", "Unabated CH4"),
                ("unabated_n2o", f"base_n2o_1990 + n2o_gdp_slope * (world_gdp_tusd - {g0})", "TonneCO2e/Year", "無対策N2O排出(GDP連動)", "Unabated N2O"),
                ("leak_unshielded", f"IF 1 - 0.65 * {cbam_leak_expr} >= 0.12 THEN 1 - 0.65 * {cbam_leak_expr} ELSE 0.12", "Dimensionless", "未遮蔽リーケージ係数", "Leak unshielded"),
                ("co2_abate_frac", f"{r(p['max_abate'])} * (0.42 * effective_price_signal + 0.58 * firm_green)", "Dimensionless", "CO2削減率", "CO2 abate frac"),
                ("co2_emissions", f"unabated_co2 * (1 - co2_abate_frac + {r(p['leak_w'])} * nation_coop_eff * (1 - nation_coop_eff) * leak_unshielded) * (1 - {r(zero_co2_sw)} * policy_phase)", "TonneCO2/Year", "年間CO2排出量", "CO2 emissions"),
                ("ch4_abate_frac", f"{r(p['ch4_max_abate'])} * (0.15 * effective_price_signal + 0.85 * ch4_push_eff * nation_coop_eff)", "Dimensionless", "CH4削減率", "CH4 abate frac"),
                ("n2o_abate_frac", f"{r(p['n2o_max_abate'])} * (0.15 * effective_price_signal + 0.85 * ch4_push_eff * nation_coop_eff)", "Dimensionless", "N2O削減率(農業分離)", "N2O abate frac"),
                ("n2o_emissions", f"unabated_n2o * (1 - n2o_abate_frac) * (1 - {r(zero_ghg)} * policy_phase)", "TonneCO2e/Year", "年間N2O排出量(CO2e)", "N2O emissions"),
                ("tipping_excess", "IF excess_carbon > tipping_carbon THEN (excess_carbon - tipping_carbon) / tipping_scale_carbon ELSE 0", "Dimensionless", "ティッピング超過", "Tipping excess"),
                ("equilibrium_warming",
                 f"ecs_co2 * (3 * excess_carbon / (2 * preindustrial_carbon + excess_carbon) + {r(p['ch4_forcing_w'])} * (excess_methane_co2e / ref_ch4_co2e) + {r(p['n2o_forcing_w'])} * (n2o_emissions / ref_n2o_em) - {waer} * (co2_emissions / ref_co2_1990) / (1 + time * time / (aer_desulf_years * aer_desulf_years))) + {r(p['tip_w'])} * tipping_excess / (1 + tipping_excess)",
                 "Dimensionless", "平衡気温上昇(エアロゾル込)", "Eq warming"),
                ("excess_warming", f"IF warming_anomaly > {r(p['hazard_ref'])} THEN warming_anomaly - {r(p['hazard_ref'])} ELSE 0", "Dimensionless", "参照点超過昇温", "Excess warming"),
                ("felt_damage", f"excess_warming * (1 - {r(p['adapt_mask_frac'])} * adaptation_shield)", "Dimensionless", "体感被害指数", "Felt damage"),
                ("urgency", f"felt_damage / (felt_damage + {r(p['urg_half'])})", "Dimensionless", "政治的危機感", "Urgency"),
                # Costs, revenue, equity
                ("mitigation_cost_gdp_share",
                 f"(gt_price_to_tusd * unabated_co2 * co2_abate_frac * {r(p['mitig_cost_scale'])} * (0.15 + 0.85 * co2_abate_frac * co2_abate_frac) + gt_ch4_to_tusd * (unabated_ch4 * ch4_abate_frac * {r(p['ch4_cost_scale'])} * (0.20 + 0.80 * ch4_abate_frac) + unabated_n2o * n2o_abate_frac * {r(p['n2o_cost_scale'])} * (0.20 + 0.80 * n2o_abate_frac))) / world_gdp_tusd",
                 "Dimensionless", "緩和実施費用(GDP比)", "Mitigation cost GDP"),
                ("adaptation_spend_gdp_share", f"{r(p['adapt_base_gdp'])} + {r(p['adapt_spend_scale'])} * adapt_propensity_eff * excess_warming * (1 - 0.50 * adaptation_shield)", "Dimensionless", "適応投資額(GDP比)", "Adapt spend GDP"),
                ("cbam_border_gdp_share", f"{r(p['cbam_incidence_scale'])} * cbam_eff * nation_coop * (1 - nation_coop) * (0.35 + carbon_price_pos)", "Dimensionless", "CBAM輸出負担(GDP比)", "CBAM border GDP"),
                ("climate_transfer_gdp_share", f"transfer_eff * (0.25 * {rev_gdp_expr} + cbam_border_gdp_share)", "Dimensionless", "途上国資金移転(GDP比)", "Transfer GDP"),
                ("south_int_raw", f"({r(p['south_mitig_share'])} * mitigation_cost_gdp_share + {r(p['south_adapt_need_share'])} * adaptation_spend_gdp_share + cbam_border_gdp_share - climate_transfer_gdp_share) / south_gdp_share + {r(p['south_damage_mult'] * p['damage_gdp_scale'])} * felt_damage", "Dimensionless", "サウス負担強度(未飽和)", "South int raw"),
                ("north_int_raw", f"({r(1 - p['south_mitig_share'])} * mitigation_cost_gdp_share + {r(1 - p['south_adapt_need_share'])} * adaptation_spend_gdp_share - cbam_border_gdp_share + climate_transfer_gdp_share) / (1 - south_gdp_share) + {r(p['north_damage_mult'] * p['damage_gdp_scale'])} * felt_damage", "Dimensionless", "ノース負担強度(未飽和)", "North int raw"),
                ("south_int_pos", "IF south_int_raw >= 0 THEN south_int_raw ELSE 0", "Dimensionless", "サウス負担強度", "South intensity"),
                ("north_int_pos", "IF north_int_raw >= 0.005 THEN north_int_raw ELSE 0.005", "Dimensionless", "ノース負担強度", "North intensity"),
                ("inequity_burden_index", "south_int_pos / north_int_pos", "Dimensionless", "南北負担格差指数", "Inequity index"),
                ("excess_inequity", f"IF inequity_burden_index > {r(p['inequity_threshold'])} THEN inequity_burden_index - {r(p['inequity_threshold'])} ELSE 0", "Dimensionless", "超過不公平指数", "Excess inequity"),
                # Payoffs
                ("policy_budget_factor", f"IF 1 - 0.90 * {cbo} * crowd_eff * adaptation_shield >= 0.10 THEN 1 - 0.90 * {cbo} * crowd_eff * adaptation_shield ELSE 0.10", "Dimensionless", "緩和規制実行余力", "Budget factor"),
                ("nation_scaled_payoff", f"{r(p['lam'])} * ({r(p['kappa'])} * urgency + ({cbam_club_expr} - {r(p['gamma_n_leak'])} * leak_unshielded) * nation_coop + {r(p['beta_lob'])} * (firm_green - 0.42) - ({r(p['c_nat'])} + 1.15 * {cpo} * crowd_eff * adaptation_shield + {efo} * equity_backlash_w * excess_inequity))", "Dimensionless", "国家感度加重利得", "Nation scaled"),
                ("nation_target_prob", s2("nation_scaled_payoff"), "Dimensionless", "国家目標協調率", "Nation target"),
                ("firm_scaled_payoff", f"{r(p['lam'])} * ({r(p['alpha_p'])} * effective_price_signal * policy_budget_factor + {r(p['g_learn'])} * (firm_green - 0.34) - hard_abate_cost * firm_green * firm_green + {r(p['cit_pref'])} * urgency - {r(p['c_firm'])} - {r(p['leak_p'])} * (0.18 + firm_green) * (1 - nation_coop_eff) * leak_unshielded)", "Dimensionless", "企業感度加重利得", "Firm scaled"),
                ("firm_target_prob", s2("firm_scaled_payoff"), "Dimensionless", "企業目標転換率", "Firm target"),
                ("price_scaled", f"{r(p['price_steepness'])} * ({r(p['p_urg_w'])} * urgency + {r(p['p_cbam_w'])} * {cbam_club_expr} + {r(p['p_firm_w'])} * firm_green - {r(p['p_cost_offset'])} - 0.35 * {cbo} * crowd_eff * adaptation_shield)", "Dimensionless", "価格感度加重", "Price scaled"),
                ("price_target_norm", f"({pnic} * {ppio} + nation_coop * {p_broad_expr}) / (nation_coop + {pnic})", "Dimensionless", "目標炭素価格(先駆→広域)", "Target price norm"),
                ("nation_expand_pos", "IF nation_join_flow >= nation_defect_flow THEN (nation_join_flow - nation_defect_flow) * nation_adjust_years ELSE 0", "Dimensionless", "カバー率拡大(無次元)", "Coverage expansion norm"),
                ("price_exc_entrant", f"IF carbon_price_pos > {pent} THEN carbon_price_pos - {pent} ELSE 0", "Dimensionless", "参入価格超過幅", "Price above entrant"),
            ]
            for item in auxs:
                patch.upsert(simlin.Aux(item[0], item[1], units=item[2], documentation=doc(item[3], item[4])))
        project.auto_layout()
        if path.exists():
            path.unlink()
        xmile = project.to_xmile()
        path.write_bytes(xmile)
        n_vars = 10 + len(flows) + len(consts) + len(auxs)
        return n_vars


OUTPUTS_MAIN = [
    "excess_carbon", "co2_emissions", "excess_methane_co2e", "methane_emissions",
    "n2o_emissions", "warming_anomaly", "adaptation_shield", "nation_coop",
    "carbon_price_norm", "firm_green", "cum_policy_cost_norm", "felt_damage",
    "mitigation_cost_gdp_share", "adaptation_spend_gdp_share",
    "climate_transfer_gdp_share", "inequity_burden_index",
]
OUTPUTS_BAL1 = [
    "perm_carbon", "perm_carbon_inflow", "perm_carbon_outflow",
    "fast_carbon", "fast_carbon_inflow", "fast_carbon_outflow",
    "excess_methane_co2e", "methane_emissions", "methane_decay",
    "warming_anomaly", "warming_increase", "warming_decay",
    "deep_ocean_warming", "deep_ocean_inflow", "deep_ocean_outflow",
]
OUTPUTS_BAL2 = [
    "adaptation_shield", "adaptation_build", "adaptation_depreciation",
    "nation_coop", "nation_join_flow", "nation_defect_flow",
    "carbon_price_norm", "price_increase_flow", "price_decay_flow",
    "firm_green", "firm_adopt_flow", "firm_revert_flow",
    "cum_policy_cost_norm", "cum_cost_inflow",
]


def write_meta() -> None:
    params = {
        "cbam_strength": {"min": 0.0, "max": 1.6, "unit": "Dimensionless"},
        "adapt_propensity": {"min": 0.0, "max": 2.8, "unit": "Dimensionless"},
        "crowding_out_weight": {"min": 0.0, "max": 1.8, "unit": "Dimensionless"},
        "methane_policy_push": {"min": 0.0, "max": 1.2, "unit": "Dimensionless"},
        "climate_transfer_share": {"min": 0.0, "max": 1.0, "unit": "Dimensionless"},
        "equity_backlash_w": {"min": 0.0, "max": 1.5, "unit": "Dimensionless"},
        "hard_abate_cost": {"min": 1.5, "max": 16.0, "unit": "Dimensionless"},
        "ecs_co2": {"min": 1.8, "max": 4.5, "unit": "Dimensionless"},
    }
    grid48 = {
        "cbam_strength": {"unit": "Dimensionless", "candidates": [
            {"value": 0.18, "kind": "assumption", "rationale": "現状延長"},
            {"value": 0.80, "kind": "assumption", "rationale": "中程度クラブ"},
            {"value": 1.30, "kind": "assumption", "rationale": "強い気候クラブ"}]},
        "adapt_propensity": {"unit": "Dimensionless", "candidates": [
            {"value": 1.25, "kind": "assumption", "rationale": "現状延長"},
            {"value": 1.75, "kind": "assumption", "rationale": "適応強化"}]},
        "crowding_out_weight": {"unit": "Dimensionless", "candidates": [
            {"value": 0.15, "kind": "assumption", "rationale": "財源分離（R5a弱化）"},
            {"value": 0.90, "kind": "assumption", "rationale": "現状延長（競合）"}]},
        "methane_policy_push": {"unit": "Dimensionless", "candidates": [
            {"value": 0.0, "kind": "assumption", "rationale": "メタン専用規制なし"},
            {"value": 0.75, "kind": "assumption", "rationale": "化石/廃棄物CH4重点対策"}]},
        "climate_transfer_share": {"unit": "Dimensionless", "candidates": [
            {"value": 0.08, "kind": "assumption", "rationale": "現状並み還流"},
            {"value": 0.50, "kind": "assumption", "rationale": "CBAM+炭素収入50%還流"}]},
    }
    for mid, exp in (
        ("climate_v3", {"outputs": OUTPUTS_MAIN, "grid": grid48}),
        ("climate_v3_fine", {"outputs": OUTPUTS_MAIN, "grid": grid48}),
        ("climate_v3_zero_ghg", {"outputs": OUTPUTS_MAIN, "grid": {}}),
        ("climate_v3_zero_co2_only", {"outputs": OUTPUTS_MAIN, "grid": {}}),
    ):
        d = WS / "drafts" / mid
        d.mkdir(parents=True, exist_ok=True)
        (d / "parameters.json").write_text(json.dumps(params, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (d / "experiment.json").write_text(json.dumps(exp, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    d_main = WS / "drafts" / "climate_v3"
    (d_main / "experiment_bal1.json").write_text(json.dumps({"outputs": OUTPUTS_BAL1, "grid": {}}, indent=2) + "\n", encoding="utf-8")
    (d_main / "experiment_bal2.json").write_text(json.dumps({"outputs": OUTPUTS_BAL2, "grid": {}}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    p = ms.load_calibrated_params()
    n1 = build_model(WS / "drafts" / "climate_v3" / "model.stmx", 0.125, "Climate Two-Level BGT-SD v3.2 (dt=0.125)", p, 0.0, 0.0)
    n2 = build_model(WS / "drafts" / "climate_v3_fine" / "model.stmx", 0.0625, "Climate Two-Level BGT-SD v3.2 (dt=0.0625)", p, 0.0, 0.0)
    n3 = build_model(WS / "drafts" / "climate_v3_zero_ghg" / "model.stmx", 0.125, "Climate v3.2 Zero-GHG Test", p, 1.0, 0.0)
    n4 = build_model(WS / "drafts" / "climate_v3_zero_co2_only" / "model.stmx", 0.125, "Climate v3.2 Zero-CO2-Only Test", p, 0.0, 1.0)
    write_meta()
    print(f"Built 4 compact v3.2 XMILE drafts: vars=({n1},{n2},{n3},{n4}) <= 128")
