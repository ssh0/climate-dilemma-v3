"""Single source of truth for the v3.2 10-stock climate BGT-SD model (1990-2100).

Upgrades v3.1 (Kaya demand + agricultural CH4/N2O decoupling + carbon price entrant dilution) with:
  - Joos et al. (2013) 2-pool carbon cycle: `perm_carbon` + `fast_carbon` (total `excess_carbon`)
  - Geoffroy et al. (2013) 2-box ocean thermal inertia: `warming_anomaly` + `deep_ocean_warming`
  - IPCC AR6 WG1 anthropogenic aerosol cooling & clean-air desulfurization unmasking

All monetary variables inside XMILE are true Dimensionless ratios (Ruleset v3 has no USD unit).
Always uses two-statement RK4 weighted sum to avoid CPython 3.14.4 bytecode bug.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any
import numpy as np

BASE = Path(__file__).resolve().parent
DATA_DIR = BASE / "data"
G = 1e9

OBS_ALL_CSV = BASE / "observed_1990_2024.csv"
OBS_IN_CSV = BASE / "observed_1990_2015_insample.csv"
OBS_IN_NO_T0_CSV = BASE / "observed_1991_2015_no_t0.csv"
OBS_OOS_CSV = BASE / "observed_2016_2024_oos.csv"
MACRO_CSV = DATA_DIR / "macro_equity_diagnostics_1990_2024.csv"
CALIB_JSON = BASE / "calibrated_params_v3.json"
PROVENANCE_JSON = DATA_DIR / "provenance_ledger.json"

MODEL_VERSION = "v3.2-aerosol-2box-2pool"

FIXED_PRIORS: dict[str, float] = {
    "C_PI": 2163.489408,
    # Joos et al. (2013) compressed 2-pool carbon cycle
    "a_perm_C": 0.4413,              # 0.2173 + 0.2240 millennial/multi-century airborne share
    "tau_perm_C": 780.0,             # effective slow-pool lifetime (Year)
    "c_perm0_frac": 0.79,            # 1990 slow-pool fraction (0.48 + 0.31 matching FaIR-lite)
    # Geoffroy et al. (2013) 2-box ocean thermal response
    "tau_H": 4.5,                    # fast mixed-layer response delay (Year)
    "tau_deep": 145.0,               # deep-ocean thermal delay C_deep/gamma (Year)
    "ocean_exch": 0.42,              # gamma / lambda_fb
    "Hd0": 0.20,                     # 1990 deep-ocean warming anomaly (degC)
    # IPCC AR6 WG1 anthropogenic aerosol cooling & CEDS desulfurization unmasking
    "aer_forcing_w": 0.24,           # -0.89 W/m2 / 3.71 W/m2
    "aer_desulf_yr": 28.0,           # global FGD/clean-air half-time (Year)
    "tip_C": 1500.0,
    "tip_scale": 600.0,
    "tip_w": 0.12,
    # Non-CO2 forcing weights relative to 2xCO2 (3.71 W/m2) anchored to IPCC AR6 2024 ERF
    "ref_ch4_co2e": 92.64313575,     # 2024 excess CH4 (GtCO2e)
    "ref_n2o_em": 2.9357786,         # 2024 N2O emissions (GtCO2e/yr)
    "ch4_forcing_w": 0.145,          # ~0.54 / 3.71
    "n2o_forcing_w": 0.057,          # ~0.21 / 3.71
    "ch4_max_abate": 0.50,           # IPCC AR6 WG3 fossil+waste+ag potential
    "n2o_max_abate": 0.32,
    # Demand priors
    "Espan_co2": 36.0,
    "max_abate": 0.95,
    "leak_w": 0.18,
    # Policy transition
    "policy_year": 35.0,             # 2025
    "ramp": 2.0,                     # 2025 -> 2027
    "hist_cbam": 0.18,
    "hist_adapt": 1.25,
    "hist_crowd": 0.90,
    "hist_ch4_push": 0.0,
    "hist_transfer": 0.08,
    # Adaptation & perception
    "adapt_life": 26.0,
    "adapt_mask_frac": 0.76,
    "hazard_ref": 0.55,
    "urg_half": 0.30,
    # Adaptation finance (CPI/UNEP 2024 anchor: ~0.09% of World GDP in 2024)
    "adapt_base_gdp": 0.00025,
    "adapt_spend_scale": 0.00095,
    "adapt_capital_gdp_scale": 0.032, # links %GDP spend to shield accumulation speed (~A2024≈0.34)
    # Carbon price dynamics (normalized: 1.0 = $100/tCO2e in 2025 USD)
    # v3.1: pioneer-to-broad maturation + coverage-expansion entrant dilution
    "price_adjust_years": 2.5,
    "price_steepness": 3.0,
    "price_floor_norm": 0.01,
    "price_half_norm": 0.075,        # $7.5/t global economy-wide effective price -> signal = 0.50
    "p_entrant_norm": 0.05,          # $5/t introductory ETS price for new entrants
    "p_max_norm": 2.50,
    "p_urg_w": 0.30,
    "p_cbam_w": 0.95,
    "p_firm_w": 1.20,
    # Mitigation cost scaling (IPCC AR6 WG3: ~1.3-3.0% GDP in 2050 deep mitigation)
    "mitig_cost_scale": 1.65,
    "ch4_cost_scale": 0.35,
    "n2o_cost_scale": 0.45,
    "cost_horizon_years": 75.0,
    # CBAM border incidence & North-South equity stylized assumptions (varied in P2 LHS)
    "cbam_incidence_scale": 0.0040,
    "south_mitig_share": 0.45,
    "south_adapt_need_share": 0.72,
    "south_damage_mult": 1.35,
    "north_damage_mult": 0.70,
    "damage_gdp_scale": 0.025,
    "inequity_threshold": 1.50,
    "equity_backlash_w": 0.55,
    # Behavioral game constants
    "lam": 5.0,
    "tau_N": 4.5,
    "tau_F": 6.0,
    "gamma_n_leak": 1.65,
    "beta_lob": 1.45,
    "g_learn": 1.75,
    "leak_p": 1.95,
    "cit_pref": 0.52,
    # China 2021 national ETS
    "china_ets_start": 30.0,
    "china_ets_dur": 1.5,
    "china_ets_share": 0.13579982,
    "china_ets_price_bite": 0.74,
    # Structural isolation switches
    "cbam_bite_link": 1.0,
    "cbam_leak_on": 1.0,
    "cbam_club_on": 1.0,
    "crowd_payoff_on": 1.0,
    "crowd_budget_on": 1.0,
    "equity_feedback_on": 1.0,
    "zero_ghg_test": 0.0,
    "zero_co2_only_test": 0.0,
    # Initial non-observed stock
    "A0": 0.08,
    "cum_cost0": 0.0,
}


def load_observed_csv(path: Path = OBS_ALL_CSV) -> dict[str, np.ndarray]:
    cols: dict[str, list[float]] = {}
    with path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for k, v in row.items():
                cols.setdefault(k, []).append(float(v))
    return {
        "t": np.array(cols["time"], dtype=float),
        "C": np.array(cols["excess_carbon"], dtype=float) / G,
        "E_co2": np.array(cols["co2_emissions"], dtype=float) / G,
        "M": np.array(cols["excess_methane_co2e"], dtype=float) / G,
        "E_ch4": np.array(cols["methane_emissions"], dtype=float) / G,
        "E_n2o": np.array(cols["n2o_emissions"], dtype=float) / G,
        "H": np.array(cols["warming_anomaly"], dtype=float),
        "xN": np.array(cols["nation_coop"], dtype=float),
        "P": np.array(cols["carbon_price_norm"], dtype=float),
        "xF": np.array(cols["firm_green"], dtype=float),
    }


def load_macro_csv(path: Path = MACRO_CSV) -> dict[str, np.ndarray]:
    cols: dict[str, list[float]] = {}
    with path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for k, v in row.items():
                cols.setdefault(k, []).append(float(v))
    return {k: np.array(v, dtype=float) for k, v in cols.items()}


def get_primary_initial_state() -> dict[str, float]:
    obs = load_observed_csv(OBS_ALL_CSV)
    i0 = int(np.where(obs["t"] == 0.0)[0][0])
    led = json.loads(PROVENANCE_JSON.read_text(encoding="utf-8"))
    return {
        "C0": float(obs["C"][i0]),
        "M0": float(obs["M"][i0]),
        "H0": float(led["summary"]["hadcrut5_1986_1994_secular_mean_1990"]),
        "Hd0": FIXED_PRIORS["Hd0"],
        "A0": FIXED_PRIORS["A0"],
        "xN0": float(obs["xN"][i0]),
        "P0": float(obs["P"][i0]),
        "xF0": float(obs["xF"][i0]),
        "cum_cost0": FIXED_PRIORS["cum_cost0"],
        "C_PI": float(led["constants"]["PREIND_CO2_PPM"]) * float(led["constants"]["PPM_TO_GTCO2"]),
        "ref_co2_1990": float(obs["E_co2"][i0]),
        "china_ets_share": float(led["summary"]["rff_2020_to_2021_jump"]),
    }


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def s2(z: float) -> float:
    return 1.0 - 1.0 / (2.0 * (1.0 + z + z * z)) if z >= 0.0 else 1.0 / (2.0 * (1.0 - z + z * z))


def clamp01(x: float) -> float:
    return 0.0 if x <= 0.0 else (1.0 if x >= 1.0 else x)


def eval_rates(
    p: dict[str, float],
    pol: tuple[float, float, float, float, float],
    t: float,
    Cp: float, Cf: float, M: float, H: float, Hd: float, A: float, N: float, P: float, F: float,
    H_override: float | None = None,
    E_co2_override: float | None = None,
    E_ch4_override: float | None = None,
    E_n2o_override: float | None = None,
    china_ets_on: bool = True,
) -> dict[str, float]:
    """Evaluate exact v3.2 10-stock rates identically to XMILE Ruleset v3."""
    C = Cp + Cf
    cbam_s, adapt_s, crowd_s, ch4_push_s, trans_s = pol
    ph = clamp01(0.0 if t <= p["policy_year"] else (t - p["policy_year"]) / p["ramp"])
    cbam = p["hist_cbam"] + ph * (cbam_s - p["hist_cbam"])
    adp = p["hist_adapt"] + ph * (adapt_s - p["hist_adapt"])
    crd = p["hist_crowd"] + ph * (crowd_s - p["hist_crowd"])
    ch4_push = p["hist_ch4_push"] + ph * (ch4_push_s - p["hist_ch4_push"])
    tr_share = p["hist_transfer"] + ph * (trans_s - p["hist_transfer"])

    cbam_leak = p["hist_cbam"] + p["cbam_leak_on"] * (cbam - p["hist_cbam"])
    cbam_club = p["hist_cbam"] + p["cbam_club_on"] * (cbam - p["hist_cbam"])

    # China 2021 ETS C1-smooth S-ramp
    ets_share = p["china_ets_share"] if china_ets_on else 0.0
    u = 0.0 if t <= p["china_ets_start"] else min(1.0, (t - p["china_ets_start"]) / p["china_ets_dur"])
    if u <= 0.5:
        china_comm = ets_share * 2.0 * u * u
        china_tent = 4.0 * u
    else:
        om = 1.0 - u
        china_comm = ets_share * (1.0 - 2.0 * om * om)
        china_tent = 4.0 * om
    china_rate = ets_share * china_tent / p["china_ets_dur"]
    unpriced_ratio = (1.0 - N) / (1.0 - china_comm) if (1.0 - N) >= 0.0 else 0.0

    cbam_upg = 0.0 if cbam <= p["hist_cbam"] else min(1.0, (cbam - p["hist_cbam"]) / 0.82)
    china_bite = p["china_ets_price_bite"] + p["cbam_bite_link"] * (1.0 - p["china_ets_price_bite"]) * cbam_upg
    n_eff = max(0.0, N - (1.0 - china_bite) * china_comm)

    # Effective global economy-wide carbon price signal (coverage * price level)
    p_pos = max(0.0, P)
    p_eff_norm = n_eff * p_pos
    p_sig = p_eff_norm / (p_eff_norm + p["price_half_norm"])

    # Secular World GDP (positive 1990 slope rational curve) & South GDP share
    t2 = t * t
    tt_gdp = t * (t + p["gdp_lin_yr"])
    world_gdp = p["gdp_1990"] + p["gdp_span"] * tt_gdp / (tt_gdp + p["gdp_half_yr"] ** 2)
    south_share = p["s_gdp_1990"] + p["s_gdp_span"] * t2 / (t2 + p["s_gdp_half_yr"] ** 2)

    # v3.2: Kaya compound-AEEI CO2 & pure GDP-linear CH4/N2O unabated demand
    aeei_co2_fac = 1.0 + t / p["co2_aeei_horizon"]
    unab_co2 = world_gdp * p["i0_co2"] / (aeei_co2_fac * aeei_co2_fac)
    unab_ch4 = p["E0_ch4"] + p["k_ch4"] * (world_gdp - p["gdp_1990"])
    unab_n2o = p["E0_n2o"] + p["k_n2o"] * (world_gdp - p["gdp_1990"])

    leak_un = max(0.12, 1.0 - 0.65 * cbam_leak)
    co2_abate = p["max_abate"] * (0.42 * p_sig + 0.58 * F)
    # Agricultural CH4/N2O decoupled from electricity wind+solar (F)
    ch4_abate = p["ch4_max_abate"] * (0.15 * p_sig + 0.85 * ch4_push * n_eff)
    n2o_abate = p["n2o_max_abate"] * (0.15 * p_sig + 0.85 * ch4_push * n_eff)

    zero_co2_fac = 1.0 - max(p["zero_ghg_test"], p["zero_co2_only_test"]) * ph
    zero_nonco2_fac = 1.0 - p["zero_ghg_test"] * ph

    em_co2_mod = unab_co2 * (1.0 - co2_abate + p["leak_w"] * n_eff * (1.0 - n_eff) * leak_un) * zero_co2_fac
    em_ch4_mod = unab_ch4 * (1.0 - ch4_abate) * zero_nonco2_fac
    em_n2o_mod = unab_n2o * (1.0 - n2o_abate) * zero_nonco2_fac

    em_co2 = em_co2_mod if E_co2_override is None else E_co2_override
    em_ch4 = em_ch4_mod if E_ch4_override is None else E_ch4_override
    em_n2o = em_n2o_mod if E_n2o_override is None else E_n2o_override

    cp_in = p["a_perm_C"] * em_co2
    cp_out = Cp / p["tau_perm_C"]
    cf_in = (1.0 - p["a_perm_C"]) * em_co2
    cf_out = Cf / p["tau_fast_C"]
    ch4_decay = M / p["ch4_lifetime"]

    # Separated CO2 + CH4 + N2O - Aerosol radiative forcing
    log_co2 = 3.0 * C / (2.0 * p["C_PI"] + C)
    non_co2_ratio = p["ch4_forcing_w"] * (M / p["ref_ch4_co2e"]) + p["n2o_forcing_w"] * (em_n2o / p["ref_n2o_em"])
    aer_ratio = p["aer_forcing_w"] * (em_co2 / p["ref_co2_1990"]) / (1.0 + (t * t) / (p["aer_desulf_yr"] * p["aer_desulf_yr"]))
    tip = (C - p["tip_C"]) / p["tip_scale"] if C > p["tip_C"] else 0.0
    eq_h = p["ecs_co2"] * (log_co2 + non_co2_ratio - aer_ratio) + p["tip_w"] * tip / (1.0 + tip)
    dH = (eq_h - H - p["ocean_exch"] * (H - Hd)) / p["tau_H"]
    dHd = (H - Hd) / p["tau_deep"]

    h_eff = H if H_override is None else H_override
    exc = h_eff - p["hazard_ref"] if h_eff > p["hazard_ref"] else 0.0
    felt = exc * (1.0 - p["adapt_mask_frac"] * A)
    urg = felt / (felt + p["urg_half"])

    # Economics: Mitigation cost, Adaptation investment, Pricing revenue, CBAM incidence, Transfer
    co2_cost_tusd = 0.1 * unab_co2 * co2_abate * p["mitig_cost_scale"] * (0.15 + 0.85 * co2_abate * co2_abate)
    ch4_cost_tusd = 0.1 * unab_ch4 * ch4_abate * p["ch4_cost_scale"] * (0.20 + 0.80 * ch4_abate)
    n2o_cost_tusd = 0.1 * unab_n2o * n2o_abate * p["n2o_cost_scale"] * (0.20 + 0.80 * n2o_abate)
    mitig_gdp = (co2_cost_tusd + ch4_cost_tusd + n2o_cost_tusd) / world_gdp

    adapt_gdp = p["adapt_base_gdp"] + p["adapt_spend_scale"] * adp * exc * (1.0 - 0.50 * A)
    total_cost_gdp = mitig_gdp + adapt_gdp

    pricing_rev_gdp = (0.1 * em_co2 * p_eff_norm) / world_gdp
    cbam_border_gdp = p["cbam_incidence_scale"] * cbam * N * (1.0 - N) * (0.35 + p_pos)
    transfer_gdp = tr_share * (0.25 * pricing_rev_gdp + cbam_border_gdp)

    # North-South inequity burden index (>1 means South bears higher burden+damage intensity per GDP)
    south_cost = p["south_mitig_share"] * mitig_gdp + p["south_adapt_need_share"] * adapt_gdp + cbam_border_gdp - transfer_gdp
    north_cost = (1.0 - p["south_mitig_share"]) * mitig_gdp + (1.0 - p["south_adapt_need_share"]) * adapt_gdp - cbam_border_gdp + transfer_gdp
    south_int = max(0.0, south_cost / south_share + p["south_damage_mult"] * p["damage_gdp_scale"] * felt)
    north_int = max(0.005, north_cost / (1.0 - south_share) + p["north_damage_mult"] * p["damage_gdp_scale"] * felt)
    inequity = south_int / north_int
    exc_ineq = max(0.0, inequity - p["inequity_threshold"])

    # Adaptation shield driven by actual adaptation spend share of GDP
    a_in = (adapt_gdp / p["adapt_capital_gdp_scale"]) * (1.0 - A)
    a_out = A * (1.0 + 0.25 * h_eff) / p["adapt_life"]

    # Budget crowding & two-level BGT QRE payoffs
    cap = max(0.10, 1.0 - 0.90 * p["crowd_budget_on"] * crd * A)
    pay_n = (
        p["kappa"] * urg
        + (cbam_club - p["gamma_n_leak"] * leak_un) * N
        + p["beta_lob"] * (F - 0.42)
        - (p["c_nat"] + 1.15 * p["crowd_payoff_on"] * crd * A + p["equity_feedback_on"] * p["equity_backlash_w"] * exc_ineq)
    )
    pay_f = (
        p["alpha_p"] * p_sig * cap
        + p["g_learn"] * (F - 0.34)
        - p["macc"] * F * F
        + p["cit_pref"] * urg
        - p["c_firm"]
        - p["leak_p"] * (0.18 + F) * (1.0 - n_eff) * leak_un
    )

    dN_join = (china_comm + (1.0 - china_comm) * s2(p["lam"] * pay_n)) / p["tau_N"] + china_rate * unpriced_ratio
    dN_def = N / p["tau_N"]
    dN = dN_join - dN_def
    dN_pos = dN if dN >= 0.0 else 0.0

    # v3.1 Upgrade 2: Pioneer-to-broad maturation + coverage-expansion entrant dilution
    p_drive = p["p_urg_w"] * urg + p["p_cbam_w"] * cbam_club + p["p_firm_w"] * F - p["p_cost_offset"] - 0.35 * p["crowd_budget_on"] * crd * A
    p_broad = p["price_floor_norm"] + (p["p_max_norm"] - p["price_floor_norm"]) * s2(p["price_steepness"] * p_drive)
    p_target = (p["p_niche_scale"] * p["p_pioneer_norm"] + N * p_broad) / (N + p["p_niche_scale"])
    p_exc_entrant = p_pos - p["p_entrant_norm"] if p_pos > p["p_entrant_norm"] else 0.0
    p_dilution = p["p_dilute_gain"] * (dN_pos / (N + 0.008)) * p_exc_entrant
    price_inc = p_target / p["price_adjust_years"]
    price_dec = P / p["price_adjust_years"] + p_dilution
    dP = price_inc - price_dec
    dF = (s2(p["lam"] * pay_f) - F) / p["tau_F"]
    dCost = total_cost_gdp / p["cost_horizon_years"]

    return {
        "dCp": cp_in - cp_out,
        "dCf": cf_in - cf_out,
        "dM": em_ch4 - ch4_decay,
        "dH": dH,
        "dHd": dHd,
        "dA": a_in - a_out,
        "dN": dN,
        "dP": dP,
        "dF": dF,
        "dCost": dCost,
        "C": C,
        "E_co2": em_co2,
        "E_ch4": em_ch4,
        "E_n2o": em_n2o,
        "aer_ratio": aer_ratio,
        "ch4_decay": ch4_decay,
        "D": felt,
        "p_eff_norm": p_eff_norm,
        "p_sig": p_sig,
        "mitig_gdp": mitig_gdp,
        "adapt_gdp": adapt_gdp,
        "total_cost_gdp": total_cost_gdp,
        "pricing_rev_gdp": pricing_rev_gdp,
        "cbam_border_gdp": cbam_border_gdp,
        "transfer_gdp": transfer_gdp,
        "inequity": inequity,
        "world_gdp": world_gdp,
        "south_share": south_share,
    }


def simulate_rk4(
    p: dict[str, float],
    pol: tuple[float, float, float, float, float] | None = None,
    t_end: float = 110.0,
    dt: float = 0.125,
    H_force: tuple[np.ndarray, np.ndarray] | None = None,
    E_co2_force: tuple[np.ndarray, np.ndarray] | None = None,
    E_ch4_force: tuple[np.ndarray, np.ndarray] | None = None,
    E_n2o_force: tuple[np.ndarray, np.ndarray] | None = None,
    china_ets_on: bool = True,
) -> dict[str, np.ndarray]:
    if pol is None:
        pol = (p["hist_cbam"], p["hist_adapt"], p["hist_crowd"], p["hist_ch4_push"], p["hist_transfer"])
    cp0 = p["C0"] * p["c_perm0_frac"]
    cf0 = p["C0"] * (1.0 - p["c_perm0_frac"])
    y = np.array([cp0, cf0, p["M0"], p["H0"], p["Hd0"], p["A0"], p["xN0"], p["P0"], p["xF0"], p["cum_cost0"]], dtype=float)
    n = int(round(t_end / dt))
    t_arr = np.arange(n + 1, dtype=float) * dt
    Y = np.zeros((n + 1, 10), dtype=float)
    keys = ["E_co2", "E_ch4", "E_n2o", "aer_ratio", "D", "p_eff_norm", "mitig_gdp", "adapt_gdp", "total_cost_gdp", "transfer_gdp", "inequity", "world_gdp", "south_share"]
    aux = {k: np.zeros(n + 1, dtype=float) for k in keys}

    def es(t: float, st: np.ndarray):
        ho = None if H_force is None else float(np.interp(t, H_force[0], H_force[1]))
        eco = None if E_co2_force is None else float(np.interp(t, E_co2_force[0], E_co2_force[1]))
        ech = None if E_ch4_force is None else float(np.interp(t, E_ch4_force[0], E_ch4_force[1]))
        en2 = None if E_n2o_force is None else float(np.interp(t, E_n2o_force[0], E_n2o_force[1]))
        r = eval_rates(p, pol, t, st[0], st[1], st[2], st[3], st[4], st[5], st[6], st[7], st[8], ho, eco, ech, en2, china_ets_on)
        return np.array([r["dCp"], r["dCf"], r["dM"], r["dH"], r["dHd"], r["dA"], r["dN"], r["dP"], r["dF"], r["dCost"]], dtype=float), r

    for i in range(n + 1):
        t = t_arr[i]
        Y[i] = y
        _, r = es(t, y)
        for k in keys:
            aux[k][i] = r[k]
        if i == n:
            break
        k1, _ = es(t, y)
        k2, _ = es(t + 0.5 * dt, y + 0.5 * dt * k1)
        k3, _ = es(t + 0.5 * dt, y + 0.5 * dt * k2)
        k4, _ = es(t + dt, y + dt * k3)
        ksum = k1 + k4
        ksum = ksum + 2.0 * (k2 + k3)
        y = y + (dt / 6.0) * ksum

    return {
        "t": t_arr,
        "Cp": Y[:, 0], "Cf": Y[:, 1], "C": Y[:, 0] + Y[:, 1],
        "M": Y[:, 2], "H": Y[:, 3], "Hd": Y[:, 4], "A": Y[:, 5],
        "xN": Y[:, 6], "P": Y[:, 7], "xF": Y[:, 8], "cum_cost": Y[:, 9],
        **aux,
    }


def load_calibrated_params(path: Path = CALIB_JSON) -> dict[str, float]:
    return {k: float(v) for k, v in json.loads(path.read_text(encoding="utf-8"))["params"].items()}


def theil(sim: np.ndarray, obs: np.ndarray) -> dict[str, float]:
    sb, ab = float(sim.mean()), float(obs.mean())
    mse = float(np.mean((sim - obs) ** 2))
    rmse = float(np.sqrt(mse))
    den = float(np.sqrt(np.mean(sim ** 2)) + np.sqrt(np.mean(obs ** 2)))
    ss, sa = float(sim.std()), float(obs.std())
    um = (sb - ab) ** 2 / mse if mse > 0 else 0.0
    us = (ss - sa) ** 2 / mse if mse > 0 else 0.0
    uc = max(0.0, 1.0 - um - us)
    r_val = float(np.corrcoef(sim, obs)[0, 1]) if (ss > 1e-12 and sa > 1e-12) else 0.0
    return {"U": rmse / den if den > 0 else 0.0, "UM": um, "US": us, "UC": uc, "rmse": rmse, "r": r_val}
