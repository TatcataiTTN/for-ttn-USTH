# -*- coding: utf-8 -*-
"""Extra multiple-choice questions for the Marine Optics slides that had no priority-1 question (slides 1, 6, 13, 27, 67, 69, 70, 86-90, 92, 93, 95, 96, 99, 100, 116-118).
Every question is anchored on what is printed or drawn on ONE slide (src = 'Lecture slide N'), so it is a tier-1 question. extend(mid, B) appends them to the bank of the module."""

L = 'Lecture, slide %d'
X = {
    'ma': [
        (1, 'Introduction', 1, 'Which three ocean colour sensors have their spectral bands drawn on the title slide of the Marine Optics lecture (slide 1)?',
         'CZCS, SeaWiFS and MODIS', ['SeaWiFS, MERIS and VIIRS', 'CZCS, Landsat-8 and MODIS', 'MODIS, OLCI and OCTS'],
         'Slide 1: the band diagram on the right has three columns headed CZCS, SeaWiFS and MODIS, from the visible to the short-wave infrared.'),
        (6, 'Ocean colour', 1, 'What status does the last line of slide 6 give to ocean colour?',
         'An Essential Climate Variable (ECV)', ['A regulated marine pollutant', 'A calibration standard for radiometers', 'A satellite mission of the European Space Agency'],
         'Slide 6: “Ocean color is now considered as an Essential Climate Variable”, written under a mosaic of photographs of sea water of many colours.'),
        (13, 'Constituents', 1, 'Slide 13 shows the biological pump. Which transfer of carbon from the surface layer to depth does it draw?',
         'Sinking of particles (aggregates, with a carbon flux at about 100 m)', ['Only the evaporation of dissolved carbon dioxide', 'The upward flux of carbon from the sea floor', 'The transport of carbon by surface waves'],
         'Slide 13 (United States Joint Global Ocean Flux Study): phytoplankton carbon uptake, aggregate formation, sinking particles, zooplankton migration, and a carbon flux at 100 m; physical mixing is drawn separately.'),
    ],
    'mb': [
        (27, 'Spectra', 2, 'The reflectance spectra of slide 27 come from stations of the clear South Pacific gyre and are compared with Crater Lake. What do they show?',
         'The clearest waters reach a reflectance of about 0.1 near 400 nm, which constrains the UV absorption of pure water', ['A reflectance dominated by CDOM in the red', 'A reflectance above 0.5 over the whole visible range', 'Spectra of Case 2 waters loaded with minerals'],
         'Slide 27: spectra of R (logarithmic axis 10⁻⁴ to 0.1, 300 to 700 nm) with a chlorophyll of about 0.02 mg m⁻³. Exact values were not read; slide 26 explains that such waters give the best constraint on a_w in the UV.'),
    ],
    'mf': [
        (67, 'Size', 2, 'Slide 67 compares the particle attenuation c_p(555) of an ac-9 with the particle number of a HIAC counter. What does the comparison show?',
         'c_p follows the particle number: both have a subsurface maximum at about 40–50 m', ['c_p is independent of the number of particles', 'The counter measures the dissolved matter, not the particles', 'Both quantities are highest at the surface and nil below 50 m'],
         'Slide 67 (Figure 3, MIO station, Ionian Sea): contour plots of c_p(555) (maximum about 0.10–0.11 m⁻¹) and of the number concentration (about 1000 particles per ml) show the same subsurface maximum.'),
        (69, 'Size', 2, 'On slide 69 (Wozniak et al. 2010) the spectral exponent is plotted against the median volume diameter of the particles. What is the trend?',
         'The larger the median diameter, the less negative the exponent', ['The larger the median diameter, the more negative the exponent', 'The exponent does not depend on the diameter', 'The exponent is always positive for diameters below 10 µm'],
         'Slide 69: two linear trends from about −1.1 to +0.4 for median volume diameters from 1 to 100 µm. The slide does not say which coefficient the exponent refers to.'),
        (70, 'Size', 1, 'Which three quantities are profiled from 0 to 200 m at the three sites (UPW, DYF and MIO) on slide 70?',
         'The attenuation spectral slope γ, the mean particle diameter and the Junge exponent j', ['Chlorophyll, CDOM and salinity', 'The absorption of water, of CDOM and of particles', 'Temperature, oxygen and PAR'],
         'Slide 70 (“IOPs vs sizes”, measured with an ac-9 and a HIAC counter): γ (axis reversed, 0 to 3), the mean diameter (3.0 to 4.5 µm) and the Junge exponent (3 to 6).'),
    ],
    'mh': [
        (86, 'Platforms', 1, 'Which classical instrument is shown being lowered from the research ship on slides 86 to 88 to take water at chosen depths?',
         'A CTD rosette of sampling bottles', ['A profiling float', 'A glider', 'A drifting buoy'],
         'Slides 86–88: a research vessel, a rosette of sampling bottles under the surface, on deck and on a CTD screen.'),
        (87, 'Platforms', 1, 'What do the letters CTD stand for in the caption of slide 87?',
         'Conductivity, Temperature, Depth', ['Chlorophyll, Turbidity, Density', 'Current, Tide, Depth', 'Colour, Transparency, Dissolved matter'],
         'Slide 87: the inset is captioned “CTD (Conductivity, Temperature, Depth)”.'),
        (88, 'Platforms', 1, 'What does the computer screen of slide 88 show during a CTD cast?',
         'Vertical profiles measured against depth (temperature, salinity and other curves)', ['A satellite image of chlorophyll', 'A map of ship positions', 'The spectrum of the water-leaving radiance'],
         'Slide 88: curves against depth on a screen, with a team handling the rosette on deck.'),
        (89, 'Platforms', 1, 'What is being prepared in the shipboard laboratory of slide 89?',
         'Water samples filtered on filters', ['Satellite matchup files', 'A glider mission plan', 'A calibration of a radiometer against the Sun'],
         'Slide 89: a scientist working with bottles, filtration funnels and foil-wrapped filters. Filters are used, for example, for pigments and for the particulate absorption.'),
        (90, 'Platforms', 1, 'Slide 90 shows two kinds of field measurement. Which two?',
         'A frame of instruments lowered into the water and a hand-held measurement from the deck', ['A glider dive and a float profile', 'A satellite overpass and an aircraft flight', 'A sediment core and a plankton net'],
         'Slide 90: left, a metal frame with instruments hanging from a cable in clear water; right, a person on the deck holding a small instrument.'),
        (92, 'Platforms', 2, 'What is the message of the Rutgers COOL schematic of slide 92?',
         'A coastal observatory combines many platforms: satellites, aircraft, ships, moorings and underwater gliders', ['A single satellite is enough to observe the coast', 'Only ships are used in coastal observatories', 'The observatory is a laboratory without field data'],
         'Slide 92 (http://marine.rutgers.edu/cool): SeaWiFS, NOAA polar orbiters, aircraft, ships, moorings and AUV gliders around the Rutgers field station.'),
        (93, 'Platforms', 1, 'Which two new autonomous vehicles are introduced on slide 93?',
         'The profiling float and the glider', ['The drifting buoy and the research ship', 'The satellite and the aircraft', 'The mooring and the sediment trap'],
         'Slide 93: “New autonomous vehicles: Profiling float and Glider”, with a photograph of each.'),
        (95, 'Platforms', 1, 'What is the platform photographed in the water next to a ship on slide 95?',
         'A profiling float', ['A glider', 'A CTD rosette', 'A moored buoy'],
         'Slide 95 follows slide 94 (“The profiling float”) and shows a float in the water beside a research ship.'),
        (96, 'Platforms', 1, 'What does slide 96, headed “Deployment”, show?',
         'A float lowered over the side of a ship and released in the water', ['A glider recovered by a helicopter', 'A satellite launch', 'A mooring being hauled on board'],
         'Slide 96: a float in its yellow transport box on the deck, then lowered on a cable and released.'),
        (99, 'Gliders', 1, 'What platform is photographed at the surface and under water on slide 99?',
         'A glider (an underwater vehicle with wings)', ['A profiling float', 'A drifting buoy', 'A research submarine with a crew'],
         'Slide 99: two photographs of yellow gliders with a tail fin, one at the surface and one seen from below.'),
        (100, 'Gliders', 1, 'Slide 100 shows a track drawn on a colour map of the sea, together with photographs. Which platform made such a track?',
         'A glider', ['A geostationary satellite', 'A moored buoy', 'A profiling float drifting at 1000 m'],
         'Slide 100: a glider being handled from a small boat, a long white track across the North Atlantic on a colour map of the sea, and gliders with fish around them.'),
        (116, 'BGC-Argo', 1, 'What web address is written at the top of slide 116 for the BGC-Argo viewer?',
         'https://biogeochemical-argo.org/', ['https://www.ioccg.org/', 'https://oceancolor.gsfc.nasa.gov/', 'https://www.oceanopticsbook.info/'],
         'Slide 116: the address of the biogeochemical Argo site and a screenshot of its web viewer with a list of floats and a map.'),
        (117, 'BGC-Argo', 2, 'Slide 117 shows the profile of cycle 131 (17 March 2019). Which of these variables is among those displayed?',
         'Chlorophyll a, CDOM and the backscattering b_bp at 700 nm', ['The sea-surface height', 'The wind speed', 'The aerosol optical depth'],
         'Slide 117: potential temperature, salinity, potential density anomaly, chlorophyll a, CDOM, b_bp(700), dissolved oxygen and downwelling irradiance.'),
        (118, 'BGC-Argo', 2, 'In the sections of slide 118, which variable is annotated “no data or no sensor” for the float shown?',
         'Nitrate', ['Dissolved oxygen', 'Chlorophyll a', 'Downwelling irradiance'],
         'Slide 118: temperature, salinity, density anomaly, chlorophyll a, CDOM, b_bp700, oxygen and irradiance are plotted; nitrate carries the note “no data or no sensor”.'),
    ],
}


def extend(mid, B):
    for n, topic, level, stem, correct, wrong, explain in X.get(mid, []):
        B.add(stem, correct, wrong, explain, level, topic, src=L % n)
