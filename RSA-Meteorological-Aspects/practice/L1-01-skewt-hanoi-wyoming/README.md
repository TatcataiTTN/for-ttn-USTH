# Practice #1 (RSA Lecture 1, slide 57/57) — Skew-T for Hanoi (48820)

Slide 57 asks: "Plot the skewT chart for Hanoi station (48820) with the data from the University
of Wyoming" (example code: `https://unidata.github.io/python-training/gallery/skewt_example/`),
then "Identify 3 to 5 extreme weather cases in Hanoi and plot the SkewT chart for those days" and
"Comment on the figures obtained."

## What was actually done

The University of Wyoming archive moved since the lecturer's example was written: the old
`weather.uwyo.edu/cgi-bin/sounding` path now returns HTTP 404 (this is what the first pass hit).
Reading the real HTML/JS of the replacement site
(`https://weather.arcc.uwyo.edu/upperair/sounding.shtml`, its `onSubmit()` function) found the
current query:

```
https://weather.arcc.uwyo.edu/wsgi/sounding?datetime=YYYY-MM-DD HH:00:00&id=48820&src=FM35&type=TEXT:CSV
```

`fetch_and_plot.py` fetches real CSV soundings for station 48820 (Hanoi) through this endpoint,
plots each with MetPy's `SkewT` (same library already used and cross-checked in
`../../data/verify/verify_lecture1.py`), and saves the raw CSV (`data/`) and the figure (`figs/`)
for each case. Run: `python3 fetch_and_plot.py`.

## The 3 cases (chosen because the lecture itself already flagged them, not cherry-picked)

1. **`flood_2023-09-26`** — Hanoi flooding night, 26 Sep 2023 19:00 LT (L1 p.53). The lecture's own
   conclusion for this exact sounding is "temperature is near dewpoint in all layers -> rain". The
   real plotted sounding confirms it: T and Td track within a few degrees of each other through
   almost the entire column from the surface to ~300 hPa (surface T=27.0C, Td=24.5C, RH=86%),
   consistent with a deeply saturated profile favourable for heavy rain.
2. **`fog_2024-02-02`** — Hanoi/Noi Bai dense fog, morning of 2 Feb 2024 (L1 p.55, with real photos
   of fog-bound Noi Bai airport and Hanoi streets). The real sounding shows a shallow, nearly
   saturated layer right at the surface (T=19.4C, Td=19.3C, RH=99%) sitting under much drier air
   just above it (the dew-point curve drops sharply and pulls well away from the temperature curve
   within the lowest ~100-200 hPa) — the classic signature of a shallow radiation-fog layer capped
   by drier air aloft, not deep moisture through the whole column like case 1.
3. **`convective_2023-08-15`** — the sounding the lecture itself reuses throughout its Skew-T /
   CAPE-CIN teaching sequence (L1 p.37-41, 49-50), a summer convective-season case. T and Td stay
   close through the lower and middle troposphere (surface RH=84%) with the gap widening higher up
   near 300-150 hPa — a moist boundary layer typical of a summer afternoon with convective
   potential, matching why the lecture picked this day to introduce CAPE/CIN.

Comments above describe only what is visible in these 3 real, downloaded soundings — no numbers
are invented. Source for all three: University of Wyoming upper-air archive (`src=FM35`), station
48820 (Hanoi), fetched live by `fetch_and_plot.py`.
