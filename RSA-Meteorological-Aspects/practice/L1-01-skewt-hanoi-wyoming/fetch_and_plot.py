#!/usr/bin/env python3
"""Practice #1 (RSA Lecture 1, slide 57): plot the Skew-T chart for Hanoi station (48820) with
real data from the University of Wyoming upper-air archive, for 3 cases already flagged in the
lecture itself as noteworthy ("extreme") soundings -- not arbitrary dates.

The archive moved from the old cgi-bin/sounding endpoint (gives HTTP 404) to a new one:
  https://weather.arcc.uwyo.edu/wsgi/sounding?datetime=YYYY-MM-DD HH:00:00&id=STNM&src=FM35&type=TEXT:CSV
found by reading the real HTML/JS of https://weather.arcc.uwyo.edu/upperair/sounding.shtml
(its onSubmit() builds exactly this query string).

Run: python3 fetch_and_plot.py
"""
import io
import os
import urllib.parse
import urllib.request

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

# 3 cases the lecture itself already singled out as noteworthy (not cherry-picked by us):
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
]


def fetch_csv(datetime_str, station=STATION):
    q = urllib.parse.urlencode({
        "datetime": datetime_str, "id": station, "src": "FM35", "type": "TEXT:CSV",
    })
    url = f"{BASE}?{q}"
    with urllib.request.urlopen(url, timeout=30) as r:
        text = r.read().decode("utf-8", errors="replace")
    # the page is the CSV itself when type=TEXT:CSV (confirmed by hand with curl first)
    return text, url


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

    # a few quick, real numbers read off THIS sounding for the comment file -- not invented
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
    print()
    for r in results:
        print(r)
