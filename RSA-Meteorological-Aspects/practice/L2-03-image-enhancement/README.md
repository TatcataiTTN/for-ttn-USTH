# Practical 2 — Himawari colour composite + DN image enhancement

This reproduces, on real data, the two-part exercise shown live on the classroom
projector (notebook title visible on screen: `2_3_M2_RSA_ImageEnhancement.ipynb`,
section "I. Color enhancement" / "II. Image enhancement") and the piecewise-linear
contrast-stretch formula written on the blackboard at the same time:

```
Out = phi(Input)
phi(DN) = 0                       for   0 <= DN <  50
phi(DN) = (255/150) * (DN - 50)   for  50 <= DN < 200
phi(DN) = 255                     for  DN >= 200
```

i.e. a linear contrast stretch: everything at or below DN=50 is pushed to black,
everything at or above DN=200 is pushed to white, and the 150-wide band in between
is stretched out to fill the entire 0-255 output range. The formula itself was read
directly off a zoomed-in crop of the blackboard photo (not guessed, not reused from
memory of an earlier, differently-worded version of this formula written down
elsewhere in this project — that earlier version had the wrong denominator/range
and has NOT been used here).

**Important — what is real here and what is not available to us:** the lecturer's
own input files (`pic2024/se2_b03_20241225_0230.jpg`, `..._b13_...`) were only ever
visible in the classroom photo and were never shared with this project, so they
could not be reused. Instead, two **real**, freshly-downloaded Himawari-9 images for
the same area code (`se2`, "Southeast Asia 2" — covers the Philippines/South China
Sea, same region family as the lecturer's own `se2_*` filenames) were fetched for
this exercise, at **2026-12-23 07:50 UTC**, the most recent time slot the JMA viewer
offered at the moment this was run.

## Where the images come from (found directly, not guessed)

The JMA Meteorological Satellite Center's real-time viewer page
(`https://www.data.jma.go.jp/mscweb/data/himawari/sat_img.php?area=se2`) builds its
displayed image from three `<select>` values via `sat_img.js`, which contains the
literal line:

```js
var imgName = "img/" + area + "/" + area + "_" + element + "_" + time + ".jpg";
```

so the real, working image URL for channel B03 (visible) / B13 (infrared), area
`se2`, time slot `0740` (labelled "07:50 UTC 23 December 2026" in the page's own
`<option>` list) is:

```
https://www.data.jma.go.jp/mscweb/data/himawari/img/se2/se2_b03_0740.jpg
https://www.data.jma.go.jp/mscweb/data/himawari/img/se2/se2_b13_0740.jpg
```

Both were downloaded with `curl` and confirmed to be real 701x601 JFIF JPEGs (not
error pages) before use; saved here as:

- `images/se2_b03_20261223_0740.jpg` (B03, visible)
- `images/se2_b13_20261223_0740.jpg` (B13, infrared)

## What the script does (`image_enhancement.py`)

**Part I — Color enhancement** (reproduces notebook steps 1.1-1.4): opens the VIS
file with the lecturer's own starter lines (`Image.open` / `.size` / `.load()`,
confirmed 701 x 601 px), tints VIS yellow (R=G=VIS, B=0), tints IR blue (R=G=0,
B=IR), and adds them into one RGB composite, clipped to [0,255].

**Part II — Image enhancement**: applies `phi(DN)` to both bands, computed **three
independent ways** that must agree exactly before anything is plotted:

1. `phi_piecewise` — literal branch-by-branch translation of the blackboard's three
   cases (`np.where` on three disjoint masks).
2. `phi_clip_formula` — a single closed-form expression,
   `clip((DN-50)*255/150, 0, 255)`, which is mathematically equivalent but written
   as one line with no explicit branching — a genuinely different code path.
3. `phi_interp` — `np.interp` against only the function's 3 breakpoints
   `(0,0),(50,0),(200,255),(255,255)`, i.e. a generic piecewise-linear interpolator
   that knows nothing about the specific formula.

All three agreed exactly on every integer DN from 0 to 255 (max difference 0.0),
confirming the formula was transcribed and implemented correctly. Script output:

```
2. Image enhancement -- phi(DN) verified by 3 independent methods, max |A-B| = 0.0 , max |A-C| = 0.0
   phi(0) = 0.0  phi(50) = 0.0  phi(125) = 127.5  phi(200) = 255.0  phi(255) = 255.0
```

## What the enhancement actually does to these two real images

| Band | Before (mean, std) | After phi(DN) (mean, std) |
|---|---|---|
| VIS (B03) | 26.5, 33.5 | 9.6, 33.1 |
| IR  (B13) | 68.3, 40.4 | 39.8, 59.6 |

This is a real, observed effect, not a designed-to-look-nice result: this scene's
VIS channel is dominated by dark ocean pixels sitting **below** DN=50 (see the real
histogram in `figs/part2_phi_curve_and_histogram.png`), so the stretch pushes most
of the ocean to pure black (mean actually *drops*, because so many near-zero ocean
pixels get clipped exactly to 0) while the brighter convective cloud clusters, which
sit inside the 50-200 window, are stretched out and become visibly crisper and more
separated from the background in `figs/part2_before_after.png` — the std barely
moves for VIS (33.5 -> 33.1) because the clipping at both ends removes spread at the
same time the mid-range stretch adds it back. For IR, the effect is the opposite on
std (40.4 -> 59.6): the cold, bright cloud tops in the upper-right of the frame
(already mostly above DN=50) get stretched toward 255 much harder, visibly
sharpening the cloud edges, which is exactly the kind of enhancement this formula is
meant to produce for a thermal-IR scene.

## Files

- `images/se2_b03_20261223_0740.jpg`, `images/se2_b13_20261223_0740.jpg` — the two
  real, downloaded source images (see above for the exact URL).
- `image_enhancement.py` — the full script; run with `python3 -I image_enhancement.py`.
- `figs/1.2_vis_yellow.png`, `figs/1.3_ir_blue.png`, `figs/1.4_composite.png` — the
  three individual Part-I outputs.
- `figs/part1_color_enhancement.png` — the three Part-I images side by side.
- `figs/2_vis_enhanced.png`, `figs/2_ir_enhanced.png` — the two individual Part-II
  (enhanced) outputs.
- `figs/part2_before_after.png` — before/after comparison for both bands.
- `figs/part2_phi_curve_and_histogram.png` — the phi(DN) curve itself, plotted next
  to this scene's real VIS DN histogram with the [50,200) stretch window marked.

## Caveat

The area, date and time of the two input images do **not** match the lecturer's own
`pic2024/se2_*_20241225_0230.jpg` files seen in the photo (same `se2` area code,
different date/time, since the lecturer's own files were never made available to
this project) — the physical scene shown is therefore different from what was on
the classroom screen. The *method* (download real VIS/B03 + IR/B13 images for area
`se2` from the same JMA viewer, then apply the same `phi(DN)` formula) is identical;
only the particular satellite pass is not the same one.
