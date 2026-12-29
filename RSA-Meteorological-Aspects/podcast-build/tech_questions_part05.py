# -*- coding: utf-8 -*-
"""Technology check: questions on instruments, missions, archives and techniques covered in
RSA Lecture 5 (Tropical Cyclones). Sources: build/lec5_data.py (slide narration) and
podcast-build/part-05/script.md, both of which are grounded in the lecture's own real images,
tables and cited studies (Willoughby 1995/1988, Stull 2017, the NHC observing-platforms
timeline, the Digital Typhoon archive, GridSat-B1, and the Katrina 4-sensor comparison from
the Naval Research Laboratory's Monterey site).
Each item: (session id the question follows, question, correct option, [three wrong options], explanation).
build_site.py shuffles the position of the correct option with a fixed seed and audits the length bias."""
TECH_05 = [
 ("5.4", "Which satellite-imagery technique did Vernon Dvorak develop to estimate a tropical cyclone's intensity from its cloud pattern alone, and what is its numeric output called?",
  "An intensity-estimation technique based on visible and infrared imagery, outputting a T number from 0 to 8 in steps of 0.5",
  ["A radar-reflectivity technique based on Doppler velocity from a coastal radar network, outputting a storm category from 1 to 5", "A microwave-radiometer technique based on 85 gigahertz brightness temperature, outputting a wind speed in knots directly from orbit", "A scatterometer technique based on ocean-surface roughness measured from orbit, outputting a central pressure value in hectopascals"],
  "Lecture slide 33: Dvorak's technique uses VIS/IR imagery to assign a T number from 0 to 8 in increments of 0.5, later converted to wind and pressure via the table on slide 34."),
 ("5.4", "The colorized red/green/blue/white 'NHC Enhanced' palette shown alongside the grayscale 'BD Enhanced' image of Haiyan is mainly used by which organization, and for what purpose?",
  "The US National Hurricane Center, based in Miami, to enhance 11-micrometer infrared imagery for TV, newspaper and internet display",
  ["The Digital Typhoon archive in Japan, to standardize best-track position and intensity records across many different storms", "NOAA's Office of Satellite and Product Operations, to calibrate the aircraft-based Stepped Frequency Microwave Radiometer instrument", "The Naval Research Laboratory's Monterey site, to combine QuikSCAT ocean-surface wind vectors with GOES visible imagery"],
  "Lecture slide 28: the NHC-Enhanced palette is used by the NHC/Tropical Prediction Center (Miami) for 11 micron IR display; the BD curve on the same slide is the same Dvorak/BD table confirmed verbatim on slide 47."),
 ("5.4", "Which pairing of enhancement curve, developer, and intended use is correct?",
  "Funktop, developed by Ted Funk, to highlight intense areas of precipitation",
  ["Funktop, developed by Jim Lynch, to bring out both low-level and high-level clouds in a tropical cyclone", "JSL2, developed by Ted Funk, to sharpen the tropical cyclone eye and cloud-top contrast", "BD, developed by Jim Lynch, to highlight intense areas of precipitation"],
  "Lecture slides 47-49: BD (source: Digital Typhoon / NOAA OSPO) sharpens TC eye/cloud-top contrast; Funktop, by Ted Funk, highlights precipitation; JSL2, by Jim Lynch, brings out low- and high-level cloud together."),
 ("5.3", "GridSat-B1, the archive used for the real Typhoon Haiyan case study in this lecture's Practice number five, provides which combination of channels, resolution and format?",
  "Infrared, visible and water-vapor channels at 8-kilometer resolution and 3-hour intervals, stored in NetCDF format",
  ["Only infrared channels at 1-kilometer resolution and 15-minute intervals, stored in HDF5 format", "Visible and microwave channels at 25-kilometer resolution and daily intervals, stored in GRIB format", "Infrared and radar-reflectivity channels at 4-kilometer resolution and hourly intervals, stored in GeoTIFF format for long-term archiving"],
  "Lecture slide 50: GridSat-B1 (the modern form of the ISCCP B1 archive) gives IR/VIS/WV channels at 8 km, 3-hour intervals, in NetCDF -- the exact file format used for the real GridSat-B1.2013.11.07.12.v02r01.nc Haiyan attempt on slide 51."),
 ("5.3", "Per the real NHC observing-platforms timeline in this lecture, what navigation technology did aircraft-launched dropsondes originally use starting in the 1970s, before GPS-based dropsondes were added around 1997?",
  "The Omega very-low-frequency radio-navigation system",
  ["The LORAN-C radio-navigation system", "Inertial navigation with no external radio reference at all", "VHF omnidirectional range (VOR) beacons shared with civil aviation"],
  "Lecture slide 22: 'aircraft-launched dropsondes began, using the Omega radio-navigation system, with GPS-based dropsondes...added around 1997' -- the same family of instrument as the real Hurricane Hugo eye dropsonde on slide 18."),
 ("5.2", "The real dropsonde sounding examined in this lecture, showing a shallow stratocumulus deck inside a hurricane's eye, was taken inside the eye of which storm, and is documented in which study?",
  "Hurricane Hugo, near 14.7 degrees North 54.8 degrees West in September 1989, documented in Willoughby, 1995",
  ["Hurricane Katrina, off the Gulf Coast in August 2005, documented in the Naval Research Laboratory's Monterey report", "Typhoon Haiyan, in the Philippine Sea in November 2013, documented in the Digital Typhoon archive", "Tropical Storm Lee, in the Atlantic in 2005, documented in a GOES Channel 2 case study"],
  "Lecture slide 18: the real dropsonde Skew-T sounding was taken in the eye of Hurricane Hugo, near 14.7N 54.8W, 18:38 UTC September 1989, per Willoughby, 1995."),
 ("5.3", "What does the aircraft-based instrument abbreviated SFMR, one of the most recent additions on this lecture's century-long observing-platform timeline, actually measure, and how?",
  "Surface wind speed, measured directly from a flying aircraft using microwave radiometry",
  ["Ocean-surface wind vectors, measured from orbit by observing how wind roughens the sea surface", "Cloud-top brightness temperature, measured from geostationary orbit using an infrared imager", "Rainfall rate, measured from a research aircraft using an onboard Doppler weather radar"],
  "Lecture slide 22: 'aircraft-based Stepped Frequency Microwave Radiometers, abbreviated SFMR, which measure surface wind speed directly from a flying aircraft using microwave radiometry' -- distinct from the satellite scatterometer listed on the same slide."),
 ("5.3", "In the real four-sensor Hurricane Katrina comparison from the Naval Research Laboratory's Monterey site, which instrument supplied the microwave view that sees through the upper cloud shield to reveal the true eyewall and rainband structure beneath?",
  "DMSP SSM/I, at 85 gigahertz, horizontal polarization",
  ["QuikSCAT, an active Ku-band radar scatterometer instrument", "The GOES visible imager, operating at 0.65 micrometers", "The GOES infrared imager, operating at 10.7 micrometers"],
  "Lecture slide 31: 'Microwave (DMSP SSM/I, 85 GHz/H) sees through the upper cloud shield...revealing the true eyewall and rainband structure'; QuikSCAT, visible and 10.7-micron IR are the other three of the same four-sensor comparison."),
 ("5.3", "What is 'best-track data', and which real example storm does this lecture use to illustrate it, drawn from the Digital Typhoon archive?",
  "A historical record of a tropical cyclone's position and intensity over its entire lifetime; the lecture's example is Typhoon Chanchu, 2006",
  ["A real-time-only feed of a storm's current wind speed with no historical record kept anywhere; the lecture's example is Typhoon Haiyan, 2013", "A model-forecast ensemble of possible future tracks; the lecture's example is Hurricane Katrina, 2005", "A ground-radar-only reflectivity archive with no satellite data at all; the lecture's example is Hurricane Hugo, 1989"],
  "Lecture slide 23: best-track data describes a TC's position and intensity over its lifetime, illustrated with the real track-and-intensity map for Typhoon Chanchu, 2006, from the Digital Typhoon archive."),
]
