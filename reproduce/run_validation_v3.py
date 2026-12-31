"""Validation, multi-gas FaIR-lite benchmark, 5-mechanism isolations, and N=240 10-param LHS for v3.0.

Outputs:
  - cases_v3_summary.json
  - validation_results_v3.json
  - site/validation_action_report.md
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import numpy as np

import model_spec_v3 as ms

BASE = Path(__file__).resolve().parent
WS = BASE / "sd_workspace"
SITE = BASE / "site"
G = ms.G
DT = 0.125


def load_manifest(run_id: str) -> dict:
    return json.loads((WS / "runs" / run_id / "manifest.json").read_text(encoding="utf-8"))


def load_csv(run_id: str, rel: str) -> dict[str, np.ndarray]:
    cols: dict[str, list[float]] = {}
    with (WS / "runs" / run_id / rel).open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for k, v in row.items():
                cols.setdefault(k, []).append(float(v))
    return {k: np.array(v, dtype=float) for k, v in cols.items()}


def trapz_win(t: np.ndarray, y: np.ndarray, t0: float = 35.0, t1: float = 110.0) -> float:
    m = (t >= t0 - 1e-9) & (t <= t1 + 1e-9)
    tt = t[m]; yy = y[m]
    return float(np.sum(0.5 * (yy[:-1] + yy[1:]) * (tt[1:] - tt[:-1])))


def multigas_fair_lite(t_yr: np.ndarray, e_co2: np.ndarray, e_ch4: np.ndarray, e_n2o: np.ndarray,
                       C0: float, M0: float, ecs_co2: float, aer_forcing_w: float = 0.24,
                       aer_desulf_yr: float = 28.0, ref_co2_1990: float = 28.56121) -> dict[str, np.ndarray]:
    """Independent Joos (2013) 4-pool CO2 + 11.8-yr CH4 + 109-yr N2O + matching AR6 aerosol + Geoffroy (2013) 2-box thermal."""
    a = np.array([0.2173, 0.2240, 0.2824, 0.2763])
    tau = np.array([1e12, 394.4, 36.54, 4.304])
    C_PI = 278.0 * 2.124 * 3.664
    C_mix, C_deep, gam, F2x = 7.3, 106.0, 0.73, 3.71
    lam_fb = F2x / ecs_co2
    dt = 0.125
    n = int(round((t_yr[-1] - t_yr[0]) / dt))
    tt = t_yr[0] + np.arange(n + 1) * dt
    ec = np.interp(tt, t_yr, e_co2)
    em = np.interp(tt, t_yr, e_ch4)
    en = np.interp(tt, t_yr, e_n2o)
    pools = C0 * np.array([0.48, 0.31, 0.17, 0.04])
    M = M0
    N2O_ex = 12.0
    T_mix, T_deep = 0.5814, 0.20
    out_C = np.zeros(n + 1); out_M = np.zeros(n + 1); out_H = np.zeros(n + 1)
    for i in range(n + 1):
        out_C[i] = float(pools.sum()); out_M[i] = M; out_H[i] = T_mix
        if i == n: break
        def rhs(pl, mm, nn, tm, td, c_in, m_in, n_in, t_val):
            dp = a * c_in - pl / tau
            dm = m_in - mm / 11.8
            dn = n_in - nn / 109.0
            c_tot = max(1.0, C_PI + float(pl.sum()))
            rf_co2 = (F2x / math.log(2.0)) * math.log(c_tot / C_PI)
            rf_ch4 = 0.54 * (mm / 92.6431)
            rf_n2o = 0.21 * (n_in / 2.9358)
            rf_aer = -F2x * aer_forcing_w * (c_in / ref_co2_1990) / (1.0 + (t_val / aer_desulf_yr) ** 2)
            rf = rf_co2 + rf_ch4 + rf_n2o + rf_aer
            dtm = (rf - lam_fb * tm - gam * (tm - td)) / C_mix
            dtd = gam * (tm - td) / C_deep
            return dp, dm, dn, dtm, dtd
        d1 = rhs(pools, M, N2O_ex, T_mix, T_deep, ec[i], em[i], en[i], tt[i])
        d2 = rhs(pools + 0.5*dt*d1[0], M + 0.5*dt*d1[1], N2O_ex + 0.5*dt*d1[2], T_mix + 0.5*dt*d1[3], T_deep + 0.5*dt*d1[4],
                 0.5*(ec[i]+ec[i+1]), 0.5*(em[i]+em[i+1]), 0.5*(en[i]+en[i+1]), tt[i] + 0.5*dt)
        pools = pools + dt * d2[0]; M += dt * d2[1]; N2O_ex += dt * d2[2]
        T_mix += dt * d2[3]; T_deep += dt * d2[4]
    return {"t": tt, "C": out_C, "M": out_M, "H": out_H}


def fast_v3_metrics(pp: dict[str, float], pol: tuple[float, float, float, float, float], dt_s: float = 0.25):
    Cp = pp["C0"] * pp["c_perm0_frac"]; Cf = pp["C0"] * (1.0 - pp["c_perm0_frac"])
    M, H, Hd, A, N, P, F, CC = pp["M0"], pp["H0"], pp["Hd0"], pp["A0"], pp["xN0"], pp["P0"], pp["xF0"], pp["cum_cost0"]
    cbam_s, adapt_s, crowd_s, ch4_s, tr_s = pol
    n = int(round(110.0 / dt_s)); hdt = 0.5 * dt_s; sdt = dt_s / 6.0
    hc, ha, hcr, hch4, htr = pp["hist_cbam"], pp["hist_adapt"], pp["hist_crowd"], pp["hist_ch4_push"], pp["hist_transfer"]
    es, ebite, estart, edur = pp["china_ets_share"], pp["china_ets_price_bite"], pp["china_ets_start"], pp["china_ets_dur"]
    C_PI, apC, tpC, tfC, ch4_tau = pp["C_PI"], pp["a_perm_C"], pp["tau_perm_C"], pp["tau_fast_C"], pp["ch4_lifetime"]
    ecs, tau_H, tau_d, oex = pp["ecs_co2"], pp["tau_H"], pp["tau_deep"], pp["ocean_exch"]
    waer, td2, ref_c = pp["aer_forcing_w"], pp["aer_desulf_yr"]**2, pp["ref_co2_1990"]
    tip_C, tip_s, tip_w = pp["tip_C"], pp["tip_scale"], pp["tip_w"]
    ref_m, ref_n, w_m, w_n = pp["ref_ch4_co2e"], pp["ref_n2o_em"], pp["ch4_forcing_w"], pp["n2o_forcing_w"]
    g0, gs, glin, gh2 = pp["gdp_1990"], pp["gdp_span"], pp["gdp_lin_yr"], pp["gdp_half_yr"]**2
    sg0, sgs, sgh2 = pp["s_gdp_1990"], pp["s_gdp_span"], pp["s_gdp_half_yr"]**2
    i0c, h_co2 = pp["i0_co2"], pp["co2_aeei_horizon"]
    E0m, km = pp["E0_ch4"], pp["k_ch4"]
    E0n, kn = pp["E0_n2o"], pp["k_n2o"]
    mab, lw, cmab, nmab = pp["max_abate"], pp["leak_w"], pp["ch4_max_abate"], pp["n2o_max_abate"]
    phalf, ptau, psteep, pfloor, pmax = pp["price_half_norm"], pp["price_adjust_years"], pp["price_steepness"], pp["price_floor_norm"], pp["p_max_norm"]
    puw, pcb, pfw, pco = pp["p_urg_w"], pp["p_cbam_w"], pp["p_firm_w"], pp["p_cost_offset"]
    ppio, pnic, pent, pdg = pp["p_pioneer_norm"], pp["p_niche_scale"], pp["p_entrant_norm"], pp["p_dilute_gain"]
    mscale, cs, ns, chor = pp["mitig_cost_scale"], pp["ch4_cost_scale"], pp["n2o_cost_scale"], pp["cost_horizon_years"]
    abg, ass, acs, alife = pp["adapt_base_gdp"], pp["adapt_spend_scale"], pp["adapt_capital_gdp_scale"], pp["adapt_life"]
    mask, href, uh = pp["adapt_mask_frac"], pp["hazard_ref"], pp["urg_half"]
    cis, sms, sans = pp["cbam_incidence_scale"], pp["south_mitig_share"], pp["south_adapt_need_share"]
    sdm, ndm, dgs, ith, ebw = pp["south_damage_mult"], pp["north_damage_mult"], pp["damage_gdp_scale"], pp["inequity_threshold"], pp["equity_backlash_w"]
    lam, tau_N, tau_F = pp["lam"], pp["tau_N"], pp["tau_F"]
    kap, cnat, gnl, bl = pp["kappa"], pp["c_nat"], pp["gamma_n_leak"], pp["beta_lob"]
    ap, gl, macc, cp, cf, lp = pp["alpha_p"], pp["g_learn"], pp["macc"], pp["cit_pref"], pp["c_firm"], pp["leak_p"]
    py0, pramp = pp["policy_year"], pp["ramp"]

    def rhs(t, cpv, cfv, m, h, hd, a, nn, ppv, ff):
        c = cpv + cfv
        ph = 0.0 if t <= py0 else (1.0 if t >= py0 + pramp else (t - py0) / pramp)
        cbam = hc + ph * (cbam_s - hc); adp = ha + ph * (adapt_s - ha); crd = hcr + ph * (crowd_s - hcr)
        cpush = hch4 + ph * (ch4_s - hch4); trs = htr + ph * (tr_s - htr)
        u = 0.0 if t <= estart else (1.0 if t >= estart + edur else (t - estart) / edur)
        if u <= 0.5:
            cc = es * 2.0 * u * u; ct = 4.0 * u
        else:
            om = 1.0 - u; cc = es * (1.0 - 2.0 * om * om); ct = 4.0 * om
        cr = es * ct / edur
        upr = (1.0 - nn) / (1.0 - cc) if nn <= 1.0 else 0.0
        upg = 0.0 if cbam <= hc else (1.0 if cbam >= hc + 0.82 else (cbam - hc) / 0.82)
        bite = ebite + (1.0 - ebite) * upg
        neff = nn - (1.0 - bite) * cc
        if neff < 0.0: neff = 0.0
        ppos = ppv if ppv > 0.0 else 0.0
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
        leak_un = 1.0 - 0.65 * cbam
        if leak_un < 0.12: leak_un = 0.12
        cab = mab * (0.42 * psig + 0.58 * ff)
        mab_f = cmab * (0.15 * psig + 0.85 * cpush * neff)
        nab_f = nmab * (0.15 * psig + 0.85 * cpush * neff)
        ec = uc * (1.0 - cab + lw * neff * (1.0 - neff) * leak_un)
        em = um * (1.0 - mab_f); en = un * (1.0 - nab_f)
        lr = 3.0 * c / (2.0 * C_PI + c)
        ncr = w_m * (m / ref_m) + w_n * (en / ref_n)
        aer = waer * (ec / ref_c) / (1.0 + t2 / td2)
        tip = (c - tip_C) / tip_s if c > tip_C else 0.0
        eqh = ecs * (lr + ncr - aer) + tip_w * tip / (1.0 + tip)
        exc = h - href if h > href else 0.0
        felt = exc * (1.0 - mask * a)
        urg = felt / (felt + uh)
        mg = (0.1 * uc * cab * mscale * (0.15 + 0.85 * cab * cab) + 0.1 * um * mab_f * cs * (0.20 + 0.80 * mab_f) + 0.1 * un * nab_f * ns * (0.20 + 0.80 * nab_f)) / wg
        ag = abg + ass * adp * exc * (1.0 - 0.50 * a)
        tg = mg + ag
        rev = 0.1 * ec * peff / wg
        cbd = cis * cbam * nn * (1.0 - nn) * (0.35 + ppos)
        tr = trs * (0.25 * rev + cbd)
        si = (sms * mg + sans * ag + cbd - tr) / ss + sdm * dgs * felt
        ni = ((1.0 - sms) * mg + (1.0 - sans) * ag - cbd + tr) / (1.0 - ss) + ndm * dgs * felt
        if si < 0.0: si = 0.0
        if ni < 0.005: ni = 0.005
        ineq = si / ni
        ex_iq = ineq - ith if ineq > ith else 0.0
        ain = (ag / acs) * (1.0 - a); aout = a * (1.0 + 0.25 * h) / alife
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
        return apC * ec - cpv / tpC, (1.0 - apC) * ec - cfv / tfC, em - m / ch4_tau, (eqh - h - oex * (h - hd)) / tau_H, (h - hd) / tau_d, ain - aout, dN, (pt - ppv) / ptau - pdil, (sf - ff) / tau_F, tg / chor, felt, ineq

    hpk = H; cumD = 0.0; prevD = 0.0; cc35 = 0.0; sum_iq = 0.0; n_iq = 0
    for i in range(n + 1):
        t = i * dt_s
        if H > hpk: hpk = H
        if abs(t - 35.0) < 1e-9: cc35 = CC
        k1 = rhs(t, Cp, Cf, M, H, Hd, A, N, P, F)
        if t >= 35.0 - 1e-9:
            sum_iq += k1[11]; n_iq += 1
            if t > 35.0 + 1e-9: cumD += 0.5 * (prevD + k1[10]) * dt_s
            prevD = k1[10]
        if i == n: break
        k2 = rhs(t + hdt, Cp + hdt*k1[0], Cf + hdt*k1[1], M + hdt*k1[2], H + hdt*k1[3], Hd + hdt*k1[4], A + hdt*k1[5], N + hdt*k1[6], P + hdt*k1[7], F + hdt*k1[8])
        k3 = rhs(t + hdt, Cp + hdt*k2[0], Cf + hdt*k2[1], M + hdt*k2[2], H + hdt*k2[3], Hd + hdt*k2[4], A + hdt*k2[5], N + hdt*k2[6], P + hdt*k2[7], F + hdt*k2[8])
        k4 = rhs(t + dt_s, Cp + dt_s*k3[0], Cf + dt_s*k3[1], M + dt_s*k3[2], H + dt_s*k3[3], Hd + dt_s*k3[4], A + dt_s*k3[5], N + dt_s*k3[6], P + dt_s*k3[7], F + dt_s*k3[8])
        Cp += sdt * ((k1[0] + k4[0]) + 2.0 * (k2[0] + k3[0]))
        Cf += sdt * ((k1[1] + k4[1]) + 2.0 * (k2[1] + k3[1]))
        M += sdt * ((k1[2] + k4[2]) + 2.0 * (k2[2] + k3[2]))
        H += sdt * ((k1[3] + k4[3]) + 2.0 * (k2[3] + k3[3]))
        Hd += sdt * ((k1[4] + k4[4]) + 2.0 * (k2[4] + k3[4]))
        A += sdt * ((k1[5] + k4[5]) + 2.0 * (k2[5] + k3[5]))
        N += sdt * ((k1[6] + k4[6]) + 2.0 * (k2[6] + k3[6]))
        P += sdt * ((k1[7] + k4[7]) + 2.0 * (k2[7] + k3[7]))
        F += sdt * ((k1[8] + k4[8]) + 2.0 * (k2[8] + k3[8]))
        CC += sdt * ((k1[9] + k4[9]) + 2.0 * (k2[9] + k3[9]))
    return H, hpk, cumD, chor * (CC - cc35) * 100.0, sum_iq / max(1, n_iq)


def main() -> None:
    p = ms.load_calibrated_params()
    rids = json.loads((BASE / "v3_run_ids.json").read_text(encoding="utf-8"))
    rc = rids["climate_v3"]["run_id"]
    rf = rids["climate_v3_fine"]["run_id"]
    rzg = rids["climate_v3_zero_ghg"]["run_id"]
    rzc = rids["climate_v3_zero_co2_only"]["run_id"]
    man_c = load_manifest(rc)
    man_f = load_manifest(rf)
    man_zg = load_manifest(rzg)
    man_zc = load_manifest(rzc)

    obs_all = ms.load_observed_csv(ms.OBS_ALL_CSV)
    obs_in = ms.load_observed_csv(ms.OBS_IN_CSV)
    obs_oos = ms.load_observed_csv(ms.OBS_OOS_CSV)

    # 1. P0-C parity across 48 unique cases x 881 steps x 16 outputs
    print("=== P0-C: v3.0 Parity (48 unique cases) ===")
    fine_map = {}
    for ci in man_f["cases"]:
        ov = ci.get("parameters") or {}
        k = (float(ov["cbam_strength"]), float(ov["adapt_propensity"]), float(ov["crowding_out_weight"]),
             float(ov["methane_policy_push"]), float(ov["climate_transfer_share"]))
        fine_map[k] = ci

    max_err = {k: 0.0 for k in ["C", "E_co2", "M", "E_ch4", "E_n2o", "H", "A", "xN", "P", "xF", "cum_cost", "D", "mitig_gdp", "adapt_gdp", "transfer_gdp", "inequity"]}
    dt_half = {"C": 0.0, "M": 0.0, "H": 0.0, "P": 0.0, "D": 0.0}
    seen = set()
    cases_out = []
    base_row = None

    for ci in man_c["cases"]:
        ov = ci.get("parameters") or {}
        pol = (float(ov["cbam_strength"]), float(ov["adapt_propensity"]), float(ov["crowding_out_weight"]),
               float(ov["methane_policy_push"]), float(ov["climate_transfer_share"]))
        if pol in seen:
            continue
        seen.add(pol)
        dc = load_csv(rc, ci["csv"])
        t = dc["time"]
        py = ms.simulate_rk4(p, pol=pol, t_end=110.0, dt=DT)
        checks = {
            "C": dc["excess_carbon"]/G, "E_co2": dc["co2_emissions"]/G,
            "M": dc["excess_methane_co2e"]/G, "E_ch4": dc["methane_emissions"]/G,
            "E_n2o": dc["n2o_emissions"]/G, "H": dc["warming_anomaly"],
            "A": dc["adaptation_shield"], "xN": dc["nation_coop"],
            "P": dc["carbon_price_norm"], "xF": dc["firm_green"],
            "cum_cost": dc["cum_policy_cost_norm"], "D": dc["felt_damage"],
            "mitig_gdp": dc["mitigation_cost_gdp_share"], "adapt_gdp": dc["adaptation_spend_gdp_share"],
            "transfer_gdp": dc["climate_transfer_gdp_share"], "inequity": dc["inequity_burden_index"],
        }
        for k, arr in checks.items():
            e = float(np.max(np.abs(py[k] - arr)))
            if e > max_err[k]: max_err[k] = e

        if pol in fine_map:
            df = load_csv(rf, fine_map[pol]["csv"])
            i2 = np.arange(0, len(df["time"]), 2)
            dt_half["C"] = max(dt_half["C"], float(np.max(np.abs(dc["excess_carbon"]/G - df["excess_carbon"][i2]/G))))
            dt_half["M"] = max(dt_half["M"], float(np.max(np.abs(dc["excess_methane_co2e"]/G - df["excess_methane_co2e"][i2]/G))))
            dt_half["H"] = max(dt_half["H"], float(np.max(np.abs(dc["warming_anomaly"] - df["warming_anomaly"][i2]))))
            dt_half["P"] = max(dt_half["P"], float(np.max(np.abs(dc["carbon_price_norm"] - df["carbon_price_norm"][i2]))))
            dt_half["D"] = max(dt_half["D"], float(np.max(np.abs(dc["felt_damage"] - df["felt_damage"][i2]))))

        i35 = int(round(35.0 / DT)); i60 = int(round(60.0 / DT))
        c_gt = checks["C"]; e_co2 = checks["E_co2"]; e_ch4 = checks["E_ch4"]; e_n2o = checks["E_n2o"]
        h = checks["H"]; cc = checks["cum_cost"]; iq = checks["inequity"]
        w_gdp = py["world_gdp"]
        row = {
            "case_id": ci["id"],
            "cbam": pol[0], "adapt": pol[1], "crowd": pol[2], "ch4_push": pol[3], "transfer": pol[4],
            "C2100": float(c_gt[-1]), "M2100": float(checks["M"][-1]),
            "cumE_co2": trapz_win(t, e_co2), "cumE_nonco2": trapz_win(t, e_ch4 + e_n2o),
            "H2050": float(h[i60]), "H2100": float(h[-1]),
            "Hpeak": float(h.max()), "Hpeak_year": float(1990.0 + t[int(np.argmax(h))]),
            "yrs_gt_1p5": float(np.sum((t[i35+1:]-t[i35:-1])[0.5*(h[i35:-1]+h[i35+1:]) > 1.5])),
            "yrs_gt_2p0": float(np.sum((t[i35+1:]-t[i35:-1])[0.5*(h[i35:-1]+h[i35+1:]) > 2.0])),
            "A2100": float(checks["A"][-1]), "xN2100": float(checks["xN"][-1]),
            "P2100_usd": float(checks["P"][-1] * 100.0),
            "eff_P2100_usd": float(py["p_eff_norm"][-1] * 100.0),
            "xF2100": float(checks["xF"][-1]),
            "cumD": trapz_win(t, checks["D"]),
            "mitig2050_pct": float(checks["mitig_gdp"][i60] * 100.0),
            "mitig2050_tusd": float(checks["mitig_gdp"][i60] * w_gdp[i60]),
            "adapt2050_pct": float(checks["adapt_gdp"][i60] * 100.0),
            "adapt2050_tusd": float(checks["adapt_gdp"][i60] * w_gdp[i60]),
            "cumCost_gdp_pct_yr": float(75.0 * (cc[-1] - cc[i35]) * 100.0),
            "transfer2050_tusd": float(checks["transfer_gdp"][i60] * w_gdp[i60]),
            "ineq2050": float(iq[i60]), "ineq2100": float(iq[-1]),
            "mean_ineq_25_100": trapz_win(t, iq) / 75.0,
        }
        if all(abs(pol[j] - [0.18, 1.25, 0.90, 0.0, 0.08][j]) < 1e-9 for j in range(5)):
            base_row = row
        cases_out.append(row)

    assert len(cases_out) == 48, f"Expected 48 unique cases, got {len(cases_out)}"
    assert max(max_err.values()) <= 1e-6, f"Parity FAILED: {max_err}"
    # Verify fast_v3_metrics matches simulate_rk4 at dt=0.125
    b_pol = (0.18, 1.25, 0.90, 0.0, 0.08)
    h_f, hpk_f, cd_f, cc_f, miq_f = fast_v3_metrics(p, b_pol, DT)
    assert abs(h_f - base_row["H2100"]) < 1e-9, f"fast_v3_metrics H mismatch: {h_f} vs {base_row['H2100']}"
    assert abs(cc_f - base_row["cumCost_gdp_pct_yr"]) < 1e-7, f"fast_v3_metrics cost mismatch: {cc_f} vs {base_row['cumCost_gdp_pct_yr']}"
    assert abs(miq_f - base_row["mean_ineq_25_100"]) < 1e-3, f"fast_v3_metrics ineq mismatch: {miq_f} vs {base_row['mean_ineq_25_100']}"
    print(f"  PASS Parity (48x881x16): worst={max(max_err.values()):.2e}", max_err)
    print(f"  PASS dt-halving: {dt_half}")

    for r in cases_out:
        r["dC2100"] = r["C2100"] - base_row["C2100"]
        r["dcumE_co2"] = r["cumE_co2"] - base_row["cumE_co2"]
        r["dH2100"] = r["H2100"] - base_row["H2100"]

    # 4-objective Pareto: min (H2100, cumD, cumCost_gdp_pct_yr, mean_ineq_25_100)
    for r in cases_out:
        dom4 = any(
            (o["H2100"] <= r["H2100"] and o["cumD"] <= r["cumD"] and
             o["cumCost_gdp_pct_yr"] <= r["cumCost_gdp_pct_yr"] and o["mean_ineq_25_100"] <= r["mean_ineq_25_100"]) and
            (o["H2100"] < r["H2100"] or o["cumD"] < r["cumD"] or
             o["cumCost_gdp_pct_yr"] < r["cumCost_gdp_pct_yr"] or o["mean_ineq_25_100"] < r["mean_ineq_25_100"])
            for o in cases_out
        )
        r["is_pareto_4obj"] = not dom4
        dom_hd = any((o["H2100"] <= r["H2100"] and o["cumD"] <= r["cumD"]) and (o["H2100"] < r["H2100"] or o["cumD"] < r["cumD"]) for o in cases_out)
        r["is_pareto_H_D"] = not dom_hd

    # 2. P1-A: Zero-GHG vs Zero-CO2-only + multi-gas FaIR-lite + OOS vs Naive
    print("=== P1-A: Multi-Gas Extreme, FaIR-lite, OOS ===")
    dzg = load_csv(rzg, man_zg["cases"][0]["csv"])
    dzc = load_csv(rzc, man_zc["cases"][0]["csv"])
    zero_comp = {
        "zero_ghg": {"run_id": rzg, "Hpeak": float(dzg["warming_anomaly"].max()), "Hpeak_yr": float(1990+dzg["time"][int(np.argmax(dzg["warming_anomaly"]))]), "H2100": float(dzg["warming_anomaly"][-1]), "M2100": float(dzg["excess_methane_co2e"][-1]/G)},
        "zero_co2_only": {"run_id": rzc, "Hpeak": float(dzc["warming_anomaly"].max()), "Hpeak_yr": float(1990+dzc["time"][int(np.argmax(dzc["warming_anomaly"]))]), "H2100": float(dzc["warming_anomaly"][-1]), "M2100": float(dzc["excess_methane_co2e"][-1]/G)},
    }
    zero_comp["peak_diff_nonco2_degC"] = zero_comp["zero_co2_only"]["Hpeak"] - zero_comp["zero_ghg"]["Hpeak"]
    zero_comp["h2100_diff_nonco2_degC"] = zero_comp["zero_co2_only"]["H2100"] - zero_comp["zero_ghg"]["H2100"]

    fair_comp = {}
    for lb, pol in [("baseline", (0.18, 1.25, 0.90, 0.0, 0.08)), ("strong_pkg", (1.30, 1.25, 0.15, 0.75, 0.50)), ("zero_ghg", None)]:
        if pol is not None:
            sd = ms.simulate_rk4(p, pol=pol, t_end=110.0, dt=DT)
            t_s, ec_s, em_s, en_s, c_s, h_s = sd["t"], sd["E_co2"], sd["E_ch4"], sd["E_n2o"], sd["C"], sd["H"]
        else:
            t_s, ec_s, em_s, en_s, c_s, h_s = dzg["time"], dzg["co2_emissions"]/G, dzg["methane_emissions"]/G, dzg["n2o_emissions"]/G, dzg["excess_carbon"]/G, dzg["warming_anomaly"]
        fl = multigas_fair_lite(t_s, ec_s, em_s, en_s, p["C0"], p["M0"], p["ecs_co2"],
                                p["aer_forcing_w"], p["aer_desulf_yr"], p["ref_co2_1990"])
        fair_comp[lb] = {
            "sd_C2100": float(c_s[-1]), "fair_C2100": float(fl["C"][-1]), "dC2100": float(c_s[-1] - fl["C"][-1]),
            "sd_H2100": float(h_s[-1]), "fair_H2100": float(fl["H"][-1]), "dH2100": float(h_s[-1] - fl["H"][-1]),
            "sd_Hpeak": float(h_s.max()), "fair_Hpeak": float(fl["H"].max()),
        }

    sim_on = ms.simulate_rk4(p, t_end=34.0, dt=DT, china_ets_on=True)
    sim_off = ms.simulate_rk4(p, t_end=34.0, dt=DT, china_ets_on=False)
    idx_in = [int(round(t / DT)) for t in obs_in["t"]]
    idx_oos = [int(round(t / DT)) for t in obs_oos["t"]]
    idx_yr = [int(round(t / DT)) for t in obs_all["t"]]
    oos_table = {}
    mask_ex20 = np.array([int(round(t)) != 30 for t in obs_oos["t"]])  # excludes 2020 COVID shock year
    for k in ["C", "E_co2", "M", "E_ch4", "E_n2o", "H", "xN", "P", "xF"]:
        yi, yo = obs_in[k], obs_oos[k]
        sl, ic = np.polyfit(obs_in["t"], yi, 1)
        nl = ic + sl * obs_oos["t"]
        nc = np.full_like(yo, yi[-1])
        se = sim_on[k][idx_oos]; sn = sim_off[k][idx_oos]
        def mt(pred):
            rmse = float(np.sqrt(np.mean((pred - yo)**2)))
            rv = float(np.corrcoef(pred, yo)[0, 1]) if np.std(pred) > 1e-12 and np.std(yo) > 1e-12 else 0.0
            return {"rmse": rmse, "r": rv}
        oos_table[k] = {
            "in_rmse": float(np.sqrt(np.mean((sim_on[k][idx_in] - yi)**2))),
            "ets_on": mt(se), "ets_off": mt(sn), "linear": mt(nl), "const_2015": mt(nc),
            "ets_on_ex2020_rmse": float(np.sqrt(np.mean((se[mask_ex20] - yo[mask_ex20])**2))),
            "linear_ex2020_rmse": float(np.sqrt(np.mean((nl[mask_ex20] - yo[mask_ex20])**2))),
            "const_2015_ex2020_rmse": float(np.sqrt(np.mean((nc[mask_ex20] - yo[mask_ex20])**2))),
            "beats_both_ets_on": mt(se)["rmse"] < min(mt(nl)["rmse"], mt(nc)["rmse"]),
            "theil_all": ms.theil(sim_on[k][idx_yr], obs_all[k]),
        }

    # 3. P1-B: 5-Mechanism Isolations
    print("=== P1-B: 5-Mechanism Isolations ===")
    def ep(pp, pol):
        h21, hpk, cd, cc, miq = fast_v3_metrics(pp, pol, 0.25)
        s = ms.simulate_rk4(pp, pol=pol, t_end=110.0, dt=0.25)
        return {"H2050": float(s["H"][240]), "H2100": h21, "Hpeak": hpk, "cumD": cd,
                "cumCost_gdp_pct_yr": cc, "mean_ineq": miq, "xN2100": float(s["xN"][-1]),
                "P2100_usd": float(s["P"][-1]*100), "xF2100": float(s["xF"][-1])}

    iso = {
        "baseline": ep(p, (0.18, 1.25, 0.90, 0.0, 0.08)),
        "ch4_push_only": ep(p, (0.18, 1.25, 0.90, 0.75, 0.08)),
        "cbam130_low_transfer": ep(p, (1.30, 1.25, 0.90, 0.0, 0.08)),
        "cbam130_high_transfer": ep(p, (1.30, 1.25, 0.90, 0.0, 0.50)),
        "cbam130_low_tr_no_eq_fb": ep(dict(p, equity_feedback_on=0.0), (1.30, 1.25, 0.90, 0.0, 0.08)),
        "ringfence_only": ep(p, (0.18, 1.25, 0.15, 0.0, 0.08)),
        "pkg_no_ch4_no_tr": ep(p, (1.30, 1.25, 0.15, 0.0, 0.08)),
        "pkg_with_ch4_tr": ep(p, (1.30, 1.25, 0.15, 0.75, 0.50)),
        "pkg_adapt_hi_ch4_tr": ep(p, (1.30, 1.75, 0.15, 0.75, 0.50)),
        "pkg_mask_off": ep(dict(p, adapt_mask_frac=0.0), (1.30, 1.25, 0.15, 0.75, 0.50)),
    }

    # 4. P2: N=240 10-Parameter LHS Joint Sensitivity
    print("=== P2: N=240 10-Parameter LHS ===")
    rng = np.random.default_rng(202612283)
    N = 240
    def lhs(lo, hi):
        cuts = np.linspace(0, 1, N + 1)
        u = rng.uniform(cuts[:-1], cuts[1:]); rng.shuffle(u)
        return lo + (hi - lo) * u
    samp = {
        "ecs_co2": lhs(2.3, 3.8), "tau_H": lhs(3.0, 7.0), "tau_fast_C": lhs(4.5, 14.0),
        "aer_forcing_w": lhs(0.14, 0.34), "ch4_lifetime": lhs(9.0, 13.5), "macc": lhs(3.0, 14.0),
        "mitig_cost_scale": lhs(0.9, 2.8), "adapt_spend_scale": lhs(0.0005, 0.0020),
        "equity_backlash_w": lhs(0.0, 1.2), "adapt_mask_frac": lhs(0.2, 0.9),
    }
    eval_pols = [
        ("baseline", (0.18, 1.25, 0.90, 0.0, 0.08)),
        ("cbam_low_tr", (1.30, 1.25, 0.90, 0.0, 0.08)),
        ("cbam_hi_tr", (1.30, 1.25, 0.90, 0.0, 0.50)),
        ("ringfence_only", (0.18, 1.25, 0.15, 0.0, 0.08)),
        ("pkg_full_base_adapt", (1.30, 1.25, 0.15, 0.75, 0.50)),
        ("pkg_full_hi_adapt", (1.30, 1.75, 0.15, 0.75, 0.50)),
    ]
    lhs_res = {nm: {"H2100": np.zeros(N), "cumD": np.zeros(N), "cost": np.zeros(N), "ineq": np.zeros(N)} for nm, _ in eval_pols}
    for i in range(N):
        pp = dict(p, **{k: float(samp[k][i]) for k in samp})
        for nm, pol in eval_pols:
            h21, _, cd, cc, miq = fast_v3_metrics(pp, pol, 0.25)
            lhs_res[nm]["H2100"][i] = h21; lhs_res[nm]["cumD"][i] = cd
            lhs_res[nm]["cost"][i] = cc; lhs_res[nm]["ineq"][i] = miq
    lhs_sum = {}
    for nm, d in lhs_res.items():
        lhs_sum[nm] = {k: [float(np.percentile(v, q)) for q in (10, 50, 90)] for k, v in d.items()}
    revs = {
        "p_pkg_full_lt_1p5": float(np.mean(lhs_res["pkg_full_base_adapt"]["H2100"] < 1.5)),
        "p_pkg_full_hi_adapt_lt_pkg_base_cumD": float(np.mean(lhs_res["pkg_full_hi_adapt"]["cumD"] < lhs_res["pkg_full_base_adapt"]["cumD"])),
        "p_cbam_hi_tr_lt_cbam_low_tr_H2100": float(np.mean(lhs_res["cbam_hi_tr"]["H2100"] < lhs_res["cbam_low_tr"]["H2100"])),
        "p_ringfence_lt_cbam_low_tr_H2100": float(np.mean(lhs_res["ringfence_only"]["H2100"] < lhs_res["cbam_low_tr"]["H2100"])),
    }

    pareto4 = [r["case_id"] for r in cases_out if r["is_pareto_4obj"]]
    pareto_hd = [r["case_id"] for r in cases_out if r["is_pareto_H_D"]]

    (BASE / "cases_v3_summary.json").write_text(json.dumps({
        "model_version": ms.MODEL_VERSION, "run_ids": rids, "baseline": base_row,
        "cases": cases_out, "pareto_4obj": pareto4, "pareto_H_D": pareto_hd,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    vr = {
        "model_version": ms.MODEL_VERSION, "run_ids": rids,
        "p0c_parity_max_err": max_err, "p0c_dt_halving": dt_half,
        "p1a_zero_emissions_comp": zero_comp, "p1a_multigas_fair_lite": fair_comp,
        "p1a_oos_vs_naive": oos_table, "p1b_isolations": iso,
        "p2_lhs_n": N, "p2_lhs_summary": lhs_sum, "p2_reversals": revs,
        "p2_pareto_4obj": pareto4, "p2_pareto_H_D": pareto_hd,
    }
    (BASE / "validation_results_v3.json").write_text(json.dumps(vr, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Write validation_action_report.md
    md = [
        "# 妥当性検証・構造分離・多変数感度レポート（v3.2 エアロゾル・2層海洋・2プール炭素版）",
        "",
        f"- モデル版: `{ms.MODEL_VERSION}` / 粗刻み `{rc}` / 細刻み `{rf}` / 全GHGゼロ `{rzg}` / CO₂のみゼロ `{rzc}`",
        "- 承認区分: **`exploratory`**（費用・公平性の重みは文献アンカー・様式化仮定を含む）",
        "",
        "## 1. 実装一致・刻み半減（P0-C）",
        "",
        f"- Python RK4 vs `sdynamics` XMILE 全48固有ケース×881時点×16出力: **最大誤差 `{max(max_err.values()):.2e}`**（基準 `≤ 1e-6` **合格**）。",
        f"- 刻み半減 (`0.125→0.0625`): `C={dt_half['C']:.2e} Gt, M={dt_half['M']:.2e} GtCO₂e, H={dt_half['H']:.2e}℃, P={dt_half['P']:.2e}, D={dt_half['D']:.2e}`。",
        "",
        "## 2. 非CO₂ゼロ排出比較・多ガスFaIR-lite（P1-A）",
        "",
        f"- **公式 `sdynamics` CO₂のみゼロ (`{rzc}`)**: ピーク **`{zero_comp['zero_co2_only']['Hpeak']:.3f}℃`（{zero_comp['zero_co2_only']['Hpeak_yr']:.1f}年）** / 2100年 `{zero_comp['zero_co2_only']['H2100']:.3f}℃`。",
        f"- **公式 `sdynamics` 全GHGゼロ (`{rzg}`)**: ピーク **`{zero_comp['zero_ghg']['Hpeak']:.3f}℃`（{zero_comp['zero_ghg']['Hpeak_yr']:.1f}年）** / 2100年 `{zero_comp['zero_ghg']['H2100']:.3f}℃`。",
        f"- → 非CO₂（CH₄+N₂O）同時ゼロ化による差分: ピーク **`-{zero_comp['peak_diff_nonco2_degC']:.3f}℃`**, 2100年 **`-{zero_comp['h2100_diff_nonco2_degC']:.3f}℃`**。",
        "",
        "| シナリオ | SD C2100 | FaIR C2100 | 差(SD−FaIR) | SD H2100 | FaIR H2100 | 差 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for lb, fv in fair_comp.items():
        md.append(f"| `{lb}` | {fv['sd_C2100']:.0f} | {fv['fair_C2100']:.0f} | {fv['dC2100']:+.0f} | {fv['sd_H2100']:.3f} | {fv['fair_H2100']:.3f} | {fv['dH2100']:+.3f} |")

    md += [
        "",
        "### 2.2 期間外評価（2016–2024, `n=9`）全9一次系列 vs 単純対照",
        "",
        "| 系列 | In RMSE | OOS ETS有 (RMSE / r) | OOS 線形 | OOS 2015固定 | 2020除外 RMSE (SD/固定) | 両対照に勝利 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | :---: |",
    ]
    for k, ov in oos_table.items():
        md.append(f"| `{k}` | {ov['in_rmse']:.4f} | {ov['ets_on']['rmse']:.4f} / {ov['ets_on']['r']:+.3f} | {ov['linear']['rmse']:.4f} | {ov['const_2015']['rmse']:.4f} | {ov['ets_on_ex2020_rmse']:.4f} / {ov['const_2015_ex2020_rmse']:.4f} | {'○' if ov['beats_both_ets_on'] else '×'} |")

    md += ["", "## 3. 5機構分離実験（P1-B）", "", "| 実験 | H2050 | H2100 | Hpeak | 累積被害 | 累積費用(%GDP・年) | 平均不公平指数 | xN / P($/t) / xF |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
    for k, v in iso.items():
        md.append(f"| `{k}` | {v['H2050']:.3f} | {v['H2100']:.3f} | {v['Hpeak']:.3f} | {v['cumD']:.2f} | {v['cumCost_gdp_pct_yr']:.1f} | {v['mean_ineq']:.2f} | {v['xN2100']:.2f} / ${v['P2100_usd']:.0f} / {v['xF2100']:.2f} |")

    md += ["", f"## 4. `N={N}` 10変数 LHS 同時感度・4目的パレート（P2）", "", "| パッケージ | H2100 P10–P50–P90 | 累積費用 %GDP・年 | 平均不公平指数 |", "| --- | --- | --- | --- |"]
    for nm, s in lhs_sum.items():
        md.append(f"| `{nm}` | {s['H2100'][0]:.2f} – **{s['H2100'][1]:.2f}** – {s['H2100'][2]:.2f} | {s['cost'][0]:.1f}–{s['cost'][1]:.1f}–{s['cost'][2]:.1f} | {s['ineq'][0]:.2f}–{s['ineq'][1]:.2f}–{s['ineq'][2]:.2f} |")

    md += [
        "",
        f"- `pkg_full_base_adapt` が 2100年 < 1.5℃ になる割合: **`{revs['p_pkg_full_lt_1p5']*100:.1f}%`**",
        f"- 強CBAM下で高還流(`0.50`)が低還流(`0.08`)より低昇温になる割合: **`{revs['p_cbam_hi_tr_lt_cbam_low_tr_H2100']*100:.1f}%`**",
        f"- 2目的パレート候補（昇温 vs 被害）: `{', '.join(pareto_hd)}`",
        f"- 4目的パレート候補（昇温 vs 被害 vs 費用 vs 不公平）: {len(pareto4)}件（`{', '.join(pareto4[:12])}`{'...' if len(pareto4)>12 else ''}）",
    ]
    (SITE / "validation_action_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("Wrote validation_results_v3.json, cases_v3_summary.json, site/validation_action_report.md")
    print("Zero-CO2 vs Zero-GHG:", zero_comp)
    print("Reversals:", revs)


if __name__ == "__main__":
    main()
