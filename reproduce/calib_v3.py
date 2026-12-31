"""Reproducible 3-stage calibration for the v3.2 10-stock climate BGT-SD model (1990-2015, n=26).

Stages:
  Stage 0  : Fit World GDP (positive 1990 slope rational curve) & South GDP share to World Bank 1990-2015.
  Stage 1  : Fit 2-pool CO2 `tau_fast_C`, CH4 lifetime `ch4_lifetime`, CO2 ECS `ecs_co2` on 1990-2015
             with Joos (2013) 2-pool carbon, Geoffroy (2013) 2-box ocean, and IPCC AR6 aerosol prior.
  Stage 2A : Fit Kaya compound-AEEI CO2 intensity & pure GDP-linear CH4/N2O demand on 1990-2015.
  Stage 2B : Sequential Oliva (2003) partial-model calibration strictly on 1990-2015:
             (i)   price params (p_pioneer_norm, p_niche_scale, p_dilute_gain, p_cost_offset) on P[1990-2015],
             (ii)  BGT params (kappa, c_nat, alpha_p, c_firm, macc) on xN, xF[1990-2015] (+ optional IEA CO2 anchors),
             (iii) one refinement pass on price params on P[1990-2015].
"""
from __future__ import annotations

import json
import numpy as np
from scipy.optimize import least_squares

import model_spec_v3 as ms

OBS_ALL = ms.load_observed_csv(ms.OBS_ALL_CSV)
OBS_IN = ms.load_observed_csv(ms.OBS_IN_CSV)
OBS_NO0 = ms.load_observed_csv(ms.OBS_IN_NO_T0_CSV)
OBS_OOS = ms.load_observed_csv(ms.OBS_OOS_CSV)
MACRO = ms.load_macro_csv(ms.MACRO_CSV)

DT = 0.125
IDX_ALL = [int(round(t / DT)) for t in OBS_ALL["t"]]
IDX_IN = [int(round(t / DT)) for t in OBS_IN["t"]]
IDX_NO0 = [int(round(t / DT)) for t in OBS_NO0["t"]]
IDX_OOS = [int(round(t / DT)) for t in OBS_OOS["t"]]

SYNTH_ANCHORS_BASELINE = [
    ("E_co2", 40.0, 41.0, 2.0),   # IEA WEO-2024 STEPS total CO2 proxy (2030)
    ("E_co2", 60.0, 34.0, 4.0),   # Modeler plateau decay proxy (2050)
]


def base_params() -> dict[str, float]:
    init = ms.get_primary_initial_state()
    p = dict(ms.FIXED_PRIORS)
    p.update(init)
    p.update({
        "gdp_1990": 35.3, "gdp_span": 210.0, "gdp_lin_yr": 22.0, "gdp_half_yr": 70.0,
        "s_gdp_1990": 0.1899, "s_gdp_span": 0.38, "s_gdp_half_yr": 32.1,
        "tau_fast_C": 10.0, "ch4_lifetime": 11.2, "ecs_co2": 3.0,
        "i0_co2": 0.78, "co2_aeei_horizon": 145.0,
        "E0_ch4": 7.15, "k_ch4": 0.040,
        "E0_n2o": 2.25, "k_n2o": 0.013,
        "kappa": 4.5, "c_nat": 1.50, "alpha_p": 2.5, "c_firm": 0.47, "macc": 6.5,
        "p_pioneer_norm": 0.42, "p_niche_scale": 0.020, "p_dilute_gain": 1.5, "p_cost_offset": 0.95,
    })
    return p


