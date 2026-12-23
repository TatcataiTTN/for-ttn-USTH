#!/usr/bin/env python3
"""Practical 2 -- Himawari VIS/IR colour composite + DN image enhancement.

Reproduces, on real data, the two-part notebook shown on the classroom projector
(file name on screen: "2_3_M2_RSA_ImageEnhancement.ipynb"):

  Part I  (notebook section "I. Color enhancement", steps 1.1-1.4):
      read VIS (B03) and IR (B13) images, show VIS tinted yellow, IR tinted blue,
      then combine them into a single RGB composite ("yellow + blue").

  Part II (notebook section "II. Image enhancement"):
      apply the piecewise-linear contrast-stretch function written on the
      blackboard during that same class:

          phi(DN) = 0                      for   0 <= DN <  50
          phi(DN) = (255/150) * (DN - 50)  for  50 <= DN < 200
          phi(DN) = 255                    for  DN >= 200

      i.e. Out = phi(Input): everything at or below DN=50 is pushed to black,
      everything at or above DN=200 is pushed to white, and the 150-wide band
      in between is linearly stretched to fill the whole 0-255 output range.

Input images are NOT the lecturer's own files (those were never shared with us) --
they are real Himawari-9 B03/B13 images downloaded for this exercise from the same
JMA Meteorological Satellite Center real-time viewer the lecture itself points to
(see README.md for the exact URL and how it was found). Area "se2" (Southeast Asia 2,
covers the Philippines / South China Sea), 2026-12-23 07:50 UTC.
"""
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

VIS_FILE = "images/se2_b03_20261223_0740.jpg"
IR_FILE = "images/se2_b13_20261223_0740.jpg"


def framed(ax, lw=1.4, color="black"):
    """Keep a visible outer border/frame around an image panel, but hide the
    ticks (axis('off') would also remove the frame, leaving the image panel
    with no visible outline at all)."""
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_edgecolor(color)
        spine.set_linewidth(lw)

# ---------------------------------------------------------------------------
# Part I: Color enhancement (VIS -> yellow, IR -> blue, composite)
# ---------------------------------------------------------------------------
img = Image.open(VIS_FILE)
nx, ny = img.size
pix = img.load()
print(f"1.1 VIS image size: {nx} x {ny} px, sample pixel (0,0) = {pix[0, 0]}")

pix_vs = np.array(Image.open(VIS_FILE).convert("L"), dtype="uint8")
pix_ir = np.array(Image.open(IR_FILE).convert("L"), dtype="uint8")
ny_arr, nx_arr = pix_vs.shape  # numpy array indexing is (row, col) = (y, x)

# 1.2 Display VIS in yellow (R=VIS, G=VIS, B=0)
yellow = np.zeros((ny_arr, nx_arr, 3), "uint8")
yellow[..., 0] = pix_vs
yellow[..., 1] = pix_vs
yellow[..., 2] = 0
Image.fromarray(yellow).save("figs/1.2_vis_yellow.png")

# 1.3 Display IR in blue (R=0, G=0, B=IR)
blue = np.zeros((ny_arr, nx_arr, 3), "uint8")
blue[..., 0] = 0
blue[..., 1] = 0
blue[..., 2] = pix_ir
Image.fromarray(blue).save("figs/1.3_ir_blue.png")

# 1.4 Make a color composite image (yellow VIS + blue IR, saturating add)
rgb = np.zeros((ny_arr, nx_arr, 3), "uint16")
rgb[..., 0] = yellow[..., 0].astype("uint16")
rgb[..., 1] = yellow[..., 1].astype("uint16")
rgb[..., 2] = blue[..., 2].astype("uint16")
rgb = np.clip(rgb, 0, 255).astype("uint8")
Image.fromarray(rgb).save("figs/1.4_composite.png")
print("1.2-1.4 saved: figs/1.2_vis_yellow.png, 1.3_ir_blue.png, 1.4_composite.png")

fig, axes = plt.subplots(1, 3, figsize=(15, 5.4))
axes[0].imshow(yellow); axes[0].set_title("1.2 VIS in yellow"); framed(axes[0])
axes[1].imshow(blue); axes[1].set_title("1.3 IR in blue"); framed(axes[1])
axes[2].imshow(rgb); axes[2].set_title("1.4 Composite"); framed(axes[2])
fig.suptitle("Part I: Color enhancement -- Himawari-9 B03/B13, SE Asia 2, 2026-12-23 07:50 UTC")
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig("figs/part1_color_enhancement.png", dpi=150)
print("Saved figs/part1_color_enhancement.png")


# ---------------------------------------------------------------------------
# Part II: Image enhancement -- piecewise-linear DN stretch (blackboard formula)
# ---------------------------------------------------------------------------
def phi_piecewise(dn):
    """Method A: literal branch-by-branch translation of the blackboard formula."""
    dn = dn.astype("float64")
    out = np.empty_like(dn)
    low = dn < 50
    mid = (dn >= 50) & (dn < 200)
    high = dn >= 200
    out[low] = 0.0
    out[mid] = (255.0 / 150.0) * (dn[mid] - 50.0)
    out[high] = 255.0
    return out


