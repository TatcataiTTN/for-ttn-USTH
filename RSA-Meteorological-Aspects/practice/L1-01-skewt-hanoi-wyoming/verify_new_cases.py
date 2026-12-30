#!/usr/bin/env python3
"""2-independent-method verification of the one DERIVED quantity computed from the 3 new real
Hanoi soundings (yagi_flood_2024-09-11, heatwave_2023-05-17, pleasant_2023-11-01): surface-based
CAPE. (Surface T/Td/RH printed by fetch_and_plot.py are direct readings off the real CSV, not
derived, so they do not need a second method -- see 03-data-verification-workflow.md.)

Method A: hand-rolled parcel ascent using the exact same Bolton (1980) saturation-vapor-pressure
formula, LCL root-find, and moist-adiabatic-lapse-rate ODE (scipy solve_ivp) already written and
cross-checked against MetPy in data/verify/verify_lecture1.py section 6 -- reused here verbatim,
not reinvented -- then integrated for buoyancy over the sounding's own real geopotential heights.
Method B: MetPy's library function metpy.calc.surface_based_cape_cin on the same CSV.

Run: python3 verify_new_cases.py
"""
import os
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import metpy.calc as mpcalc
from metpy.units import units

HERE = os.path.dirname(__file__)
DATA_DIR = os.path.join(HERE, "data")

Rd = 287.05    # J/(kg K)
Rd_cp = 0.2854
Lv = 2.501e6   # J/kg
cp = 1004.0    # J/(kg K)
epsilon = 0.622
g = 9.81       # m/s^2

CASES = ["yagi_flood_2024-09-11", "heatwave_2023-05-17", "pleasant_2023-11-01"]


def es_bolton_hpa(T_c):
    return 6.112 * np.exp(17.67 * T_c / (T_c + 243.5))


def ws_from_T_p(T_c, p_hpa):
    es = es_bolton_hpa(T_c)
    return 0.622 * es / (p_hpa - es)  # kg/kg


def moist_adiabat_rhs(p, T):
    Tk = T[0]
    es = es_bolton_hpa(Tk - 273.15)
    ws = epsilon * es / (p - es)
    num = Rd * Tk + Lv * ws
    den = p * (cp + (Lv ** 2 * ws * epsilon) / (Rd * Tk ** 2))
    return [num / den]


def cape_manual(p_hpa, T_c, Td_c, z_m):
    """Method A: hand-rolled surface-based parcel ascent + buoyancy integral over real heights."""
    P0, T0_c, Td0_c = p_hpa[0], T_c[0], Td_c[0]
    T0_k, Td0_k = T0_c + 273.15, Td0_c + 273.15
    w_parcel = ws_from_T_p(Td0_c, P0)  # kg/kg, conserved below LCL

    def T_dry_adiabat_c(p):
        return (T0_k * (p / P0) ** Rd_cp) - 273.15

    def ws_minus_wparcel(p):
        return ws_from_T_p(T_dry_adiabat_c(p), p) - w_parcel

    # guard: if already (near-)saturated at surface (fog/flood cases, T0-Td0 < 0.3 C), LCL is
    # at the surface -- ws_minus_wparcel(P0) is then ~0 and brentq has no valid sign-change
    # bracket, so this must be handled as a special case rather than left to the root-finder.
    if T0_c - Td0_c < 0.3:
        P_lcl, T_lcl_c = P0, T0_c
    else:
        P_lcl = brentq(ws_minus_wparcel, min(p_hpa) + 1, P0)
        T_lcl_c = T_dry_adiabat_c(P_lcl)
    T_lcl_k = T_lcl_c + 273.15

    P_top = max(min(p_hpa), 100.0)
    sol = solve_ivp(moist_adiabat_rhs, [P_lcl, P_top], [T_lcl_k], method='RK45',
                     rtol=1e-9, atol=1e-9, dense_output=True)

    Tv_env = (T_c + 273.15) * (1 + 0.61 * (ws_from_T_p(Td_c, p_hpa)))  # env Tv from real T,Td
    Tv_parcel = np.empty_like(p_hpa, dtype=float)
    for i, p in enumerate(p_hpa):
        if p >= P_lcl:
            Tp_c = T_dry_adiabat_c(p)
            w = w_parcel
        else:
            Tp_k = float(sol.sol(p)[0])
            Tp_c = Tp_k - 273.15
            w = ws_from_T_p(Tp_c, p)
        Tv_parcel[i] = (Tp_c + 273.15) * (1 + 0.61 * w)

    order = np.argsort(z_m)
    z_s, Tve_s, Tvp_s = z_m[order], Tv_env.values[order] if hasattr(Tv_env, 'values') else Tv_env[order], Tv_parcel[order]
    buoy = g * (Tvp_s - Tve_s) / Tve_s
    pos = np.clip(buoy, 0, None)
    # only count positive buoyancy at/above the LCL height (exclude any spurious low-level noise)
    p_s = p_hpa[order] if not hasattr(p_hpa, 'values') else p_hpa.values[order]
    above_lcl = p_s <= P_lcl + 1.0
    cape = float(np.trapz(np.where(above_lcl, pos, 0.0), z_s))
    return cape, P_lcl, T_lcl_c


def main():
    out_lines = [
        "CAPE cross-check for the 3 new real Hanoi (48820) soundings -- 2 independent methods.",
        "Method A: hand-rolled parcel ascent (Bolton 1980 e_s + LCL root-find + moist-adiabat",
        "  ODE via scipy solve_ivp) -- the SAME functions already cross-checked against MetPy",
        "  in data/verify/verify_lecture1.py section 6 -- integrated for buoyancy over the",
        "  sounding's own real geopotential heights (direct CSV column, not computed).",
        "Method B: MetPy library metpy.calc.surface_based_cape_cin on the same CSV.",
        "",
    ]
    for slug in CASES:
        path = os.path.join(DATA_DIR, f"{slug}.csv")
        df = pd.read_csv(path)
        df.columns = [c.strip() for c in df.columns]
        df = df.dropna(subset=["pressure_hPa", "temperature_C", "dew point temperature_C",
                                "geopotential height_m"])
        df = df.sort_values("pressure_hPa", ascending=False).reset_index(drop=True)

        p = df["pressure_hPa"].values.astype(float)
        T = df["temperature_C"].values.astype(float)
        Td = df["dew point temperature_C"].values.astype(float)
        z = df["geopotential height_m"].values.astype(float)

        cape_A, p_lcl, t_lcl = cape_manual(p, T, Td, z)

        p_u = p * units.hPa
        T_u = T * units.degC
        Td_u = Td * units.degC
        cape_B, cin_B = mpcalc.surface_based_cape_cin(p_u, T_u, Td_u)
        cape_B = cape_B.to('J/kg').magnitude
        cin_B = cin_B.to('J/kg').magnitude

        line = (f"{slug}: LCL~{p_lcl:.0f}hPa/{t_lcl:.1f}C | "
                f"CAPE Method A (hand-rolled)={cape_A:.0f} J/kg | "
                f"CAPE Method B (MetPy)={cape_B:.0f} J/kg, CIN(MetPy)={cin_B:.0f} J/kg")
        print(line)
        out_lines.append(line)

    out_path = os.path.join(DATA_DIR, "verify_new_cases.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines) + "\n")
    print(f"\nwrote {out_path}")


if __name__ == "__main__":
    main()