def fit_stage0_macro(p: dict[str, float]) -> tuple[dict[str, float], dict]:
    t_in = MACRO["time"][:26]
    w_in = MACRO["world_gdp_2015t_usd"][:26]
    s_in = MACRO["south_gdp_share"][:26]
    # Shifted-momentum rational curve for World GDP: exact gdp_1990 at t=0, positive 1990 growth slope
    rw = least_squares(
        lambda q: q[0] + 210.0 * (t_in * (t_in + q[1])) / (t_in * (t_in + q[1]) + q[2] ** 2) - w_in,
        x0=[36.0, 25.0, 65.0], bounds=([34.0, 5.0, 35.0], [38.0, 80.0, 140.0]),
    )
    rs = least_squares(
        lambda q: (q[0] + 0.38 * t_in ** 2 / (t_in ** 2 + q[1] ** 2) - s_in) / 0.01,
        x0=[0.186, 34.0], bounds=([0.15, 15.0], [0.22, 80.0]),
    )
    pp = dict(
        p,
        gdp_1990=float(rw.x[0]), gdp_span=210.0, gdp_lin_yr=float(rw.x[1]), gdp_half_yr=float(rw.x[2]),
        s_gdp_1990=float(rs.x[0]), s_gdp_span=0.38, s_gdp_half_yr=float(rs.x[1]),
    )
    t_all = MACRO["time"]
    tt_all = t_all * (t_all + pp["gdp_lin_yr"])
    w_pred = pp["gdp_1990"] + pp["gdp_span"] * tt_all / (tt_all + pp["gdp_half_yr"] ** 2)
    s_pred = pp["s_gdp_1990"] + pp["s_gdp_span"] * t_all ** 2 / (t_all ** 2 + pp["s_gdp_half_yr"] ** 2)
    tt_110 = 110.0 * (110.0 + pp["gdp_lin_yr"])
    stats = {
        "gdp_1990": pp["gdp_1990"], "gdp_span": pp["gdp_span"], "gdp_lin_yr": pp["gdp_lin_yr"], "gdp_half_yr": pp["gdp_half_yr"],
        "s_gdp_1990": pp["s_gdp_1990"], "s_gdp_span": pp["s_gdp_span"], "s_gdp_half_yr": pp["s_gdp_half_yr"],
        "world_gdp_2100_tusd": float(pp["gdp_1990"] + pp["gdp_span"] * tt_110 / (tt_110 + pp["gdp_half_yr"] ** 2)),
        "south_share_2100": float(pp["s_gdp_1990"] + pp["s_gdp_span"] * 110 ** 2 / (110 ** 2 + pp["s_gdp_half_yr"] ** 2)),
        "w_in_rmse": float(np.sqrt(np.mean((w_pred[:26] - w_in) ** 2))),
        "w_oos_rmse": float(np.sqrt(np.mean((w_pred[26:] - MACRO["world_gdp_2015t_usd"][26:]) ** 2))),
        "s_in_rmse": float(np.sqrt(np.mean((s_pred[:26] - s_in) ** 2))),
        "s_oos_rmse": float(np.sqrt(np.mean((s_pred[26:] - MACRO["south_gdp_share"][26:]) ** 2))),
    }
    return pp, stats