def phi_clip_formula(dn):
    """Method B: single closed-form expression, independent of the branching in A.

    (DN-50)*255/150 already equals 0 at DN=50 and 255 at DN=200, and is monotonic,
    so clipping it to [0,255] reproduces the same three branches without an
    explicit if/elif -- a genuinely different code path to cross-check Method A.
    """
    dn = dn.astype("float64")
    return np.clip((dn - 50.0) * (255.0 / 150.0), 0.0, 255.0)


def phi_interp(dn):
    """Method C: generic piecewise-linear interpolation (np.interp), using only
    the 3 breakpoints of the function -- a third, independent implementation."""
    dn = dn.astype("float64")
    xp = [0.0, 50.0, 200.0, 255.0]
    fp = [0.0, 0.0, 255.0, 255.0]
    return np.interp(dn, xp, fp)


test_dn = np.arange(0, 256)
out_a = phi_piecewise(test_dn)
out_b = phi_clip_formula(test_dn)
out_c = phi_interp(test_dn)
assert np.allclose(out_a, out_b), "Method A and B disagree"
assert np.allclose(out_a, out_c), "Method A and C disagree"
print("\n2. Image enhancement -- phi(DN) verified by 3 independent methods, "
      "max |A-B| =", np.max(np.abs(out_a - out_b)), ", max |A-C| =", np.max(np.abs(out_a - out_c)))
print("   phi(0) =", out_a[0], " phi(50) =", out_a[50], " phi(125) =", out_a[125],
      " phi(200) =", out_a[200], " phi(255) =", out_a[255])

vis_enhanced = phi_piecewise(pix_vs).astype("uint8")
ir_enhanced = phi_piecewise(pix_ir).astype("uint8")
Image.fromarray(vis_enhanced).save("figs/2_vis_enhanced.png")
Image.fromarray(ir_enhanced).save("figs/2_ir_enhanced.png")

print(f"\n   VIS before: mean={pix_vs.mean():.1f}, std={pix_vs.std():.1f}  "
      f"-> after: mean={vis_enhanced.mean():.1f}, std={vis_enhanced.std():.1f}")
print(f"   IR  before: mean={pix_ir.mean():.1f}, std={pix_ir.std():.1f}  "
      f"-> after: mean={ir_enhanced.mean():.1f}, std={ir_enhanced.std():.1f}")

fig, axes = plt.subplots(2, 2, figsize=(11, 10.5))
axes[0, 0].imshow(pix_vs, cmap="gray", vmin=0, vmax=255)
axes[0, 0].set_title(f"VIS (B03), before\nmean={pix_vs.mean():.1f}, std={pix_vs.std():.1f}")
framed(axes[0, 0])
axes[0, 1].imshow(vis_enhanced, cmap="gray", vmin=0, vmax=255)
axes[0, 1].set_title(f"VIS (B03), after phi(DN)\nmean={vis_enhanced.mean():.1f}, std={vis_enhanced.std():.1f}")
framed(axes[0, 1])
axes[1, 0].imshow(pix_ir, cmap="gray", vmin=0, vmax=255)
axes[1, 0].set_title(f"IR (B13), before\nmean={pix_ir.mean():.1f}, std={pix_ir.std():.1f}")
framed(axes[1, 0])
axes[1, 1].imshow(ir_enhanced, cmap="gray", vmin=0, vmax=255)
axes[1, 1].set_title(f"IR (B13), after phi(DN)\nmean={ir_enhanced.mean():.1f}, std={ir_enhanced.std():.1f}")
framed(axes[1, 1])
fig.suptitle("Part II: Image enhancement -- phi(DN): 0 (DN<50) / linear ramp (50<=DN<200) / 255 (DN>=200)",
             fontsize=11)
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("figs/part2_before_after.png", dpi=150)
print("Saved figs/part2_before_after.png")

# phi(DN) curve itself, plus where this scene's real pixels sit on it
fig, ax = plt.subplots(1, 2, figsize=(11, 4.6))
ax[0].plot(test_dn, out_a, lw=2, color="#ED1C24")
ax[0].set_xlabel("Input DN"); ax[0].set_ylabel("Output phi(DN)")
ax[0].set_title("phi(DN): piecewise-linear stretch (blackboard formula)")
ax[0].grid(alpha=.3)
ax[1].hist(pix_vs.ravel(), bins=64, range=(0, 255), alpha=.6, label="VIS (B03) DN histogram", color="#273896")
ax[1].axvline(50, color="k", ls="--", lw=1); ax[1].axvline(200, color="k", ls="--", lw=1)
ax[1].set_title("Real VIS histogram vs. the [50,200) stretch window")
ax[1].set_xlabel("DN"); ax[1].legend(fontsize=8)
fig.tight_layout()
fig.savefig("figs/part2_phi_curve_and_histogram.png", dpi=150)
print("Saved figs/part2_phi_curve_and_histogram.png")
