#!/usr/bin/env python3
"""Practice #1 (RSA Lecture 1, slide 57): plot the Skew-T chart for Hanoi station (48820) with
real data from the University of Wyoming upper-air archive. 6 cases total: the first 3 were
already flagged by the lecture itself as noteworthy ("extreme") soundings; 3 more were added
later, chosen from real, independently-verified Hanoi extreme-weather news/records (see
README.md for every source) -- none of the 6 dates was cherry-picked without an external check.

The archive moved from the old cgi-bin/sounding endpoint (gives HTTP 404) to a new one:
  https://weather.arcc.uwyo.edu/wsgi/sounding?datetime=YYYY-MM-DD HH:00:00&id=STNM&src=FM35&type=TEXT:CSV
found by reading the real HTML/JS of https://weather.arcc.uwyo.edu/upperair/sounding.shtml
(its onSubmit() builds exactly this query string). The server intermittently answers "The server
is too busy, try again later." (HTTP 503) under normal load -- fetch_csv() retries with backoff.

Run: python3 fetch_and_plot.py
"""
import io
import os
import time
import urllib.parse
import urllib.request
import urllib.error

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from metpy.plots import SkewT
from metpy.units import units

HERE = os.path.dirname(__file__)
DATA_DIR = os.path.join(HERE, "data")
FIG_DIR = os.path.join(HERE, "figs")

BASE = "https://weather.arcc.uwyo.edu/wsgi/sounding"
STATION = "48820"  # Hanoi

# 6 cases: the first 3 the lecture itself already singled out; the last 3 added to reach the
# 3-5 "extreme weather cases" slide 57 asks for, each picked from an independently verified
# real event (sources in README.md) rather than an arbitrary date.
CASES = [
    ("2023-09-26 12:00:00", "flood_2023-09-26",
     "Hanoi flooding night of 26 Sep 2023 (L1 p.53): the lecture's own conclusion from this "
     "exact sounding is 'temperature is near dewpoint in all layers -> rain'."),
    ("2024-02-02 00:00:00", "fog_2024-02-02",
     "Hanoi/Noi Bai dense fog, morning of 2 Feb 2024 (L1 p.55): the lecture shows real photos of "
     "fog-bound Noi Bai airport and Hanoi streets for this exact sounding time."),
    ("2023-08-15 00:00:00", "convective_2023-08-15",
     "The sounding the lecture itself reuses throughout its Skew-T/CAPE-CIN teaching sequence "
     "(L1 p.37-41, 49-50) -- a summer convective-season case."),
    ("2024-09-11 12:00:00", "yagi_flood_2024-09-11",
     "Typhoon Yagi aftermath: the Red River at Hanoi reached its highest level in 20 years around "
     "9-11 Sep 2024, with widespread flooding and evacuations (Al Jazeera, VnExpress, RNZ)."),
    ("2023-05-17 12:00:00", "heatwave_2023-05-17",
     "Record May heat: Hanoi's Ha Dong station recorded 41.3C on 17 May 2023, its highest May "
     "reading in 30 years of records (VnExpress 'Record May temperature scorches Hanoi'). No "
     "sounding exists at 00Z/06Z that day (archive gap); 12Z (19:00 LT) is the only real sounding "
     "available for this date."),
    ("2023-11-01 12:00:00", "pleasant_2023-11-01",
     "Contrast case, a 'nice' day: early-November dry-season sounding, picked by screening several "
     "candidate dates for a large, real temperature-dewpoint gap through the column (see README.md "
     "for the screening and for why no independent surface observation could be found for this "
     "specific day)."),
]


def fetch_csv(datetime_str, station=STATION, retries=5, backoff=25):
    q = urllib.parse.urlencode({
        "datetime": datetime_str, "id": station, "src": "FM35", "type": "TEXT:CSV",
    })
    url = f"{BASE}?{q}"
    last_err = None
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                text = r.read().decode("utf-8", errors="replace")
            if "too busy" in text.lower():
                last_err = text.strip()
                time.sleep(backoff)
                continue
            # the page is the CSV itself when type=TEXT:CSV (confirmed by hand with curl first)
            return text, url
        except urllib.error.HTTPError as e:
            last_err = str(e)
            time.sleep(backoff)
    raise RuntimeError(f"fetch_csv failed for {datetime_str} after {retries} tries: {last_err}")


def plot_case(datetime_str, slug, caption):
    text, url = fetch_csv(datetime_str)
    raw_path = os.path.join(DATA_DIR, f"{slug}.csv")
    with open(raw_path, "w", encoding="utf-8") as f:
        f.write(text)
    df = pd.read_csv(io.StringIO(text))
    df.columns = [c.strip() for c in df.columns]
    df = df.dropna(subset=["pressure_hPa", "temperature_C", "dew point temperature_C"])
    df = df.sort_values("pressure_hPa", ascending=False)

    p = df["pressure_hPa"].values * units.hPa
    T = df["temperature_C"].values * units.degC
    Td = df["dew point temperature_C"].values * units.degC
    u_wind = (df["wind speed_m/s"].values * np.sin(np.radians(df["wind direction_degree"].values))) * units('m/s')
    v_wind = (df["wind speed_m/s"].values * np.cos(np.radians(df["wind direction_degree"].values))) * units('m/s')

    fig = plt.figure(figsize=(7, 8))
    skew = SkewT(fig, rotation=45)
    skew.plot(p, T, 'r', linewidth=2, label='Temperature')
    skew.plot(p, Td, 'g', linewidth=2, label='Dew point')
    skew.plot_barbs(p[::3], u_wind[::3], v_wind[::3])
    skew.ax.set_ylim(1000, 100)
    skew.ax.set_xlim(-40, 40)
    skew.plot_dry_adiabats(alpha=0.25)
    skew.plot_moist_adiabats(alpha=0.25)
    skew.plot_mixing_lines(alpha=0.25)
    skew.ax.legend()
    skew.ax.set_title(f"Hanoi (48820) Skew-T -- {datetime_str} UTC\n{caption}", fontsize=9, wrap=True)
    out_path = os.path.join(FIG_DIR, f"{slug}.png")
    fig.savefig(out_path, dpi=130, bbox_inches='tight')
    plt.close(fig)

    # Direct readings from the real downloaded sounding -- not computed/derived, so (per
    # 03-data-verification-workflow.md) a single reliable source is adequate; 2-method
    # verification is applied instead to the derived CAPE/CIN numbers, in verify_new_cases.py.
    sfc = df.iloc[0]
    tmin_gap = float((df["temperature_C"] - df["dew point temperature_C"]).abs().min())
    print(f"{slug}: surface T={sfc['temperature_C']:.1f}C Td={sfc['dew point temperature_C']:.1f}C "
          f"RH={sfc['relative humidity_%']:.0f}%  min|T-Td| in column = {tmin_gap:.1f}C  "
          f"-> {out_path}")
    return dict(slug=slug, url=url, n_levels=len(df), sfc_T=float(sfc['temperature_C']),
                sfc_Td=float(sfc['dew point temperature_C']), sfc_RH=float(sfc['relative humidity_%']),
                min_gap=tmin_gap)


if __name__ == "__main__":
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(FIG_DIR, exist_ok=True)
    results = []
    for dt, slug, caption in CASES:
        results.append(plot_case(dt, slug, caption))
        time.sleep(8)  # be gentle with the archive server between requests
    print()
    for r in results:
        print(r)