def fit_stage1_phys(p: dict[str, float]) -> tuple[dict[str, float], dict, tuple[np.ndarray, np.ndarray]]:
    ec_in = (OBS_IN["t"], OBS_IN["E_co2"])
    em_in = (OBS_IN["t"], OBS_IN["E_ch4"])
    en_in = (OBS_IN["t"], OBS_IN["E_n2o"])

    def res(q):
        pp = dict(p, tau_fast_C=float(q[0]), ch4_lifetime=float(q[1]), ecs_co2=float(q[2]))
        s = ms.simulate_rk4(pp, t_end=25.0, dt=DT, E_co2_force=ec_in, E_ch4_force=em_in, E_n2o_force=en_in, china_ets_on=False)
        return np.concatenate([
            (s["C"][IDX_IN] - OBS_IN["C"]) / 15.0,
            (s["M"][IDX_IN] - OBS_IN["M"]) / 3.0,
            (s["H"][IDX_IN] - OBS_IN["H"]) / 0.12,
        ])

    r = least_squares(res, x0=[10.0, 10.9, 3.0], bounds=([5.0, 8.0, 1.8], [50.0, 15.0, 4.5]))
    pp = dict(p, tau_fast_C=float(r.x[0]), ch4_lifetime=float(r.x[1]), ecs_co2=float(r.x[2]))
    s1 = ms.simulate_rk4(pp, t_end=34.0, dt=DT,
                         E_co2_force=(OBS_ALL["t"], OBS_ALL["E_co2"]),
                         E_ch4_force=(OBS_ALL["t"], OBS_ALL["E_ch4"]),
                         E_n2o_force=(OBS_ALL["t"], OBS_ALL["E_n2o"]),
                         china_ets_on=False)
    stats = {
        "tau_fast_C": pp["tau_fast_C"], "ch4_lifetime": pp["ch4_lifetime"], "ecs_co2": pp["ecs_co2"],
        "in_C_rmse": float(np.sqrt(np.mean((s1["C"][IDX_IN] - OBS_IN["C"])**2))),
        "oos_C_rmse": float(np.sqrt(np.mean((s1["C"][IDX_OOS] - OBS_OOS["C"])**2))),
        "in_M_rmse": float(np.sqrt(np.mean((s1["M"][IDX_IN] - OBS_IN["M"])**2))),
        "oos_M_rmse": float(np.sqrt(np.mean((s1["M"][IDX_OOS] - OBS_OOS["M"])**2))),
        "in_H_rmse": float(np.sqrt(np.mean((s1["H"][IDX_IN] - OBS_IN["H"])**2))),
        "oos_H_rmse": float(np.sqrt(np.mean((s1["H"][IDX_OOS] - OBS_OOS["H"])**2))),
    }
    return pp, stats, (s1["t"], s1["H"].copy())


def fit_stage2a_demand(p: dict[str, float]) -> tuple[dict[str, float], dict]:
    t_in = OBS_IN["t"]
    tt_in = t_in * (t_in + p["gdp_lin_yr"])
    wg_in = p["gdp_1990"] + p["gdp_span"] * tt_in / (tt_in + p["gdp_half_yr"] ** 2)
    p_eff_in = OBS_IN["xN"] * OBS_IN["P"]
    p_sig_in = p_eff_in / (p_eff_in + p["price_half_norm"])
    leak_un = max(0.12, 1.0 - 0.65 * p["hist_cbam"])
    mult_co2 = 1.0 - p["max_abate"] * (0.42 * p_sig_in + 0.58 * OBS_IN["xF"]) + p["leak_w"] * OBS_IN["xN"] * (1.0 - OBS_IN["xN"]) * leak_un
    unab_co2 = OBS_IN["E_co2"] / mult_co2
    rc = least_squares(
        lambda q: wg_in * q[0] / (1.0 + 0.5 * q[1] * t_in) ** 2 - unab_co2,
        x0=[0.78, 0.014], bounds=([0.60, 0.004], [1.05, 0.04]),
    )
    i0_co2, aeei_co2 = float(rc.x[0]), float(rc.x[1])
    co2_h = 2.0 / aeei_co2

    mult_ch4 = 1.0 - p["ch4_max_abate"] * (0.15 * p_sig_in)
    unab_ch4 = OBS_IN["E_ch4"] / mult_ch4
    rm = least_squares(
        lambda q: q[0] + q[1] * (wg_in - p["gdp_1990"]) - unab_ch4,
        x0=[7.15, 0.040], bounds=([6.5, 0.005], [8.0, 0.15]),
    )
    e0_ch4, k_ch4 = float(rm.x[0]), float(rm.x[1])

    mult_n2o = 1.0 - p["n2o_max_abate"] * (0.15 * p_sig_in)
    unab_n2o = OBS_IN["E_n2o"] / mult_n2o
    rn = least_squares(
        lambda q: q[0] + q[1] * (wg_in - p["gdp_1990"]) - unab_n2o,
        x0=[2.25, 0.013], bounds=([1.9, 0.002], [2.6, 0.05]),
    )
    e0_n2o, k_n2o = float(rn.x[0]), float(rn.x[1])

    pp = dict(
        p,
        i0_co2=i0_co2, co2_aeei_horizon=co2_h,
        E0_ch4=e0_ch4, k_ch4=k_ch4,
        E0_n2o=e0_n2o, k_n2o=k_n2o,
    )
    stats = {
        "i0_co2": i0_co2, "aeei_co2": aeei_co2, "co2_aeei_horizon": co2_h,
        "E0_ch4": e0_ch4, "k_ch4": k_ch4,
        "E0_n2o": e0_n2o, "k_n2o": k_n2o,
    }
    return pp, stats


