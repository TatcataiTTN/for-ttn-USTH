# Practice #1 (RSA Lecture 1, slide 57) — Skew-T for Hanoi (48820)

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

`fetch_and_plot.py` fetches real CSV soundings for station 48820 (Hanoi) through this endpoint
(retrying with backoff -- the server intermittently answers "too busy"), plots each with MetPy's
`SkewT` (same library already used and cross-checked in `../../data/verify/verify_lecture1.py`),
and saves the raw CSV (`data/`) and the figure (`figs/`) for each case. Run:
`python3 fetch_and_plot.py`. `verify_new_cases.py` additionally cross-checks surface-based CAPE
for the 3 new cases two independent ways (see "Verification" below). Run: `python3
verify_new_cases.py` (after `fetch_and_plot.py` has downloaded the CSVs).

## The 6 cases

### The 3 the lecture itself already flagged (not cherry-picked)

1. **`flood_2023-09-26`** — Hanoi flooding night, 26 Sep 2023 19:00 LT (L1 p.53). The lecture's own
   conclusion for this exact sounding is "temperature is near dewpoint in all layers -> rain". The
   real plotted sounding confirms it: T and Td track within a few degrees of each other through
   almost the entire column from the surface to ~300 hPa (surface T=27.0C, Td=24.5C, RH=86%),
   consistent with a deeply saturated profile favourable for heavy rain. **Press cross-check**
   (added later): the single worst, most widely reported Hanoi flooding night that week was
   actually the *next* night, 27→28 Sep 2023 (~250 mm, VnExpress/RFA/VietnamNet), not 26 Sep
   itself — no news source naming street flooding specifically on 26 Sep was found. The National
   Centre for Hydro-Meteorological Forecasting's own forecast did name 26-27 Sep 2023 as a Red
   River Delta heavy-rain window (50-150 mm, locally >200 mm), so this sounding most likely
   captures the start of the same multi-day event, one night before its best-documented peak —
   it is not evidence of flooding on 26 Sep specifically.
   ([VnExpress](https://e.vnexpress.net/evolution/environment/widespread-flooding-disrupts-traffic-business-in-hanoi-after-heavy-rain-overnight-5121170.html),
   [RFA](https://www.rfa.org/vietnamese/news/vietnamnews/heavy-rain-caused-flood-in-hanoi-capital-09282023084533.html))
2. **`fog_2024-02-02`** — Hanoi/Noi Bai dense fog, morning of 2 Feb 2024 (L1 p.55, with real photos
   of fog-bound Noi Bai airport and Hanoi streets). The real sounding shows a shallow, nearly
   saturated layer right at the surface (T=19.4C, Td=19.3C, RH=99%) sitting under much drier air
   just above it (the dew-point curve drops sharply and pulls well away from the temperature curve
   within the lowest ~100-200 hPa) — the classic signature of a shallow radiation-fog layer capped
   by drier air aloft, not deep moisture through the whole column like case 1. Confirmed by press:
   dense fog cut visibility ~02:15-09:00 local time, diverting/delaying dozens of flights
   ([VnExpress](https://e.vnexpress.net/news/news/traffic/thick-fog-prevents-takeoffs-landings-at-noi-bai-airport-4707852.html),
   [VOV](https://english.vov.vn/en/society/thick-fog-diverts-and-delays-flights-due-to-poor-visibility-post1075267.vov)).
3. **`convective_2023-08-15`** — the sounding the lecture itself reuses throughout its Skew-T /
   CAPE-CIN teaching sequence (L1 p.37-41, 49-50), a summer convective-season case. T and Td stay
   close through the lower and middle troposphere (surface RH=84%) with the gap widening higher up
   near 300-150 hPa — a moist boundary layer typical of a summer afternoon with convective
   potential, matching why the lecture picked this day to introduce CAPE/CIN.

### 3 more added, each from an independently verified real event (not arbitrary dates)

4. **`yagi_flood_2024-09-11`** — Typhoon Yagi aftermath, 12Z 11 Sep 2024 (19:00 LT). The Red River
   at Hanoi reached its highest level in 20 years around 9-11 Sep 2024, with widespread flooding
   and thousands evacuated (nationally, Yagi killed 300+ people and caused >$3bn in damage).
   Surface T=25.4C, Td=24.1C, RH=93%, and the column stays within a few degrees of saturation from
   the surface to ~300 hPa — visually very similar in shape to case 1 (flood_2023-09-26), but this
   is a far larger synoptic system (an organised typhoon circulation funnelling moisture into the
   Red River basin) rather than a Red-River-Delta monsoon rain band. CAPE cross-check (2 methods,
   see below): ~180-210 J/kg — modest, consistent with broad stratiform/typhoon rain rather than
   a sharp convective outbreak.
   ([Al Jazeera](https://www.aljazeera.com/news/2024/9/11/yagi-vietnam-death-toll-climbs-to-155),
   [VnExpress](https://e.vnexpress.net/report/environment/hanoi-records-widespread-flooding-in-wake-of-typhoon-yagi-4791531.html),
   [RNZ](https://www.rnz.co.nz/news/top/527625/typhoon-yagi-unleashes-destruction-in-vietnam-threatens-hanoi))
5. **`heatwave_2023-05-17`** — Record May heat, 12Z 17 May 2023 (19:00 LT, evening). Hanoi's Ha
   Dong station recorded 41.3C that day, its highest May reading in 30 years of records. No sounding
   exists at 00Z/06Z that day (archive gap at station 48820); 12Z is the only real sounding
   available. Even in the evening, surface T=36.4C, Td=21.4C, RH=42% at the sounding station — a
   hot, dry, deep boundary layer with the dew point dropping sharply aloft, consistent with (though
   not numerically identical to, since it is a different station and a later hour than the Ha Dong
   daytime record) a severe regional heatwave day. CAPE cross-check: ~1080-1150 J/kg (moderate),
   with negative CIN (MetPy), i.e. essentially no cap left on afternoon convection by evening.
   ([VnExpress, "Record May temperature scorches Hanoi"](https://e.vnexpress.net/news/news/environment/record-may-temperature-scorches-hanoi-4606650.html))
6. **`pleasant_2023-11-01`** — Contrast case, a "nice" day, 12Z 1 Nov 2023 (19:00 LT). Picked by
   screening several candidate early-November (post-cold-surge, dry-season) dates for a real,
   large temperature-dewpoint gap through the column, not picked from a news headline (the press
   rarely reports "today was pleasant"). Surface T=27.6C, Td=18.6C, RH=58%, with a pronounced dry
   layer around 850-700 hPa (dew point down to roughly -15C near 700 hPa) and a brisk northeasterly
   wind aloft — consistent with a dry, stable, post-cold-surge continental air mass (the kind of
   day Hanoi's "beautiful autumn weather" reputation refers to). CAPE cross-check: ~18-22 J/kg,
   essentially negligible — confirming the stable, non-convective character read off the plot.
   **No independent ground-truth source was found for this specific day**: an attempt to pull
   historical METAR observations for VVNB (Noi Bai) from ogimet.com returned no data for this
   station, and NOAA's ISD/ISD-lite archive for station 488200-99999 (Noi Bai Intl, confirmed via
   `isd-history.csv`) could not be located at the expected `ncei.noaa.gov` paths in the time
   available — so this case's "pleasant" classification rests on the real sounding's own dryness
   and stability, not on an independent surface observation; it is reported as such, not glossed
   over.

## Verification

- Surface T/Td/RH/min-gap printed by `fetch_and_plot.py` for every case are **direct readings**
  from the downloaded CSV, not computed quantities, so (per the project's data-verification
  standard) they do not need a second method.
- Surface-based CAPE for the 3 new cases **is** a derived quantity and is verified 2 independent
  ways in `verify_new_cases.py` (output: `data/verify_new_cases.txt`):
  - **Method A**: a hand-rolled parcel ascent using the Bolton (1980) saturation-vapor-pressure
    formula, an LCL root-find, and a moist-adiabatic-lapse-rate ODE integrated with
    `scipy.integrate.solve_ivp` — the exact same functions already written and cross-checked
    against MetPy in `../../data/verify/verify_lecture1.py` section 6 — then integrated for
    buoyancy over the sounding's own real geopotential heights (a direct CSV column).
  - **Method B**: MetPy's library function `metpy.calc.surface_based_cape_cin` on the same CSV.
  - Result: `yagi_flood_2024-09-11` 207 vs 179 J/kg; `heatwave_2023-05-17` 1148 vs 1080 J/kg;
    `pleasant_2023-11-01` 22 vs 18 J/kg — all three agree to within the same order of magnitude
    and the same qualitative conclusion (low/modest CAPE for all three, as expected for a
    stratiform flood, a hot-but-not-sharply-unstable evening, and a dry stable day respectively).
- The lecture's own slide 52 (Fort Worth, 4 May 1999) and slide 54 (Tucson, 7 Mar 1999) claims
  were also checked against independent sources while this practice page was updated — see
  `lectures/L1.html` slides 52/54 for the sourced corrections (Fort Worth: no tornado actually
  touched down there, the historic outbreak was ~300 km north in Oklahoma/Kansas; Tucson: NOAA
  NCEI GHCN-Daily confirms PRCP=0.0 mm on 7 Mar 1999, independently confirming "no rain").

Comments above describe only what is visible in these real, downloaded soundings, cross-checked
against the independent sources linked next to each case — no numbers are invented. Source for
all sounding data: University of Wyoming upper-air archive (`src=FM35`), station 48820 (Hanoi),
fetched live by `fetch_and_plot.py`.
