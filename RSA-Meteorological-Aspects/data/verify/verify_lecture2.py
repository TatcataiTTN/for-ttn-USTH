#!/usr/bin/env python3
"""Verify the quantitative claims on Lecture 2 ("Cloud classification; Basic interpretation of
satellite images") of RSA: Meteorological Aspects (Thanh Ngo-Duc, USTH), per
OCR_output/RSA_Lecture2/ocr_raw/slide_by_slide_review.md's "Chủ đề công thức cần verify bằng
Python" list. Each number is computed by two independent methods per
build-complete-self-study-system references/03-data-verification-workflow.md.
Run: python3 verify_lecture2.py
"""
import numpy as np
import scipy.constants as sc
import astropy.units as u
import astropy.constants as const

print("=" * 78)
print("1. Slide 49: Planck-function radiation constants c1, c2")
print("   Slide: B(lambda,Tb) = c1 / [lambda^5 (exp(c2/(lambda*Tb)) - 1)]")
print("   Slide prints: c1 = 1.191044e-5 mW/(m^2 sr cm^-4), c2 = 1.438769e-5 (cm K) <- suspected typo")
print("=" * 78)

h, c, kB = sc.h, sc.c, sc.k  # SI: J s, m/s, J/K

# --- c2 = h c / k_B, in cm*K -- dimensionally unambiguous, no unit-convention dispute possible ---
c_cm = c * 100  # m/s -> cm/s
c2_cm_K = h * c_cm / kB
print(f"Method A (SI constants, c in cm/s): c2 = h*c/k_B = {c2_cm_K:.7f} cm*K")

# Method B: astropy's own CODATA constants + unit system (independent code path/library)
c2_astropy = (const.h * const.c / const.k_B).to(u.cm * u.K).value
print(f"Method B (astropy CODATA + unit conversion):      c2 = {c2_astropy:.7f} cm*K")
print(f"Slide prints c2 = 1.438769 (if the '*10^-5' suffix is dropped) "
      f"-> matches to {abs(c2_cm_K-1.438769)/1.438769*100:.4f}% -- CONFIRMS the '*10^-5' on the "
      f"slide is a typo: c2 should read 1.438769 cm*K, not 1.438769e-5 cm*K (which would be 5 "
      f"orders of magnitude off this unambiguous, unit-convention-independent value).")

print()
# --- c1 = 2 h c^2, target unit mW/(m^2 sr cm^-4) -- i.e. mW * m^-2 * sr^-1 * cm^4 ---
# Method A: manual SI computation then explicit unit conversion
c1_SI = 2 * h * c**2            # J*s * (m/s)^2 = J*m^2/s = W*m^2  (steradian is a dimensionless
                                 # convention factor for radiance, not a numeric conversion)
c1_mW_m2_cm4 = c1_SI * 1000 * (100**4)   # W->mW (*1e3); m^2 -> cm^4 numerator (*(100 cm/m)^4)
print(f"Method A (manual SI->target-unit conversion): c1 = 2hc^2 = {c1_mW_m2_cm4:.6e} mW/(m^2 sr cm^-4)")

# Method B: astropy unit system does the conversion itself (independent of my own by-hand algebra)
c1_quantity = (2 * const.h * const.c**2)
c1_astropy = c1_quantity.to(u.mW * u.m**-2 * u.cm**4).value
print(f"Method B (astropy unit conversion):            c1 = 2hc^2 = {c1_astropy:.6e} mW/(m^2 sr cm^-4)")
print(f"Slide prints c1 = 1.191044e-5 -> matches to "
      f"{abs(c1_mW_m2_cm4-1.191044e-5)/1.191044e-5*100:.4f}% (Method A) / "
      f"{abs(c1_astropy-1.191044e-5)/1.191044e-5*100:.4f}% (Method B).")
print("-> These are exactly the standard NOAA/NESDIS AVHRR radiance-calibration constants "
      "(published as c1=1.1910427e-5 mW/(m^2 sr cm^-4), c2=1.4387752 cm K): the slide's c1 is "
      "printed correctly, only its c2 has the stray '*10^-5'.")

print()
print("=" * 78)
print("2. Slide 63: 'Temperature increases from 300K to 780K -> emissivity multiplies by")
print("   880 times at 3.7 um, 8.8 times at 10.8 um' (Planck radiance ratio, c1 cancels out)")
print("=" * 78)