def _fast_sim(p: dict[str, float], t_end: float, dt: float = 0.25, H_arr: np.ndarray | None = None, china_ets_on: bool = True):
    Cp = p["C0"] * p["c_perm0_frac"]; Cf = p["C0"] * (1.0 - p["c_perm0_frac"])
    M, H, Hd, A, N, P, F = p["M0"], p["H0"], p["Hd0"], p["A0"], p["xN0"], p["P0"], p["xF0"]
    n = int(round(t_end / dt))
    out_H = np.empty(n + 1); out_N = np.empty(n + 1); out_P = np.empty(n + 1); out_F = np.empty(n + 1); out_E = np.empty(n + 1)
    hdt = 0.5 * dt; sdt = dt / 6.0
    cbam = p["hist_cbam"]; adp = p["hist_adapt"]; crd = p["hist_crowd"]; tr_sh = p["hist_transfer"]
    leak_un = max(0.12, 1.0 - 0.65 * cbam)
    es = p["china_ets_share"] if china_ets_on else 0.0
    ebite = p["china_ets_price_bite"]; estart = p["china_ets_start"]; edur = p["china_ets_dur"]
    C_PI = p["C_PI"]; apC = p["a_perm_C"]; tpC = p["tau_perm_C"]; tfC = p["tau_fast_C"]; ch4_tau = p["ch4_lifetime"]
    ecs = p["ecs_co2"]; tau_H = p["tau_H"]; tau_d = p["tau_deep"]; oex = p["ocean_exch"]
    waer = p["aer_forcing_w"]; td2 = p["aer_desulf_yr"] ** 2; ref_c = p["ref_co2_1990"]
    tip_C = p["tip_C"]; tip_s = p["tip_scale"]; tip_w = p["tip_w"]
    ref_m = p["ref_ch4_co2e"]; ref_n = p["ref_n2o_em"]; w_m = p["ch4_forcing_w"]; w_n = p["n2o_forcing_w"]
    g0 = p["gdp_1990"]; gs = p["gdp_span"]; glin = p["gdp_lin_yr"]; gh2 = p["gdp_half_yr"] ** 2
    sg0 = p["s_gdp_1990"]; sgs = p["s_gdp_span"]; sgh2 = p["s_gdp_half_yr"] ** 2
    i0c = p["i0_co2"]; h_co2 = p["co2_aeei_horizon"]
    E0m = p["E0_ch4"]; km = p["k_ch4"]
    E0n = p["E0_n2o"]; kn = p["k_n2o"]
    mab = p["max_abate"]; lw = p["leak_w"]; cmab = p["ch4_max_abate"]; nmab = p["n2o_max_abate"]
    phalf = p["price_half_norm"]; ptau = p["price_adjust_years"]; psteep = p["price_steepness"]
    pfloor = p["price_floor_norm"]; pmax = p["p_max_norm"]; puw = p["p_urg_w"]; pcb = p["p_cbam_w"]
    pfw = p["p_firm_w"]; pco = p["p_cost_offset"]
    ppio = p["p_pioneer_norm"]; pnic = p["p_niche_scale"]; pent = p["p_entrant_norm"]; pdg = p["p_dilute_gain"]
    mscale = p["mitig_cost_scale"]; cs = p["ch4_cost_scale"]; ns = p["n2o_cost_scale"]
    abg = p["adapt_base_gdp"]; ass = p["adapt_spend_scale"]; acs = p["adapt_capital_gdp_scale"]; alife = p["adapt_life"]
    mask = p["adapt_mask_frac"]; href = p["hazard_ref"]; uh = p["urg_half"]
    cis = p["cbam_incidence_scale"]; sms = p["south_mitig_share"]; sans = p["south_adapt_need_share"]
    sdm = p["south_damage_mult"]; ndm = p["north_damage_mult"]; dgs = p["damage_gdp_scale"]
    ith = p["inequity_threshold"]; ebw = p["equity_backlash_w"]
    lam = p["lam"]; tau_N = p["tau_N"]; tau_F = p["tau_F"]
    kap = p["kappa"]; cnat = p["c_nat"]; gnl = p["gamma_n_leak"]; bl = p["beta_lob"]
    ap = p["alpha_p"]; gl = p["g_learn"]; macc = p["macc"]; cp = p["cit_pref"]; cf = p["c_firm"]; lp = p["leak_p"]

    def rhs(t, cpv, cfv, m, h, hd, a, nn, pp, ff):
        c = cpv + cfv
        u = 0.0 if t <= estart else (1.0 if t >= estart + edur else (t - estart) / edur)
        if u <= 0.5:
            cc = es * 2.0 * u * u; ct = 4.0 * u
        else:
            om = 1.0 - u; cc = es * (1.0 - 2.0 * om * om); ct = 4.0 * om
        cr = es * ct / edur
        upr = (1.0 - nn) / (1.0 - cc) if nn <= 1.0 else 0.0
        neff = nn - (1.0 - ebite) * cc
        if neff < 0.0: neff = 0.0
        ppos = pp if pp > 0.0 else 0.0
        peff = neff * ppos
        psig = peff / (peff + phalf)
        t2 = t * t
        ttg = t * (t + glin)
        wg = g0 + gs * ttg / (ttg + gh2)
        ss = sg0 + sgs * t2 / (t2 + sgh2)
        af = 1.0 + t / h_co2
        uc = wg * i0c / (af * af)
        um = E0m + km * (wg - g0)
        un = E0n + kn * (wg - g0)
        cab = mab * (0.42 * psig + 0.58 * ff)
        mab_f = cmab * (0.15 * psig)
        nab_f = nmab * (0.15 * psig)
        ec = uc * (1.0 - cab + lw * neff * (1.0 - neff) * leak_un)
        em = um * (1.0 - mab_f)
        en = un * (1.0 - nab_f)
        lr = 3.0 * c / (2.0 * C_PI + c)
        ncr = w_m * (m / ref_m) + w_n * (en / ref_n)
        aer = waer * (ec / ref_c) / (1.0 + t2 / td2)
        tip = (c - tip_C) / tip_s if c > tip_C else 0.0
        eqh = ecs * (lr + ncr - aer) + tip_w * tip / (1.0 + tip)
        if H_arr is None:
            he = h
        else:
            pos = t / dt
            i0 = int(pos)
            he = H_arr[-1] if i0 >= len(H_arr) - 1 else H_arr[i0] * (1.0 - (pos - i0)) + H_arr[i0 + 1] * (pos - i0)
        exc = he - href if he > href else 0.0
        felt = exc * (1.0 - mask * a)
        urg = felt / (felt + uh)
        mg = (0.1 * uc * cab * mscale * (0.15 + 0.85 * cab * cab) + 0.1 * um * mab_f * cs * (0.20 + 0.80 * mab_f) + 0.1 * un * nab_f * ns * (0.20 + 0.80 * nab_f)) / wg
        ag = abg + ass * adp * exc * (1.0 - 0.50 * a)
        rev = 0.1 * ec * peff / wg
        cbd = cis * cbam * nn * (1.0 - nn) * (0.35 + ppos)
        tr = tr_sh * (0.25 * rev + cbd)
        si = (sms * mg + sans * ag + cbd - tr) / ss + sdm * dgs * felt
        ni = ((1.0 - sms) * mg + (1.0 - sans) * ag - cbd + tr) / (1.0 - ss) + ndm * dgs * felt
        if si < 0.0: si = 0.0
        if ni < 0.005: ni = 0.005
        ineq = si / ni
        ex_iq = ineq - ith if ineq > ith else 0.0
        ain = (ag / acs) * (1.0 - a)
        aout = a * (1.0 + 0.25 * he) / alife
        cap = 1.0 - 0.90 * crd * a
        if cap < 0.10: cap = 0.10
        pn = kap * urg + (cbam - gnl * leak_un) * nn + bl * (ff - 0.42) - (cnat + 1.15 * crd * a + ebw * ex_iq)
        zn = lam * pn
        sn = 1.0 - 0.5 / (1.0 + zn + zn * zn) if zn >= 0.0 else 0.5 / (1.0 - zn + zn * zn)
        pf = ap * psig * cap + gl * (ff - 0.34) - macc * ff * ff + cp * urg - cf - lp * (0.18 + ff) * (1.0 - neff) * leak_un
        zf = lam * pf
        sf = 1.0 - 0.5 / (1.0 + zf + zf * zf) if zf >= 0.0 else 0.5 / (1.0 - zf + zf * zf)
        dN = (cc + (1.0 - cc) * sn - nn) / tau_N + cr * upr
        dN_pos = dN if dN >= 0.0 else 0.0
        zp = psteep * (puw * urg + pcb * cbam + pfw * ff - pco - 0.35 * crd * a)
        sp = 1.0 - 0.5 / (1.0 + zp + zp * zp) if zp >= 0.0 else 0.5 / (1.0 - zp + zp * zp)
        pbroad = pfloor + (pmax - pfloor) * sp
        pt = (pnic * ppio + nn * pbroad) / (nn + pnic)
        pexc = ppos - pent if ppos > pent else 0.0
        pdil = pdg * (dN_pos / (nn + 0.008)) * pexc
        dP = (pt - pp) / ptau - pdil
        return apC * ec - cpv / tpC, (1.0 - apC) * ec - cfv / tfC, em - m / ch4_tau, (eqh - h - oex * (h - hd)) / tau_H, (h - hd) / tau_d, ain - aout, dN, dP, (sf - ff) / tau_F, ec

    for i in range(n + 1):
        t = i * dt
        out_H[i] = H; out_N[i] = N; out_P[i] = P; out_F[i] = F
        k1 = rhs(t, Cp, Cf, M, H, Hd, A, N, P, F)
        out_E[i] = k1[9]
        if i == n: break
        k2 = rhs(t + hdt, Cp + hdt*k1[0], Cf + hdt*k1[1], M + hdt*k1[2], H + hdt*k1[3], Hd + hdt*k1[4], A + hdt*k1[5], N + hdt*k1[6], P + hdt*k1[7], F + hdt*k1[8])
        k3 = rhs(t + hdt, Cp + hdt*k2[0], Cf + hdt*k2[1], M + hdt*k2[2], H + hdt*k2[3], Hd + hdt*k2[4], A + hdt*k2[5], N + hdt*k2[6], P + hdt*k2[7], F + hdt*k2[8])
        k4 = rhs(t + dt, Cp + dt*k3[0], Cf + dt*k3[1], M + dt*k3[2], H + dt*k3[3], Hd + dt*k3[4], A + dt*k3[5], N + dt*k3[6], P + dt*k3[7], F + dt*k3[8])
        Cp += sdt * ((k1[0] + k4[0]) + 2.0 * (k2[0] + k3[0]))
        Cf += sdt * ((k1[1] + k4[1]) + 2.0 * (k2[1] + k3[1]))
        M += sdt * ((k1[2] + k4[2]) + 2.0 * (k2[2] + k3[2]))
        H += sdt * ((k1[3] + k4[3]) + 2.0 * (k2[3] + k3[3]))
        Hd += sdt * ((k1[4] + k4[4]) + 2.0 * (k2[4] + k3[4]))
        A += sdt * ((k1[5] + k4[5]) + 2.0 * (k2[5] + k3[5]))
        N += sdt * ((k1[6] + k4[6]) + 2.0 * (k2[6] + k3[6]))
        P += sdt * ((k1[7] + k4[7]) + 2.0 * (k2[7] + k3[7]))
        F += sdt * ((k1[8] + k4[8]) + 2.0 * (k2[8] + k3[8]))
    return out_H, out_N, out_P, out_F, out_E


