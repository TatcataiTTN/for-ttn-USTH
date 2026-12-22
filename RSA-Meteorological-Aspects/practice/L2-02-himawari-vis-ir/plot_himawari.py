#!/usr/bin/env python3
"""Practice #2 (RSA Lecture 2, slide 66/66): "Download some images from VIS & IR and display
them using python." Extends the lecturer's own starter code (Image.open / np.size / img.load)
into a full VIS-vs-IR comparison plot.

Images downloaded from the JMA Meteorological Satellite Center real-time viewer
(http://ds.data.jma.go.jp/mscweb/data/himawari/sat_img.php?area=se1), area "se1" (Southeast
Asia 1), channel B03 (visible) and B13 (infrared), both for 2026-12-22 07:50 UTC (Himawari-9).
"""
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

VIS_FILE = "images/20261222_0740utc_vis_b03.jpg"
IR_FILE = "images/20261222_0740utc_ir_b13.jpg"

# --- the lecturer's own starter lines, applied to the real downloaded VIS image ---
img = Image.open(VIS_FILE)
nx, ny = img.size  # PIL's size is already (width, height); the slide's np.size(img) on a
                     # PIL Image returns the same (width, height) tuple for a 2-D-looking image
pix = img.load()
print(f"VIS image size: {nx} x {ny} px, sample pixel (0,0) = {pix[0, 0]}")

# --- full comparison: load both bands, plot side by side ---
vis = np.array(Image.open(VIS_FILE).convert("L"))
ir = np.array(Image.open(IR_FILE).convert("L"))

fig, axes = plt.subplots(1, 2, figsize=(11, 5.6))
# both source JPEGs are already rendered in the standard meteorological convention (cold cloud
# tops bright, warm surface dark for the IR channel), so plain 'gray' is correct for BOTH --
# applying 'gray_r' to the IR channel would invert it and make the convention wrong.
axes[0].imshow(vis, cmap="gray")
axes[0].set_title("Himawari-9 B03 (Visible)\nSoutheast Asia 1, 2026-12-22 07:50 UTC")
axes[0].axis("off")
axes[1].imshow(ir, cmap="gray")
axes[1].set_title("Himawari-9 B13 (Infrared)\nSoutheast Asia 1, 2026-12-22 07:50 UTC")
axes[1].axis("off")
fig.suptitle("Practice #2: VIS vs IR, same area and time (JMA Himawari real-time viewer)", y=1.0)
fig.tight_layout(rect=(0, 0, 1, 0.90))
fig.savefig("himawari_vis_ir_comparison.png", dpi=150)
print("Saved himawari_vis_ir_comparison.png")
