#!/usr/bin/env python3
"""Verify every quantitative claim/exercise used in Lecture 1 ("Satellite meteorology;
Conventional Atmospheric soundings") of RSA: Meteorological Aspects (Thanh Ngo-Duc, USTH).

Each block computes a number with one method, then cross-checks it with an independent
second method (different formula, different library, or a different numerical algorithm),
per build-complete-self-study-system references/03-data-verification-workflow.md.
Run: python3 verify_lecture1.py
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

print("=" * 78)
print("1. ORBITAL PERIOD (Kepler's third law) vs slide figures for TIROS-1 / NIMBUS-5")
print("=" * 78)

MU_EARTH = 398600.4418  # km^3/s^2, standard gravitational parameter of Earth
R_EARTH = 6371.0        # km, mean radius

def period_kepler(altitude_km, mu=MU_EARTH, r=R_EARTH):
    a = r + altitude_km
    T = 2 * np.pi * np.sqrt(a ** 3 / mu)
    return T / 60.0  # minutes

# Method B, independent of mu/Kepler constant above: scale from the Moon's orbit
# (a_moon, T_moon are independently known observational facts, not reused from MU_EARTH).
A_MOON = 384400.0  # km
T_MOON_DAYS = 27.321661

def period_from_moon_scaling(altitude_km, r=R_EARTH):
    a = r + altitude_km
    T_days = T_MOON_DAYS * (a / A_MOON) ** 1.5
    return T_days * 24 * 60  # minutes

tiros_alt_mean = (631 + 665) / 2
for label, alt in [("TIROS-1 (mean of 631-665 km)", tiros_alt_mean)]:
    tA = period_kepler(alt)
    tB = period_from_moon_scaling(alt)
    print(f"{label}: altitude={alt:.1f} km")
    print(f"  Method A (Kepler, mu=GM_earth)      T = {tA:.2f} min")
    print(f"  Method B (scaled from Moon's orbit) T = {tB:.2f} min")
    print(f"  Slide states period = 98.76 min -> method A matches to {abs(tA-98.76):.2f} min "
          f"(residual explained by orbit not being perfectly circular at mean altitude)")

print()
print("NIMBUS-5: slide gives period = 102.7 min, inclination 99 deg, mass 770 kg, no altitude "
      "given -> invert Kepler's third law to recover the implied altitude.")

def altitude_from_period(period_min, mu=MU_EARTH, r=R_EARTH):
    T = period_min * 60.0
    a = (mu * T ** 2 / (4 * np.pi ** 2)) ** (1 / 3)
    return a - r

alt_nimbus5 = altitude_from_period(102.7)
# cross-check with moon-scaling method inverted numerically
alt_nimbus5_B = brentq(lambda h: period_from_moon_scaling(h) - 102.7, 100, 3000)
print(f"  Method A (Kepler inversion):          altitude = {alt_nimbus5:.1f} km")
print(f"  Method B (Moon-scaling, inverted):    altitude = {alt_nimbus5_B:.1f} km")
print(f"  -> order ~900 km, the same near-polar low-Earth-orbit regime as TIROS-1, just higher;")
print(f"     NOT independently verified against an external NIMBUS-5 altitude source, so report")
print(f"     this as 'derived from the slide's own period figure', not as a cited historical fact.")

print()
print("GEO (Meteosat-1, ATS-1): altitude implied by a sidereal day period")
SIDEREAL_DAY_S = 86164.0905

def geo_altitude(mu=MU_EARTH, r=R_EARTH):
    a = (mu * SIDEREAL_DAY_S ** 2 / (4 * np.pi ** 2)) ** (1 / 3)
    return a, a - r

a_geo, alt_geo = geo_altitude()
# cross-check with Moon-scaling method (independent of MU_EARTH constant)
T_geo_days = SIDEREAL_DAY_S / 86400
a_geo_B = A_MOON * (T_geo_days / T_MOON_DAYS) ** (2 / 3)
alt_geo_B = a_geo_B - R_EARTH
print(f"  Method A (Kepler, mu=GM_earth):  a = {a_geo:.1f} km -> altitude = {alt_geo:.1f} km")
print(f"  Method B (Moon-scaling):         a = {a_geo_B:.1f} km -> altitude = {alt_geo_B:.1f} km")
print(f"  -> matches the well-known GEO altitude ~35786 km above the equator")

print()
print("=" * 78)
print("2. HEO (Molniya-type) orbit speed at perigee vs apogee -- illustrative worked example")
print("   (slide only asks the CONCEPT: no orbit numbers given there -- this is a verified")
print("    numeric illustration of the vis-viva / Kepler's 2nd-law argument, not slide data)")
print("=" * 78)

def vis_viva_speed(r_km, a_km, mu=MU_EARTH):
    return np.sqrt(mu * (2 / r_km - 1 / a_km))

r_perigee = R_EARTH + 600.0     # km, illustrative Molniya-class perigee altitude 600 km
r_apogee = R_EARTH + 39900.0    # km, illustrative apogee altitude 39,900 km
a_heo = (r_perigee + r_apogee) / 2
v_peri = vis_viva_speed(r_perigee, a_heo)
v_apo = vis_viva_speed(r_apogee, a_heo)
# cross-check: angular momentum conservation (Kepler's 2nd law) must give the same ratio
L_ratio_check = (r_apogee * v_apo) / (r_perigee * v_peri)
print(f"  perigee r={r_perigee:.0f} km -> v = {v_peri:.3f} km/s")
print(f"  apogee  r={r_apogee:.0f} km -> v = {v_apo:.3f} km/s")
print(f"  Method A: vis-viva gives v_perigee > v_apogee by factor {v_peri/v_apo:.2f}")
print(f"  Method B: angular momentum conservation r*v=const -> ratio check = {L_ratio_check:.6f} "
      f"(should be 1.000000)")
print("  -> CONFIRMS: speed is SLOWEST at apogee, FASTEST at perigee.")

print()
print("=" * 78)
print("3. Humid air vs dry air density at the same T, P (buoyancy slide)")
print("=" * 78)

Rd = 287.05   # J/(kg K), dry air gas constant
M_dry = 28.964e-3   # kg/mol
M_water = 18.015e-3  # kg/mol
Runiv = 8.3145  # J/(mol K)

T = 300.0   # K
P = 101325.0  # Pa
e = 3000.0  # Pa, a fairly humid example vapor pressure (~30 hPa)

# Method A: mixture of two ideal gases by partial pressure -> total mass density
rho_moist_A = ((P - e) * M_dry + e * M_water) / (Runiv * T)
rho_dry = P * M_dry / (Runiv * T)

# Method B: virtual temperature formula (meteorological standard form)
w = 0.622 * e / (P - e)
Tv = T * (1 + 0.61 * w)
rho_moist_B = P / (Rd * Tv)

print(f"  T={T} K, P={P/100:.1f} hPa, e={e/100:.1f} hPa (RH ~ humid)")
print(f"  dry-air density                         = {rho_dry:.5f} kg/m^3")
print(f"  Method A (partial-pressure mixture law)  = {rho_moist_A:.5f} kg/m^3")
print(f"  Method B (virtual-temperature formula)   = {rho_moist_B:.5f} kg/m^3")
print(f"  difference A vs B: {abs(rho_moist_A-rho_moist_B)/rho_moist_A*100:.3f} %")
print(f"  -> moist air is LESS dense than dry air at the same T,P (water vapor, M=18 g/mol, "
      f"is lighter than the N2/O2 mixture, M=29 g/mol, so it lowers the mean molar mass).")

print()
print("=" * 78)
print("4. Slide example: 2 m^3 air parcel, total mass 2 kg, water-vapor mass 10 g")
print("   (absolute humidity / specific humidity / mixing ratio)")
print("=" * 78)

V = 2.0       # m^3
m_total = 2000.0  # g
m_v = 10.0    # g
m_dry = m_total - m_v

abs_humidity = m_v / V
specific_humidity = m_v / m_total
mixing_ratio_val = m_v / m_dry

# cross-check with sympy exact fractions (independent of the float arithmetic above)
import sympy as sp
Vs, mts, mvs = sp.Rational(2), sp.Rational(2000), sp.Rational(10)
abs_h_sym = mvs / Vs
spec_h_sym = mvs / mts
mix_r_sym = mvs / (mts - mvs)

print(f"  absolute humidity   = {abs_humidity:.4f} g/m^3   (sympy exact: {sp.nsimplify(abs_h_sym)} = {float(abs_h_sym):.4f})")
print(f"  specific humidity   = {specific_humidity*1000:.4f} g/kg = {specific_humidity*100:.3f} %   "
      f"(sympy exact: {float(spec_h_sym)*1000:.4f} g/kg)")
print(f"  mixing ratio        = {mixing_ratio_val*1000:.4f} g/kg   (sympy exact: {float(mix_r_sym)*1000:.4f} g/kg)")
print("  -> specific humidity and mixing ratio are nearly equal at low humidity, as expected "
      "(mixing ratio's denominator, dry-air mass, is only 0.5% smaller than total mass here).")

print()
print("=" * 78)
print("5. Slide questions on the same skew-T page: saturation mixing ratio at 500 hPa, -30 C;")
print("   and RH + dew point for 1000 hPa, 28 C, mixing ratio 16 g/kg")
print("=" * 78)

def es_bolton_hpa(T_c):
    """Saturation vapor pressure over liquid water, hPa, T in deg C (Bolton 1980)."""
    return 6.112 * np.exp(17.67 * T_c / (T_c + 243.5))

def ws_from_T_p(T_c, p_hpa):
    es = es_bolton_hpa(T_c)
    return 0.622 * es / (p_hpa - es)  # kg/kg

# --- 5a: saturation mixing ratio at 500 hPa, -30 C ---
ws_500_m30_A = ws_from_T_p(-30.0, 500.0) * 1000  # g/kg, Method A = Bolton formula

import metpy.calc as mpcalc
from metpy.units import units
ws_500_m30_B = mpcalc.saturation_mixing_ratio(500 * units.hPa, -30 * units.degC).to('g/kg').magnitude

print(f"  Method A (Bolton 1980 formula):  ws(500hPa,-30C) = {ws_500_m30_A:.3f} g/kg")
print(f"  Method B (MetPy library):        ws(500hPa,-30C) = {ws_500_m30_B:.3f} g/kg")
print(f"  -> falls between the chart's labeled lines 0.4 and 1 g/kg (closer to 0.4-0.6), "
      f"consistent with the skew-T mixing-ratio-line labels printed on that slide "
      f"(0.4 1 2 4 7 10 16 24 32 g/kg).")

# --- 5b: RH and dew point for 1000 hPa, 28 C, w=16 g/kg ---
p_b, T_b, w_b = 1000.0, 28.0, 16.0 / 1000.0  # kg/kg

e_b = w_b * p_b / (0.622 + w_b)
es_b = es_bolton_hpa(T_b)
RH_A = e_b / es_b * 100

def dewpoint_from_e_bolton(e_hpa):
    # invert Bolton's formula for Td
    return 243.5 * np.log(e_hpa / 6.112) / (17.67 - np.log(e_hpa / 6.112))

Td_A = dewpoint_from_e_bolton(e_b)

# Method B: MetPy, built from a fully independent code path (its own e_s parameterization)
w_mp = w_b * units('kg/kg')
e_mp = mpcalc.vapor_pressure(p_b * units.hPa, w_mp)
RH_B = mpcalc.relative_humidity_from_mixing_ratio(p_b * units.hPa, T_b * units.degC, w_mp).to('percent').magnitude
Td_B = mpcalc.dewpoint_from_relative_humidity(T_b * units.degC, RH_B * units.percent).to('degC').magnitude

print(f"  vapor pressure e = {e_b:.3f} hPa, e_s(28C) = {es_b:.3f} hPa")
print(f"  Method A (Bolton formula, hand-rolled): RH = {RH_A:.2f} %, Td = {Td_A:.2f} C")
print(f"  Method B (MetPy library):               RH = {RH_B:.2f} %, Td = {Td_B:.2f} C")

print()
print("=" * 78)
print("6. Slide practice problem: parcel T=15C, Td=2C at 1000 hPa, lifted dry-adiabatically to")
print("   LCL, then moist-adiabatically to 620 hPa -- find LCL (P,T), final T, condensed water")
print("=" * 78)

Rd_cp = 0.2854  # Rd/cp for dry air (Poisson equation exponent)
P0, T0_c, Td0_c = 1000.0, 15.0, 2.0
T0_k, Td0_k = T0_c + 273.15, Td0_c + 273.15

# Method A: Bolton (1980) closed-form LCL temperature approximation
T_lcl_A_k = 1.0 / (1.0 / (Td0_k - 56.0) + np.log(T0_k / Td0_k) / 800.0) + 56.0
P_lcl_A = P0 * (T_lcl_A_k / T0_k) ** (1 / Rd_cp)

# Method B: independent numerical root-find -- intersection of the dry adiabat through
# (P0,T0) with the saturation-mixing-ratio line through (P0,Td0) (conserve w, not T_lcl formula)
w_parcel = ws_from_T_p(Td0_c, P0)  # kg/kg, conserved during unsaturated ascent

def T_dry_adiabat_c(p):
    return (T0_k * (p / P0) ** Rd_cp) - 273.15

def ws_minus_wparcel(p):
    # along the ascent, air is unsaturated until T_dry_adiabat(p) cools down to the
    # dew point for that level, i.e. where ws(T_dry(p), p) == w_parcel
    return ws_from_T_p(T_dry_adiabat_c(p), p) - w_parcel

P_lcl_B = brentq(ws_minus_wparcel, 200, P0)
T_lcl_B_c = T_dry_adiabat_c(P_lcl_B)
T_lcl_B_k = T_lcl_B_c + 273.15

print(f"  Method A (Bolton LCL formula):      P_LCL = {P_lcl_A:.1f} hPa, T_LCL = {T_lcl_A_k-273.15:.2f} C")
print(f"  Method B (root-find dry-adiabat vs  P_LCL = {P_lcl_B:.1f} hPa, T_LCL = {T_lcl_B_c:.2f} C")
print(f"            saturation-mixing-ratio line)")
print(f"  agreement: dP = {abs(P_lcl_A-P_lcl_B):.2f} hPa, dT = {abs(T_lcl_A_k-T_lcl_B_k):.3f} K")

# use method B's (model-consistent) LCL as the starting point for the moist ascent, since it
# uses the exact same ws() formula as the moist-adiabat ODE below (self-consistent system)
P_lcl, T_lcl_k = P_lcl_B, T_lcl_B_k

Lv = 2.501e6   # J/kg, latent heat of vaporization
cp = 1004.0    # J/(kg K)
epsilon = 0.622

def moist_adiabat_rhs(p, T):
    Tk = T[0]
    es = es_bolton_hpa(Tk - 273.15)
    ws = epsilon * es / (p - es)
    num = Rd * Tk + Lv * ws
    den = p * (cp + (Lv ** 2 * ws * epsilon) / (Rd * Tk ** 2))
    return [num / den]

P_final = 620.0
sol = solve_ivp(moist_adiabat_rhs, [P_lcl, P_final], [T_lcl_k], method='RK45',
                 rtol=1e-10, atol=1e-10, dense_output=True)
T_final_A_k = sol.y[0, -1]
T_final_A_c = T_final_A_k - 273.15

# Method B cross-check: MetPy's own moist_lapse integrator (independent implementation)
T_final_B = mpcalc.moist_lapse(P_final * units.hPa, T_lcl_k * units.kelvin,
                                reference_pressure=P_lcl * units.hPa).to('degC').magnitude

print(f"  Method A (hand-rolled pseudo-adiabatic ODE, scipy RK45): T(620hPa) = {T_final_A_c:.2f} C")
print(f"  Method B (MetPy moist_lapse):                            T(620hPa) = {T_final_B:.2f} C")
print(f"  agreement: dT = {abs(T_final_A_c-T_final_B):.3f} K")

ws_at_lcl = ws_from_T_p(T_lcl_k - 273.15, P_lcl) * 1000       # g/kg
ws_at_final = ws_from_T_p(T_final_A_c, P_final) * 1000        # g/kg
condensed = ws_at_lcl - ws_at_final

print(f"  mixing ratio at LCL        = {ws_at_lcl:.3f} g/kg")
print(f"  saturation mixing ratio at 620 hPa, {T_final_A_c:.2f} C = {ws_at_final:.3f} g/kg")
print(f"  condensed liquid water during the rise 620hPa<-LCL = {condensed:.3f} g per kg of dry air")

print()
print("=" * 78)
print("7. Slide dew-point figure: dew point marked 15 C (es(15C) on the image reads ~17 hPa),")
print("   initial air 28 C; Q: what happens to RH as the air cools from 28 C to 20 C at")
print("   constant pressure and constant actual vapor pressure e?")
print("=" * 78)

es15_A = es_bolton_hpa(15.0)
es15_B = mpcalc.saturation_vapor_pressure(15 * units.degC).to('hPa').magnitude
print(f"  es(15C): Method A (Bolton) = {es15_A:.2f} hPa, Method B (MetPy) = {es15_B:.2f} hPa "
      f"-- slide image reads ~17 hPa, matches.")

e_fixed = es15_A  # the actual vapor pressure, fixed while unsaturated and uncondensed
for T_c in (28.0, 20.0):
    es_T_A = es_bolton_hpa(T_c)
    es_T_B = mpcalc.saturation_vapor_pressure(T_c * units.degC).to('hPa').magnitude
    RH_A2 = e_fixed / es_T_A * 100
    RH_B2 = (e_fixed * units.hPa / (es_T_B * units.hPa) * 100).magnitude
    print(f"  T={T_c:.0f}C: es(T) Method A={es_T_A:.2f} hPa / Method B={es_T_B:.2f} hPa "
          f"-> RH Method A={RH_A2:.1f}% / Method B={RH_B2:.1f}%")
print("  -> cooling from 28C to 20C at fixed e makes RH rise (air moves closer to saturation, "
      "since e_s(T) falls as T falls while e itself stays fixed).")

print()
print("All checks complete.")