def fit_stage2b(p: dict[str, float], Hs1: tuple[np.ndarray, np.ndarray], use_anchors: bool = True) -> tuple[dict[str, float], dict]:
    dt_f = 0.25
    idx_in_f = [int(round(t / dt_f)) for t in OBS_IN["t"]]
    h_arr = np.interp(np.arange(int(round(25.0 / dt_f)) + 1) * dt_f, Hs1[0], Hs1[1])
    pw = dict(p)

    p_keys = ["p_pioneer_norm", "p_niche_scale", "p_dilute_gain", "p_cost_offset"]
    p_x0 = [0.42, 0.020, 1.5, 0.95]
    p_lb = [0.28, 0.005, 0.4, 0.50]
    p_ub = [0.52, 0.035, 3.0, 1.05]

    def res_p(q, cur_p):
        pp = dict(cur_p, **dict(zip(p_keys, map(float, q))))
        _, _, pr, _, _ = _fast_sim(pp, 25.0, dt_f, H_arr=h_arr, china_ets_on=False)
        return pr[idx_in_f] - OBS_IN["P"]

    rP = least_squares(lambda q: res_p(q, pw), x0=p_x0, bounds=(p_lb, p_ub), diff_step=1e-3, max_nfev=200)
    pw.update(dict(zip(p_keys, map(float, rP.x))))

    bgt_keys = ["kappa", "c_nat", "alpha_p", "c_firm", "macc"]
    b_x0 = [4.5, 1.50, 2.5, 0.47, 6.5]
    b_lb = [0.5, 0.1, 0.5, -0.3, 2.0]
    b_ub = [8.0, 4.5, 9.0, 2.0, 6.5]

    def res_bgt(q):
        pp = dict(pw, **dict(zip(bgt_keys, map(float, q))))
        _, nn, _, ff, _ = _fast_sim(pp, 25.0, dt_f, H_arr=h_arr, china_ets_on=False)
        parts = [
            (nn[idx_in_f] - OBS_IN["xN"]) / 0.012,
            (ff[idx_in_f] - OBS_IN["xF"]) / 0.005,
        ]
        if use_anchors:
            _, _, _, _, ee = _fast_sim(pp, 60.0, dt_f, H_arr=None, china_ets_on=True)
            parts.append(np.array([(ee[int(round(t / dt_f))] - v) / sd for _, t, v, sd in SYNTH_ANCHORS_BASELINE]))
        return np.concatenate(parts)

    rB = least_squares(res_bgt, x0=b_x0, bounds=(b_lb, b_ub), diff_step=1e-3, max_nfev=200)
    pw.update(dict(zip(bgt_keys, map(float, rB.x))))

    # One refinement pass on price parameters strictly on 1990-2015 P
    rP2 = least_squares(lambda q: res_p(q, pw), x0=rP.x, bounds=(p_lb, p_ub), diff_step=1e-3, max_nfev=200)
    pw.update(dict(zip(p_keys, map(float, rP2.x))))

    b = ms.simulate_rk4(pw, t_end=110.0, dt=DT, china_ets_on=True)
    all_keys = bgt_keys + p_keys
    return pw, {
        "use_anchors": use_anchors,
        "fitted": {k: float(pw[k]) for k in all_keys},
        "cost_bgt": float(rB.cost), "cost_p": float(rP2.cost),
        "nfev_bgt": int(rB.nfev), "nfev_p": int(rP.nfev + rP2.nfev),
        "success": bool(rB.success and rP2.success),
        "base_E2030": float(b["E_co2"][int(round(40.0 / DT))]),
        "base_H2100": float(b["H"][-1]),
        "base_P2024": float(b["P"][int(round(34.0 / DT))]),
        "base_P2100": float(b["P"][-1]),
        "base_mitig2024_pct": float(b["mitig_gdp"][int(round(34.0 / DT))] * 100.0),
        "base_adapt2024_pct": float(b["adapt_gdp"][int(round(34.0 / DT))] * 100.0),
        "base_ineq2024": float(b["inequity"][int(round(34.0 / DT))]),
    }


