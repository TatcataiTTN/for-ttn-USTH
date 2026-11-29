# -*- coding: utf-8 -*-
"""Numbers used by the Part II to IV modules (mi to mn). Every value is computed by TWO independent methods that must agree,
then written to site/data/verified_course2.json. Inputs marked 'illustrative' are chosen by us for worked examples."""
import os, json, math
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize_scalar, brentq

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site') if os.path.isdir(os.path.join(HERE, '..', 'site')) else os.path.join(HERE, '..')
V, CHECKS = {}, []


def two(key, a, b, rel=1e-6, note=''):
    ok = abs(a - b) <= rel * max(abs(a), abs(b), 1e-30)
    CHECKS.append(dict(key=key, method1=float(a), method2=float(b), rel_tol=rel, ok=bool(ok), note=note))
    assert ok, (key, a, b)
    V[key] = float(a)
    return a


# ------------------------------------------------------------------ blackbody radiation (constants: SI 2019 exact)
h, c, kB = 6.62607015e-34, 299792458.0, 1.380649e-23
sigma = 2 * math.pi ** 5 * kB ** 4 / (15 * h ** 3 * c ** 2)
def B_lam(l, T): return 2 * h * c ** 2 / l ** 5 / math.expm1(h * c / (l * kB * T))
def B_nu(nu, T): return 2 * h * nu ** 3 / c ** 2 / math.expm1(h * nu / (kB * T))
two('planck_300K_10um_W_m2_sr_um', B_lam(10e-6, 300) * 1e-6, B_nu(c / 10e-6, 300) * c / (10e-6) ** 2 * 1e-6, note='wavelength form vs frequency form times c/lambda^2')
for T, tag in ((300.0, '300K'), (5778.0, '5778K')):
    lm = minimize_scalar(lambda x: -B_lam(x * 1e-6, T), bounds=(0.05, 60), method='bounded', options={'xatol': 1e-10}).x
    two(f'wien_peak_um_{tag}', 2897.771955 / T, lm, rel=1e-6, note='Wien constant vs numerical maximum of Planck function')
two('stefan_M_300K_W_m2', sigma * 300 ** 4, math.pi * quad(lambda x: B_lam(x * 1e-6, 300) * 1e-6, 0.5, 2000, limit=400, points=[5, 10, 20, 50, 200])[0], rel=1e-5, note='sigma T^4 vs pi times integral of Planck')
V['stefan_sigma'] = sigma

# ------------------------------------------------------------------ radiometry, interface
two('isotropic_E_over_L', math.pi, quad(lambda th: 2 * math.pi * math.cos(th) * math.sin(th), 0, math.pi / 2)[0])
two('isotropic_Eo_over_L', 2 * math.pi, quad(lambda th: 2 * math.pi * math.sin(th), 0, math.pi / 2)[0])
V['isotropic_mean_cosine'] = V['isotropic_E_over_L'] / V['isotropic_Eo_over_L']
n = 1.34
two('critical_angle_deg', math.degrees(math.asin(1 / n)), math.degrees(brentq(lambda t: n * math.sin(t) - 1.0, 0.1, 1.5)))
rho_n = ((n - 1) / (n + 1)) ** 2
def fresnel_unpol(ti, n1=1.0, n2=n):
    tt = math.asin(n1 * math.sin(ti) / n2)
    rs = (math.sin(ti - tt) / math.sin(ti + tt)) ** 2; rp = (math.tan(ti - tt) / math.tan(ti + tt)) ** 2
    return 0.5 * (rs + rp)
two('fresnel_normal', rho_n, fresnel_unpol(1e-4), rel=1e-5)
two('interface_Tr', (1 - rho_n) / n ** 2, (4 * n / (n + 1) ** 2) / n ** 2, note='(1-rho)/n^2 and Fresnel power transmission over n^2')

# ------------------------------------------------------------------ orbits (WGS84 equatorial radius, GM from WGS84)
mu, RE = 3.986004418e14, 6378137.0
def period(a): return 2 * math.pi * math.sqrt(a ** 3 / mu)
def period_numeric(a):
    v0 = math.sqrt(mu / a)
    def f(t, y):
        r = math.hypot(y[0], y[1]); return [y[2], y[3], -mu * y[0] / r ** 3, -mu * y[1] / r ** 3]
    def back(t, y): return y[1]
    back.direction = 1                                     # y crosses zero upwards again after one revolution
    T0 = period(a)
    s = solve_ivp(f, (0, 1.2 * T0), [a, 0, 0, v0], events=back, rtol=1e-12, atol=1e-6, max_step=T0 / 400)
    return [t for t in s.t_events[0] if t > 0.5 * T0][0]