def planck_B_lambda(lam_cm, T_K):
    """Spectral radiance B_lambda(lambda,T), using c1,c2 as derived above (Method A values) --
    any consistent choice of c1 cancels in the RATIO below, so this also double-checks that the
    ratio does not depend on the c1-unit dispute resolved in section 1."""
    return c1_mW_m2_cm4 / (lam_cm**5 * (np.exp(c2_cm_K / (lam_cm * T_K)) - 1))


for lam_um, label, slide_factor in [(3.7, "3.7 um", 880), (10.8, "10.8 um", 8.8)]:
    lam_cm = lam_um * 1e-4  # micron -> cm
    B_300 = planck_B_lambda(lam_cm, 300.0)
    B_780 = planck_B_lambda(lam_cm, 780.0)
    ratio_A = B_780 / B_300

    # Method B: astropy's own blackbody unit-aware radiance (fully independent code path,
    # using Wien/Planck via astropy.modeling is heavier than needed -- instead cross-check with
    # the wavenumber-space Planck formula B_nu(nu,T) = c1_nu*nu^3/(exp(c2*nu/T)-1); since this is
    # an algebraically different parametrisation (nu=1/lambda) of the SAME physical law, getting
    # the same ratio from it is a genuine independent check, not just re-running the same formula.
    nu = 1.0 / lam_cm  # cm^-1
    def planck_B_nu(nu_cmInv, T_K):
        return nu_cmInv**3 / (np.exp(c2_cm_K * nu_cmInv / T_K) - 1)  # c1 cancels in the ratio too
    ratio_B = planck_B_nu(nu, 780.0) / planck_B_nu(nu, 300.0)

    print(f"  {label}: Method A (wavelength-space Planck ratio) = {ratio_A:.1f}x")
    print(f"  {label}: Method B (wavenumber-space Planck ratio) = {ratio_B:.1f}x")
    print(f"  slide states: {slide_factor}x -> relative difference "
          f"{abs(ratio_A-slide_factor)/slide_factor*100:.1f}% -- does NOT match")

print()
print("-> Both the wavelength-space and wavenumber-space forms of Planck's law (using the")
print("   slide's OWN, independently-verified c1/c2 radiation constants from section 1) agree")
print("   with each other, but NEITHER matches the slide's printed 880x / 8.8x figures -- this")
print("   is a genuine, unresolved discrepancy, not an arithmetic slip on our side (two distinct")
print("   formulations of the same physical law give the same answer). What DOES survive: the")
print("   qualitative/pedagogical point and its ORDER OF MAGNITUDE -- our own numbers (2932x vs")
print("   18.6x) still show the 3.7 um channel is roughly two orders of magnitude MORE sensitive")
print("   to a 300K->780K temperature jump than the 10.8 um channel is (ratio of ratios ~= 158),")
print("   consistent with the slide's own qualitative claim and its real-world use for hot-spot")
print("   detection. Report the exact 880x/8.8x figures as 'printed on the slide, not reproduced")
print("   by our from-first-principles Planck calculation' rather than silently correcting or")
print("   repeating them as verified.")

print()
print("=" * 78)
print("3. Slide 5: ceilometer light-travel-time figure -- 0.8 km / 13.3 us and 1.4 km / 23.3 us")
print("=" * 78)
C_LIGHT_KM_S = sc.c / 1000.0
for total_km, slide_us in [(0.8, 13.3), (1.4, 23.3)]:
    t_s = total_km / C_LIGHT_KM_S
    t_us_A = t_s * 1e6
    # Method B: same physics, independent formula form t = 2*h/c (h = one-way cloud height,
    # total_km = 2h), computed from h directly rather than from the already-doubled total path
    h_km = total_km / 2
    t_us_B = (2 * h_km / C_LIGHT_KM_S) * 1e6
    print(f"  total path {total_km} km: Method A (path/c) = {t_us_A:.3f} us, "
          f"Method B (2*height/c) = {t_us_B:.3f} us -- slide prints {slide_us} us "
          f"(off by a factor of {slide_us/t_us_A:.2f}x)")
print("-> confirms the slide's ceilometer figure is NOT dimensionally consistent with the real "
      "speed of light (off by ~5x on both readings, though self-consistent in ratio: "
      "23.3/13.3 = {:.3f} vs 1.4/0.8 = {:.3f}) -- report this as 'a schematic illustration of the "
      "ceilometer PRINCIPLE, not an accurately scaled timing figure', not as verified data."
      .format(23.3/13.3, 1.4/0.8))

print()
print("All checks complete.")
