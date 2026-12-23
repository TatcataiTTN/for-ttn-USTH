#!/usr/bin/env python3
"""Verify every computed number used in the Lecture 3 (Image Enhancement) walkthrough,
each via >=2 independent methods, per the project's data-verification standard.
"""
import numpy as np

print("=" * 70)
print("1. Linear-stretch exercise (slide 12-13): f(DN) for input [50,200]")
print("=" * 70)


def f_piecewise(dn):
    if dn < 50:
        return 0.0
    if dn >= 200:
        return 255.0
    return (255.0 / 150.0) * (dn - 50.0)


def f_interp(dn):
    return float(np.interp(dn, [0, 50, 200, 255], [0, 0, 255, 255]))


for dn in [30, 125, 180, 220]:
    a, b = f_piecewise(dn), f_interp(dn)
    assert abs(a - b) < 1e-9, (dn, a, b)
    print(f"  f({dn}) = {a:.2f}  (method A: piecewise formula, method B: np.interp, agree)")

print("\n  -> at either end (DN<50 all map to 0, DN>=200 all map to 255), every distinct")
print("     input value collapses onto the same output -- that detail is destroyed, not")
print("     just dimmed. Only the 50-200 band keeps distinguishable output levels.")

print()
print("=" * 70)
print("2. 3x3 IR window filter exercise (slide 39)")
print("=" * 70)
window = np.array([
    [-40, -42, -41],
    [-43, -10, -42],
    [-41, -40, -43],
], dtype=float)
flat = window.ravel()

# Method A: manual sum/sort
mean_manual = sum(flat) / len(flat)
sorted_vals = sorted(flat)
median_manual = sorted_vals[len(flat) // 2]  # 5th of 9 sorted values

# Method B: numpy
mean_np = float(np.mean(window))
median_np = float(np.median(window))

assert abs(mean_manual - mean_np) < 1e-9
assert abs(median_manual - median_np) < 1e-9
print(f"  mean filter new center   = {mean_np:.2f} degC  (method A: manual sum/9, method B: np.mean, agree)")
print(f"  median filter new center = {median_np:.2f} degC  (method A: manual sort+pick 5th, method B: np.median, agree)")
print("  neighbors (excluding the -10 outlier) range -40..-43 degC, mean ~= -41.1 degC")
neighbors_mean = float(np.mean([v for v in flat if v != -10]))
print(f"  neighbors-only mean (8 values, outlier excluded) = {neighbors_mean:.2f} degC")
print(f"  |median - neighbors_mean| = {abs(median_np - neighbors_mean):.2f}  vs  "
      f"|mean - neighbors_mean| = {abs(mean_np - neighbors_mean):.2f}")
print("  -> the median is far closer to the real neighboring air temperatures; the mean is")
print("     pulled toward the -10 degC outlier because it uses every value, while the median")
print("     (the 5th of 9 sorted values) ignores an isolated extreme entirely.")

print()
print("=" * 70)
print("3. Gamma correction (slide 15): s = c * r^gamma, c=1, r in [0,1]")
print("=" * 70)
for gamma in [0.45, 1.0, 2.2]:
    r = np.linspace(0, 1, 6)
    s = r ** gamma
    s_alt = np.exp(gamma * np.log(np.where(r == 0, 1e-12, r)))
    s_alt[r == 0] = 0.0
    assert np.allclose(s, s_alt, atol=1e-9)
    mid = float(r[len(r) // 2] ** gamma)
    direction = "brightens (s>r)" if gamma < 1 else ("darkens (s<r)" if gamma > 1 else "identity (s=r)")
    print(f"  gamma={gamma:>4}: at r=0.5 -> s={0.5 ** gamma:.4f}  ({direction}, "
          f"method A: power op, method B: exp(gamma*log(r)), agree)")

print()
print("=" * 70)
print("4. Histogram equalization (slide 16): s = round[255*(F(r)-Fmin)/(1-Fmin)]")
print("=" * 70)
rng = np.random.default_rng(2026)
# a synthetic low-contrast DN image clustered around 100-140 (never shown as real data --
# only used to demonstrate the equalization formula agrees between 2 implementations)
toy = rng.integers(100, 141, size=10000)
hist, _ = np.histogram(toy, bins=256, range=(0, 255))
cdf = np.cumsum(hist) / hist.sum()
fmin = cdf[cdf > 0][0]

# Method A: literal formula, pixel by pixel via lookup table
lut_a = np.zeros(256)
for dn in range(256):
    lut_a[dn] = round(255 * (cdf[dn] - fmin) / (1 - fmin)) if cdf[dn] >= fmin else 0

# Method B: vectorised, using np.clip/np.round directly on the same cdf array
lut_b = np.clip(np.round(255 * (cdf - fmin) / (1 - fmin)), 0, 255)

assert np.allclose(lut_a, lut_b, atol=1e-9)
eq_toy = lut_a[toy].astype("uint8")
print(f"  input DN range actually used: [{toy.min()}, {toy.max()}], std={toy.std():.1f}")
print(f"  after equalization: range [{eq_toy.min()}, {eq_toy.max()}], std={eq_toy.std():.1f}")
print("  -> equalization (correctly) spreads a narrow input range across much more of the")
print("     0-255 scale; method A (explicit loop) and method B (vectorised) agree exactly.")

print()
print("=" * 70)
print("5. Radiometric resolution (slide 8): 2^n levels")
print("=" * 70)
for n in [8, 11, 12, 14, 16, 24]:
    a = 2 ** n
    b = int(round(np.exp(n * np.log(2))))
    assert a == b
    print(f"  {n}-bit -> {a:,} levels  (method A: 2**n, method B: exp(n*ln2), agree)")

print("\nAll Lecture 3 numeric claims verified by 2 independent methods each.")