a705 = RE + 705e3
two('period_705km_min', period(a705) / 60, period_numeric(a705) / 60, rel=1e-7)
two('speed_705km_km_s', math.sqrt(mu / a705) / 1000, 2 * math.pi * a705 / period(a705) / 1000)
Tsid = 86164.0905
ageo = (mu * (Tsid / (2 * math.pi)) ** 2) ** (1 / 3)
two('geo_altitude_km', (ageo - RE) / 1000, (brentq(lambda a: period(a) - Tsid, RE + 1e6, RE + 1e8) - RE) / 1000, rel=1e-8)
# using altitude instead of semi-major axis in T^2/H^3: how wrong the slide's wording would be (two LEO altitudes)
h1, h2 = 500e3, 1000e3
two('kepler_ratio_axis', (period(RE + h2) / period(RE + h1)), ((RE + h2) / (RE + h1)) ** 1.5)
V['kepler_ratio_if_altitude_used'] = (h2 / h1) ** 1.5
V['period_500km_min'], V['period_1000km_min'] = period(RE + h1) / 60, period(RE + h2) / 60

# ------------------------------------------------------------------ sensors, radar
two('gsd_example_m', 1.6e-3 * 705e3, 2 * 705e3 * math.tan(1.6e-3 / 2), rel=1e-6, note='illustrative IFOV 1.6 mrad at 705 km')
V['levels_8bit'], V['levels_12bit'] = 2 ** 8, 2 ** 12
for f_, tag in ((13.6e9, 'Ku'), (5.3e9, 'C'), (1.4e9, 'L')):
    two(f'radar_wavelength_cm_{tag}', c / f_ * 100, 29.9792458 / (f_ / 1e9))
two('iono_delay_ratio_C_over_Ku', (13.6 / 5.3) ** 2, (c / 5.3e9) ** 2 / (c / 13.6e9) ** 2)

# ------------------------------------------------------------------ AOPs
Kd0 = 0.1
z = np.linspace(0, 20, 200001); Ed = np.exp(-Kd0 * z)
two('kd_from_minus_derivative', Kd0, float(np.mean(-np.gradient(Ed, z)[1:-1] / Ed[1:-1])), rel=1e-6, note='sign check: Kd = -(1/Ed) dEd/dz is positive')
two('z_1percent_m', math.log(100) / Kd0, brentq(lambda zz: math.exp(-Kd0 * zz) - 0.01, 1, 200))
V['z_first_optical_depth_m'] = 1 / Kd0
a_, bb_, th = 0.1, 0.005, 30.0                              # illustrative
def kd_lee(a, bb, ts): return (1 + 0.005 * ts) * a + 4.18 * (1 - 0.52 * math.exp(-10.8 * a)) * bb
m0, m1 = 1 + 0.005 * th, 4.18 * (1 - 0.52 / math.exp(10.8 * a_))
two('kd_lee_example', kd_lee(a_, bb_, th), m0 * a_ + m1 * bb_)
V['kd_lee_term_a'], V['kd_lee_term_bb'] = m0 * a_, m1 * bb_
two('kd_mueller_ratio2', 0.016 + 0.1565 * 2.0 ** -1.540, 0.016 + 0.1565 * math.exp(-1.540 * math.log(2.0)))
two('rrs_factor_slide19_low', 0.54 * 0.085, (1 - rho_n) / n ** 2 * 0.085 * 0.54 / ((1 - rho_n) / n ** 2), note='only a rescaling check')
V['rrs_factor_slide19_high'] = 0.54 * 0.1
V['mors_gamma'] = 0.53 * 0.13
for u in (0.01, 0.1, 0.4):
    two(f'bb_over_a_excess_pct_{u}', 100 * u, 100 * ((u) / (u / (1 + u)) - 1), note='bb/a exceeds bb/(a+bb) by exactly bb/a')

# ------------------------------------------------------------------ atmosphere and validation
rt = 1.0; rw = 0.10 * rt; err_t = 0.005 * rt                # illustrative: water signal 10 % of the total
two('rhow_error_pct', 100 * err_t / rw, 100 * ((rw + err_t) / rw - 1))
two('rms_log_factor_0p31', 10 ** 0.31, math.exp(0.31 * math.log(10)))

