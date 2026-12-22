# Practice #2 (RSA Lecture 2, slide 66/66) — Himawari VIS vs IR

Slide 66 of `RSA_Lecture2_Clouds_VIS_IR_WV.pdf` asks: "Download some images from VIS & IR and
display them using python", pointing to
`http://ds.data.jma.go.jp/mscweb/data/himawari/sat_img.php?area=se1` (JMA Meteorological
Satellite Center, Himawari real-time viewer), and gives starter code:

```python
img= Image.open('20171122_himawari.png')
nx, ny= np.size(img)
pix= img.load()
```

## What was actually done

1. Fetched the real page (`sat_img.php?area=se1`) and its `sat_img.js`. The page builds its image
   URL from three `<select>` values and does **not** hard-code one path, so the URL pattern had to
   be read out of the JS: `img/{area}/{area}_{element}_{time}.jpg`, relative to
   `https://www.data.jma.go.jp/mscweb/data/himawari/`.
2. From the page's own `<option>` lists: `area=se1` (Southeast Asia 1), element `b03` = B03
   (Visible), `b13` = B13 (Infrared), and the most recent time slot offered was `0740` (labelled
   "07:50 UTC 22 December 2026").
3. Downloaded both images for that exact same area and time, now served by **Himawari-9** (the
   slide's own example filename says `himawari` with no satellite number and is from 2017, when
   Himawari-8 was operational; Himawari-9 became the primary satellite later — the fetched images
   themselves are stamped "Himawari-9" in their burned-in caption):
   - `images/20261222_0740utc_vis_b03.jpg`
   - `images/20261222_0740utc_ir_b13.jpg`
4. `plot_himawari.py` opens the VIS file with the lecturer's own three starter lines
   (`Image.open` / `.size` / `.load()`, confirmed: 701 x 601 px), then loads both bands as arrays
   and plots them side by side, saved to `himawari_vis_ir_comparison.png`.

## What the two images actually show (observed directly in these two files, same area/time)

- The large, bright, sharply-defined convective cloud clusters (e.g. over the islands near the
  bottom of the frame) look similarly bright and well-defined in **both** VIS and IR. That is
  consistent with those being thick, tall convective clouds: both highly reflective in sunlight
  (bright in VIS) and very cold at their tops (bright in the IR convention used here, where cold =
  bright).
- Across the northern/inland part of the scene (upper right), the IR image shows faint, streaky
  gray patches that are barely visible, or not visible at all, in the VIS image at the same
  location. A plausible reading is thin/high cloud (e.g. cirrus) that is cold enough to show up in
  IR but too optically thin to reflect much sunlight — but this is an inference from the two
  images, not confirmed against any third data source, so it is reported as an observation, not a
  certainty.
- Because this capture was taken at 07:50 UTC (~14:50 local time in Vietnam/Thailand, i.e.
  daytime), the VIS channel was not blank — both channels had real signal to compare. A capture
  taken at local night would show a blank/black VIS image while IR would still work, which is
  itself one of the two channels' key practical differences (noted in Lecture 1: Nimbus-1 paired
  VIS with IR specifically to get day-and-night coverage).
- Caveat: apparent brightness differences between the two images can also partly come from each
  channel's own display stretch/contrast on the JMA site, not only from the physical signal — this
  note is a reasonable statistical/physical inference, not a lab-grade radiometric comparison.

## Files

- `images/20261222_0740utc_vis_b03.jpg`, `images/20261222_0740utc_ir_b13.jpg` — the two real,
  downloaded source images.
- `plot_himawari.py` — the script, run successfully (`python3 plot_himawari.py`).
- `himawari_vis_ir_comparison.png` — the saved output figure.