def evaluate_all(p: dict[str, float], china_ets_on: bool = True) -> dict:
    s = ms.simulate_rk4(p, t_end=34.0, dt=DT, china_ets_on=china_ets_on)
    out = {}
    for k in ["C", "E_co2", "M", "E_ch4", "E_n2o", "H", "xN", "P", "xF"]:
        th_all = ms.theil(s[k][IDX_ALL], OBS_ALL[k])
        th_in = ms.theil(s[k][IDX_IN], OBS_IN[k])
        th_no0 = ms.theil(s[k][IDX_NO0], OBS_NO0[k])
        th_oos = ms.theil(s[k][IDX_OOS], OBS_OOS[k])
        out[k] = {**th_all, "in_rmse": th_in["rmse"], "in_no_t0_rmse": th_no0["rmse"],
                  "oos_rmse": th_oos["rmse"], "oos_r": th_oos["r"],
                  "sim2024": float(s[k][IDX_ALL[-1]]), "obs2024": float(OBS_ALL[k][-1])}
    return out


def main() -> None:
    p0 = base_params()
    p_m, s0 = fit_stage0_macro(p0)
    print("Stage 0 macro:", json.dumps(s0, indent=2))
    p_p, s1, Hs1 = fit_stage1_phys(p_m)
    print("Stage 1 multi-gas phys:", json.dumps(s1, indent=2))
    p_d, s2a = fit_stage2a_demand(p_p)
    print("Stage 2A demand:", json.dumps(s2a, indent=2))
    p3, s2b = fit_stage2b(p_d, Hs1, use_anchors=True)
    print("Stage 2B (anchored):", json.dumps(s2b, indent=2))
    _, s2b_no = fit_stage2b(p_d, Hs1, use_anchors=False)
    print("Stage 2B (no anchors):", json.dumps(s2b_no, indent=2))

    eval_on = evaluate_all(p3, True)
    eval_off = evaluate_all(p3, False)
    payload = {
        "model_version": ms.MODEL_VERSION,
        "input_hashes": {
            "observed_1990_2024_csv": ms.sha256_file(ms.OBS_ALL_CSV),
            "macro_equity_csv": ms.sha256_file(ms.MACRO_CSV),
            "provenance_ledger_json": ms.sha256_file(ms.PROVENANCE_JSON),
        },
        "params": p3,
        "stage0_macro": s0, "stage1_phys": s1, "stage2a_demand": s2a,
        "stage2b_anchored": s2b, "stage2b_no_anchors": s2b_no,
        "eval_coupled_with_china_ets": eval_on,
        "eval_coupled_no_china_ets": eval_off,
    }
    ms.CALIB_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\nCoupled WITH China ETS (9 primary series):")
    for k in ["C", "E_co2", "M", "E_ch4", "E_n2o", "H", "xN", "P", "xF"]:
        d = eval_on[k]
        print(f"  {k:6s}: in={d['in_rmse']:.4f} oos={d['oos_rmse']:.4f} oos_r={d['oos_r']:+.3f} U={d['U']:.4f} sim24={d['sim2024']:.4f} obs24={d['obs2024']:.4f}")


if __name__ == "__main__":
    main()