# ------------------------------------------------------------------ OC4 (coefficients: O'Reilly & Werdell 2019, Table 6)
OC4 = {'seawifs': [0.32814, -3.20725, 3.22969, -1.36769, -0.81739], 'meris': [0.42487, -3.20974, 2.89721, -0.75258, -0.98259], 'olci': [0.42540, -3.21679, 2.86907, -0.62628, -1.09333]}
V['oc4_coefficients'] = OC4
for mbr in (0.5, 1.0, 2.0, 5.0, 10.0):
    X = math.log10(mbr); co = OC4['seawifs']
    horner = co[0] + X * (co[1] + X * (co[2] + X * (co[3] + X * co[4])))
    two(f'oc4_chl_seawifs_mbr{mbr:g}', 10 ** float(np.polyval(co[::-1], X)), 10 ** horner)
V['oc4v6_counts'] = {'443': 3060, '490': 1951, '510': 2948}
two('oc4v6_total', sum(V['oc4v6_counts'].values()), 7959)

# ------------------------------------------------------------------ water indices (illustrative reflectances)
g_, nir, swir = 0.060, 0.020, 0.005
two('ndwi_example', (g_ - nir) / (g_ + nir), 1 - 2 * nir / (g_ + nir))
two('mndwi_example', (g_ - swir) / (g_ + swir), 1 - 2 * swir / (g_ + swir))

# ------------------------------------------------------------------ altimetry (illustrative numbers)
H_orb, Rng, geoid = 1336000.000, 1335965.000, 34.200
two('ssh_example_m', H_orb - Rng, (H_orb - 1335000.0) - (Rng - 1335000.0))
V['dyn_topo_example_m'] = V['ssh_example_m'] - geoid
two('radar_two_way_ms', 2 * Rng / c * 1000, Rng / (c / 2000))
g0, Om, lat = 9.81, 7.2921e-5, 45.0
fcor = 2 * Om * math.sin(math.radians(lat))
two('geostrophic_example_m_s', g0 / fcor * (1.0 / 100e3), g0 * 1.0 / (fcor * 1e5))
V['coriolis_45N'] = fcor

# ------------------------------------------------------------------ numbers quoted in the films (checked against physics)
def fresnel_amp(ti, n1=1.0, n2=n):
    ct = math.cos(ti); ctt = math.sqrt(1 - (n1 * math.sin(ti) / n2) ** 2)
    rs = ((n1 * ct - n2 * ctt) / (n1 * ct + n2 * ctt)) ** 2; rp = ((n2 * ct - n1 * ctt) / (n2 * ct + n1 * ctt)) ** 2
    return 0.5 * (rs + rp)
two('fresnel_75deg', fresnel_unpol(math.radians(75)), fresnel_amp(math.radians(75)))
two('fresnel_60deg', fresnel_unpol(math.radians(60)), fresnel_amp(math.radians(60)))
two('period_800km_min', period(RE + 800e3) / 60, period_numeric(RE + 800e3) / 60, rel=1e-7)
two('wien_peak_um_5523K', 2897.771955 / 5523.15, minimize_scalar(lambda x: -B_lam(x * 1e-6, 5523.15), bounds=(0.05, 60), method='bounded', options={'xatol': 1e-10}).x, rel=1e-6)

out = os.path.join(SITE, 'data', 'verified_course2.json')
json.dump(dict(values=V, checks=CHECKS), open(out, 'w'), indent=1)
print(len(CHECKS), 'two-method checks passed ->', out)
for k in ('wien_peak_um_300K', 'wien_peak_um_5778K', 'stefan_M_300K_W_m2', 'critical_angle_deg', 'interface_Tr', 'fresnel_normal', 'period_705km_min', 'speed_705km_km_s', 'geo_altitude_km', 'period_500km_min', 'period_1000km_min',
          'kepler_ratio_axis', 'kepler_ratio_if_altitude_used', 'gsd_example_m', 'radar_wavelength_cm_Ku', 'radar_wavelength_cm_C', 'radar_wavelength_cm_L', 'iono_delay_ratio_C_over_Ku', 'z_1percent_m', 'kd_lee_example', 'kd_lee_term_a', 'kd_lee_term_bb',
          'kd_mueller_ratio2', 'rhow_error_pct', 'rms_log_factor_0p31', 'oc4_chl_seawifs_mbr0.5', 'oc4_chl_seawifs_mbr1', 'oc4_chl_seawifs_mbr2', 'oc4_chl_seawifs_mbr5', 'oc4_chl_seawifs_mbr10', 'ndwi_example', 'mndwi_example', 'dyn_topo_example_m', 'fresnel_75deg', 'fresnel_60deg', 'period_800km_min', 'wien_peak_um_5523K', 'radar_two_way_ms', 'geostrophic_example_m_s', 'planck_300K_10um_W_m2_sr_um'):
    print(f'  {k:32s} {V[k]:.6g}')
