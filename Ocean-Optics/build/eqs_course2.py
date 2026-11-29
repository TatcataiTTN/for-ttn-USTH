# -*- coding: utf-8 -*-
"""Interactive annotated equations for the course Parts I, III, IV and V (modules rs1-rs4, lt1, lt2, bo1, bo2, vf).
Same machinery as eqs.py. Numbers come from site/data/verified_course2.json (two-method checks) or are quoted with their slide/page source."""
import os, json, math
from eqs import eq, S, EQS, SLIDE_FS, _S, _H

C2 = json.load(open(os.path.join(_S if os.path.isdir(_S) else os.path.join(_H, '..'), 'data', 'verified_course2.json')))['values']
NOT = 'standard physics, not on the slide'

# ============================================================ RS1
eq('rad_def', 'Radiometry: emittance and downwelling irradiance (RS intro p. 3)',
 [r'\sym{M}{M(\lambda)}=\int_{\text{half space}}\sym{L}{L}\,\sym{cos}{\cos\theta}\,\sym{dO}{d\Omega}',
  r'\sym{E}{E_d(\theta_0,\lambda)}=\int_{\text{down}}\sym{L}{L(\theta_0,\theta,\Delta\varphi)}\,\sym{cos}{\cos\theta}\,\sym{dO}{d\Omega}'],
 [S('M', 'R', 'M(\\lambda)', 'emittance', 'W m⁻²', 'Power per unit area leaving the target into the whole half space.', 'Used for emitting targets (thermal radiation).', [('black body at 300 K, all wavelengths', f'{C2["stefan_M_300K_W_m2"]:.0f} W m⁻²', 'verified')]),
  S('L', 'B', 'L', 'radiance', 'W m⁻² sr⁻¹', 'Power per unit area and per unit solid angle in one direction; depends on viewing angle, Sun angle and azimuth.', 'It is what a satellite sensor measures.'),
  S('cos', 'K', r'\cos\theta', 'cosine weight', '—', 'Projects the beam onto a horizontal surface.', 'Grazing directions contribute little to a flux through a horizontal plane.'),
  S('dO', 'K', r'd\Omega', 'solid angle element', 'sr', 'Small cone of directions.', 'A half space holds 2π sr.'),
  S('E', 'G', 'E_d', 'downwelling irradiance', 'W m⁻²', 'Power per unit area arriving from the upper hemisphere.', 'The denominator of the remote-sensing reflectance.', [('equal radiance from all directions', 'π L', 'verified (isotropic case, not on the slide)')])],
 [r'\text{isotropic radiance }L:\quad E=2\pi L\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=\pi L'],
 'Ý nghĩa: độ phát xạ M là công suất rời bề mặt, còn độ rọi Ed là công suất đi xuống mặt phẳng ngang; cả hai là tích phân của độ chói L có trọng số cos.')

eq('rrs_def', 'Remote-sensing reflectance (RS intro p. 3; IOP–AOP p. 16)',
 [r'\sym{R}{R_{rs}(\lambda)}=\frac{\sym{Lw}{L_w(0^+,\lambda)}}{\sym{Ed}{E_d(0^+,\lambda)}}'],
 [S('R', 'B', 'R_{rs}', 'remote-sensing reflectance', 'sr⁻¹', 'Water-leaving radiance per unit downwelling irradiance, just above the surface.', 'The input of ocean-colour algorithms; it removes most of the effect of how strong the sunlight is.'),
  S('Lw', 'R', 'L_w(0^+)', 'water-leaving radiance', 'W m⁻² sr⁻¹ nm⁻¹', 'Radiance coming out of the water, measured just above the surface.', 'Does not include sky or Sun light reflected by the surface.'),
  S('Ed', 'G', 'E_d(0^+)', 'downwelling irradiance above water', 'W m⁻² nm⁻¹', 'Sun plus sky light reaching the surface.', 'Changes quickly with clouds and Sun height.')],
 [r'L_w=0.8,\ E_d=160\ (\text{illustrative}):\quad R_{rs}=\frac{0.8}{160}=0.005\ \mathrm{sr^{-1}}'],
 'Ý nghĩa: Rrs là tỉ số giữa độ chói đi ra khỏi nước và độ rọi đi xuống ngay trên mặt nước; đây là đầu vào của mọi thuật toán màu nước.')

eq('planck', "Planck's law for a black body (RS intro p. 7)",
 [r'\sym{L}{L(\lambda,T)}=\frac{2\,\sym{h}{h}\,\sym{c}{c}^{2}}{\sym{lam}{\lambda}^{5}\left(\exp\!\left[\dfrac{h\,c}{\lambda\,\sym{k}{k}\,\sym{T}{T}}\right]-1\right)}'],
 [S('L', 'B', 'L(\\lambda,T)', 'spectral radiance of a black body', 'W m⁻² sr⁻¹ m⁻¹', 'Radiance emitted per unit wavelength interval.', 'Depends only on temperature and wavelength (slide).', [('300 K at 10 µm', f'{C2["planck_300K_10um_W_m2_sr_um"]:.2f} W m⁻² sr⁻¹ µm⁻¹', 'verified')]),
  S('h', 'K', 'h', 'Planck constant', 'J s', 'Energy of a photon per unit frequency.', 'Fixed constant.', [('value', '6.62607015×10⁻³⁴', 'SI definition')]),
  S('c', 'K', 'c', 'speed of light', 'm s⁻¹', 'In vacuum.', 'Fixed constant.', [('value', '299 792 458', 'SI definition')]),
  S('lam', 'O', r'\lambda', 'wavelength', 'm', 'Where in the spectrum we look.', 'The λ⁻⁵ factor and the exponential together give one peak.'),
  S('k', 'K', 'k', 'Boltzmann constant', 'J K⁻¹', 'Links temperature to energy.', 'Fixed constant.', [('value', '1.380649×10⁻²³', 'SI definition')]),
  S('T', 'R', 'T', 'temperature', 'K', 'Absolute temperature of the emitter.', 'Hotter bodies emit more at every wavelength and peak at shorter wavelengths.', [('Sea surface (typical)', 'about 300 K', 'illustrative'), ('Sun (effective)', 'about 5778 K', 'outside the course sources')])],
 [r'T=300\,\mathrm{K},\ \lambda=10\,\mathrm{\mu m}:\quad L\approx %.2f\ \mathrm{W\,m^{-2}\,sr^{-1}\,\mu m^{-1}}' % C2['planck_300K_10um_W_m2_sr_um']],
 'Ý nghĩa: định luật Planck cho biết vật đen phát bao nhiêu bức xạ ở mỗi bước sóng; chỉ phụ thuộc nhiệt độ và bước sóng.')

eq('stefan_wien', 'Stefan–Boltzmann and Wien laws (RS intro p. 7)',
 [r'\sym{M}{M}=\sym{sig}{\sigma}\,\sym{T}{T}^{4}', r'\sym{lm}{\lambda_{max}}\,\sym{T}{T}=\sym{w}{2898\ \mathrm{\mu m\,K}}'],
 [S('M', 'R', 'M', 'total emittance', 'W m⁻²', 'Emitted power per unit area over all wavelengths.', 'Doubling T multiplies M by 16.', [('300 K', f'{C2["stefan_M_300K_W_m2"]:.0f} W m⁻²', 'verified')]),
  S('sig', 'K', r'\sigma', 'Stefan–Boltzmann constant', 'W m⁻² K⁻⁴', 'Fixed constant.', '', [('value', '5.670×10⁻⁸', 'computed from SI constants')]),
  S('T', 'B', 'T', 'temperature', 'K', 'Absolute temperature.', 'Controls both the amount and the colour of emitted radiation.'),
  S('lm', 'O', r'\lambda_{max}', 'wavelength of the emission peak', 'µm', 'Where the Planck curve is highest.', 'Sunlight peaks in the visible; the sea surface emits near 10 µm.', [('300 K', f'{C2["wien_peak_um_300K"]:.2f} µm', 'verified'), ('5778 K', f'{C2["wien_peak_um_5778K"]:.3f} µm', 'verified'), ('5523 K (5250 °C in the film figure)', f'{C2["wien_peak_um_5523K"]:.3f} µm', 'verified')]),
  S('w', 'K', '2898', 'Wien constant', 'µm K', 'As printed on the slide.', '')],
 [r'T=300\,\mathrm{K}:\ \lambda_{max}=\frac{2898}{300}=%.2f\ \mathrm{\mu m},\qquad M=\sigma\,300^4=%.0f\ \mathrm{W\,m^{-2}}' % (C2['wien_peak_um_300K'], C2['stefan_M_300K_W_m2'])],
 'Ý nghĩa: vật càng nóng thì phát càng nhiều (tỉ lệ T⁴) và đỉnh phát xạ lùi về bước sóng ngắn (Wien).')

# ============================================================ RS2
eq('kepler3', "Kepler's third law for a circular Earth orbit (RS intro p. 11; the form with GM is standard physics)",
 [r'\frac{\sym{T}{T}^{2}}{\sym{a}{a}^{3}}=\text{const}', r'\sym{T}{T}=2\pi\sqrt{\frac{\sym{a}{a}^{3}}{\sym{mu}{GM_\oplus}}},\qquad\sym{a}{a}=\sym{Re}{R_\oplus}+\sym{h}{h}'],
 [S('T', 'R', 'T', 'orbital period', 's', 'Time for one revolution.', 'Fixed once the altitude is chosen.', [('h = 705 km', f'{C2["period_705km_min"]:.1f} min', 'verified'), ('h = 800 km', f'{C2["period_800km_min"]:.1f} min', 'verified; the film says about 100 min')]),
  S('a', 'B', 'a', 'semi-major axis', 'm', 'For a circle: distance from the centre of the Earth.', 'Not the altitude: the slide writes H, but the law uses the distance from the Earth centre.'),
  S('mu', 'K', r'GM_\oplus', 'Earth gravitational parameter', 'm³ s⁻²', 'Gravity constant times Earth mass.', '', [('value', '3.986004×10¹⁴', NOT)]),
  S('Re', 'K', r'R_\oplus', 'Earth equatorial radius', 'm', '', '', [('value', '6 378 137', 'WGS84, not on the slide')]),
  S('h', 'G', 'h', 'altitude', 'm', 'Height above the surface.', 'Low orbits are faster and have shorter periods.')],
 [r'h=705\,\mathrm{km}:\ T=2\pi\sqrt{\frac{(6378+705)^3\times10^9}{3.986\times10^{14}}}=%.1f\ \mathrm{min},\quad v=%.2f\ \mathrm{km\,s^{-1}}' % (C2['period_705km_min'], C2['speed_705km_km_s'])],
 'Ý nghĩa: chu kì chỉ phụ thuộc bán trục lớn a (khoảng cách tới tâm Trái Đất), không phải độ cao h đơn thuần.')

eq('gsd', 'Ground spatial resolution (RS intro p. 17)',
 [r'\sym{g}{\text{ground resolution}}=\sym{i}{\mathrm{IFOV}}\times\sym{h}{\text{altitude}}'],
 [S('g', 'R', r'\text{ground resolution}', 'pixel size on the ground', 'm', 'Side of the square seen by one detector element (at nadir).', 'Smaller pixels show finer structures but collect less light.', [('IFOV 1.6 mrad at 705 km', f'{C2["gsd_example_m"]:.0f} m', 'verified, illustrative sensor')]),
  S('i', 'B', r'\mathrm{IFOV}', 'instantaneous field of view', 'rad', 'Angle seen by one detector element.', 'A small IFOV gives high spatial resolution and a weaker signal.'),
  S('h', 'G', r'\text{altitude}', 'platform altitude', 'm', 'Height of the sensor.', 'The same IFOV gives larger pixels from higher orbits.')],
 [r'\mathrm{IFOV}=1.6\times10^{-3}\ \mathrm{rad},\ h=705\,000\ \mathrm{m}:\quad 1.6\times10^{-3}\times705\,000=%.0f\ \mathrm{m}' % C2['gsd_example_m']],
 'Ý nghĩa: độ phân giải trên mặt đất bằng góc nhìn tức thời nhân với độ cao.')

# ============================================================ RS3
eq('atm', 'Signal measured at the top of the atmosphere (RS intro p. 21)',
 [r'\sym{rt}{\rho_t}=\sym{rr}{\rho_r}+\sym{ra}{\rho_a}+\sym{rra}{\rho_{ra}}', r'\quad+\;\sym{t}{t}\,\sym{rwc}{\rho_{wc}}+\sym{t}{t}\,\sym{rw}{\rho_w}+\sym{t}{t}\,\sym{rg}{\rho_g}'],
 [S('rt', 'K', r'\rho_t', 'total reflectance (measured)', '—', 'What the sensor records above the atmosphere. Every term depends on wavelength.', 'The only measured term.'),
  S('rr', 'B', r'\rho_r', 'Rayleigh reflectance', '—', 'Scattering by air molecules.', 'Known: it can be computed.'),
  S('ra', 'R', r'\rho_a', 'aerosol reflectance', '—', 'Scattering by aerosols.', 'Unknown: the main difficulty.'),
  S('rra', 'O', r'\rho_{ra}', 'Rayleigh–aerosol interaction', '—', 'Light scattered by both molecules and aerosols.', 'Unknown, treated with the aerosol term.'),
  S('t', 'K', 't', 'atmospheric transmittance', '—', 'Part of a surface signal that reaches the sensor.', 'Reduces the surface signals.'),
  S('rwc', 'P', r'\rho_{wc}', 'whitecaps', '—', 'Foam from breaking waves.', 'Modelled from the wind speed.'),
  S('rw', 'G', r'\rho_w', 'water-leaving reflectance', '—', 'The signal we want.', 'Unknown and small: about 10 % of the total.', [('share of the total', 'about 10 %', 'slide')]),
  S('rg', 'P', r'\rho_g', 'sun glint', '—', 'Direct reflection of the Sun on the surface.', 'Masked or modelled.')],
 [r'\text{if }\rho_w=0.10\,\rho_t\text{, an error of }0.5\,\%%\text{ of }\rho_t\text{ becomes }\frac{0.005}{0.10}=%.0f\,\%%\text{ in }\rho_w\quad(\text{illustrative})' % C2['rhow_error_pct']],
 'Ý nghĩa: tín hiệu ở đỉnh khí quyển là tổng của nhiều thành phần; phần của nước chỉ khoảng 10 %, nên phải hiệu chỉnh khí quyển rất chính xác.')

# ============================================================ RS4
eq('malus', "Malus's law, used by POLDER (RS intro p. 35 names it; the formula is standard physics)",
 [r'\sym{I}{I(\alpha)}=\sym{I0}{I_0}\,\cos^{2}\!\sym{al}{\alpha}'],
 [S('I', 'B', r'I(\alpha)', 'transmitted intensity', 'relative', 'Light behind a linear polariser.', 'Three filter angles are enough to recover the polarised part.'),
  S('I0', 'O', 'I_0', 'intensity of the linearly polarised light', 'relative', 'Value when the filter is aligned with the light.', ''),
  S('al', 'R', r'\alpha', 'angle between light and filter', 'degrees', 'Rotating filter wheel changes it.', 'At 90° nothing passes.', [('60°', '25 % passes', 'computed')])],
 [r'\alpha=60^\circ:\quad I=I_0\cos^2 60^\circ=0.25\,I_0'],
 'Ý nghĩa: đo qua kính phân cực ở ba góc khác nhau cho phép suy ra phản xạ toàn phần và phản xạ phân cực.')

eq('ssh', 'Radar altimetry: heights from the geometry of the figure (RS intro p. 44)',
 [r'\sym{ssh}{h_{SSH}}=\sym{H}{H_{sat}}-\sym{R}{R}', r'\sym{dyn}{h_{dyn}}=\sym{ssh}{h_{SSH}}-\sym{g}{h_{geoid}}'],
 [S('ssh', 'B', r'h_{SSH}', 'sea surface height', 'm', 'Height of the sea above the reference ellipsoid.', 'What altimetry delivers.'),
  S('H', 'K', r'H_{sat}', 'satellite altitude', 'm', 'Known from precise orbit determination (laser, GPS, DORIS).', 'Every centimetre of orbit error goes into the sea height.'),
  S('R', 'R', 'R', 'range', 'm', 'Distance measured from the travel time of the radar pulse.', 'Needs corrections for the atmosphere and ionosphere.'),
  S('dyn', 'G', r'h_{dyn}', 'dynamic topography', 'm', 'Sea height relative to the geoid.', 'Its slopes drive geostrophic currents.'),
  S('g', 'O', r'h_{geoid}', 'geoid height', 'm', 'Shape the sea would take without any perturbing force.', 'Varies by about 200 m over the globe (slide).')],
 [r'H=1\,336\,000.0,\ R=1\,335\,965.0\ (\text{illustrative}):\ h_{SSH}=%.1f\ \mathrm{m};\ \ h_{geoid}=34.2:\ h_{dyn}=%.1f\ \mathrm{m}' % (C2['ssh_example_m'], C2['dyn_topo_example_m'])],
 'Ý nghĩa: độ cao mặt biển bằng độ cao vệ tinh trừ khoảng cách đo được; trừ tiếp geoid được địa hình động lực.')

eq('radar_wl', 'Radar frequency and wavelength (RS intro p. 45)',
 [r'\sym{lam}{\lambda}=\frac{\sym{c}{c}}{\sym{f}{f}}'],
 [S('lam', 'B', r'\lambda', 'wavelength', 'm', 'Length of one radar wave.', 'The slide rounds to 2 cm (Ku) and 6 cm (C).', [('Ku, 13.6 GHz', f'{C2["radar_wavelength_cm_Ku"]:.2f} cm', 'verified'), ('C, 5.3 GHz', f'{C2["radar_wavelength_cm_C"]:.2f} cm', 'verified'), ('L, 1.4 GHz (SMOS)', f'{C2["radar_wavelength_cm_L"]:.1f} cm', 'verified')]),
  S('c', 'K', 'c', 'speed of light', 'm s⁻¹', '', '', [('value', '299 792 458', 'SI definition')]),
  S('f', 'R', 'f', 'frequency', 'Hz', 'Number of waves per second.', 'Lower frequencies are more affected by the ionosphere.', [('delay ratio C / Ku, if delay varies as 1/f²', f'{C2["iono_delay_ratio_C_over_Ku"]:.1f}', 'verified; 1/f² law is standard physics, not on the slide')])],
 [r'f=13.6\ \mathrm{GHz}:\quad\lambda=\frac{2.998\times10^8}{13.6\times10^9}=%.4f\ \mathrm{m}' % (C2['radar_wavelength_cm_Ku'] / 100)],
 'Ý nghĩa: tần số càng cao thì bước sóng càng ngắn; dùng hai tần số để hiệu chỉnh độ trễ tầng điện li.')

eq('geostro', 'Geostrophic current from the slope of the sea surface (standard physics; RS intro p. 49 states the step in words)',
 [r'\sym{v}{v}=\frac{\sym{g}{g}}{\sym{f}{f}}\,\frac{\partial\sym{eta}{\eta}}{\partial\sym{x}{x}},\qquad\sym{f}{f}=2\sym{om}{\Omega}\sin\sym{phi}{\varphi}'],
 [S('v', 'B', 'v', 'geostrophic velocity', 'm s⁻¹', 'Current perpendicular to the slope.', 'Altimetry maps of slopes become maps of currents and eddies.', [('1 m over 100 km at 45° N', f'{C2["geostrophic_example_m_s"]:.2f} m s⁻¹', 'verified, illustrative')]),
  S('g', 'K', 'g', 'gravity', 'm s⁻²', '', '', [('value', '9.81', 'standard')]),
  S('f', 'R', 'f', 'Coriolis parameter', 's⁻¹', 'Zero at the equator.', 'The formula fails near the equator.', [('45°', f'{C2["coriolis_45N"]:.3e}', 'verified')]),
  S('eta', 'G', r'\eta', 'dynamic height', 'm', 'Sea height relative to the geoid.', 'Only its slope matters.'),
  S('x', 'K', 'x', 'horizontal distance', 'm', '', ''),
  S('om', 'K', r'\Omega', 'Earth rotation rate', 'rad s⁻¹', '', '', [('value', '7.2921×10⁻⁵', 'standard')]),
  S('phi', 'O', r'\varphi', 'latitude', 'degrees', '', '')],
 [r'\Delta\eta=1\,\mathrm{m},\ \Delta x=100\,\mathrm{km},\ \varphi=45^\circ:\quad v=\frac{9.81}{%.3e}\times10^{-5}=%.2f\ \mathrm{m\,s^{-1}}' % (C2['coriolis_45N'], C2['geostrophic_example_m_s'])],
 'Ý nghĩa: độ dốc của mặt biển cho biết dòng chảy địa chuyển; công thức này không dùng được gần xích đạo.')

# ============================================================ L1
eq('irr3', 'Scalar, downward plane and upward plane irradiance (IOP–AOP p. 9)',
 [r'\sym{Eo}{\mathring{E}}=\int_{\Xi}\sym{L}{L(\theta,\varphi)}\,\sym{dO}{d\Omega}', r'\sym{Ed}{E_d}=\int_{\text{down}}\sym{L}{L(\theta,\varphi)}\,\sym{cos}{\cos\theta}\,\sym{dO}{d\Omega}',
  r'\sym{Eu}{E_u}=\int_{\text{up}}\sym{L}{L(\theta,\varphi)}\,\sym{cos}{|\cos\theta|}\,\sym{dO}{d\Omega}'],
 [S('Eo', 'P', r'\mathring{E}', 'scalar irradiance', 'W m⁻²', 'All radiance arriving at a point, from every direction, with equal weight.', 'Relevant for algae, which absorb light from any side.', [('equal radiance, one hemisphere', '2π L', 'verified')]),
  S('Ed', 'G', 'E_d', 'downward plane irradiance', 'W m⁻²', 'Light going down through a horizontal plane.', 'Defines K_d and the reflectances.', [('equal radiance, one hemisphere', 'π L', 'verified')]),
  S('Eu', 'O', 'E_u', 'upward plane irradiance', 'W m⁻²', 'Light going up through a horizontal plane.', 'Small compared with E_d in the sea.'),
  S('L', 'B', r'L(\theta,\varphi)', 'radiance', 'W m⁻² sr⁻¹', 'Directional light field.', 'The quantity from which all irradiances are built.'),
  S('cos', 'K', r'\cos\theta', 'cosine weight', '—', 'Only for plane irradiances.', 'It is what separates plane from scalar irradiance.'),
  S('dO', 'K', r'd\Omega', 'solid angle', 'sr', '', '')],
 [r'\text{isotropic downward light: }\ \frac{E_d}{\mathring{E}_d}=\frac{\pi L}{2\pi L}=%.1f' % C2['isotropic_mean_cosine']],
 'Ý nghĩa: độ rọi vô hướng cộng mọi hướng như nhau, còn độ rọi phẳng có trọng số cos.')

eq('avgcos', 'Average cosines (IOP–AOP pp. 11–12, from the grand scheme)',
 [r'\sym{md}{\bar\mu_d}=\frac{\sym{Ed}{E_d}}{\sym{Eod}{E_{od}}},\qquad\sym{mu_}{\bar\mu_u}=\frac{\sym{Eu}{E_u}}{\sym{Eou}{E_{ou}}}', r'\sym{m}{\bar\mu}=\frac{\sym{Ed}{E_d}-\sym{Eu}{E_u}}{\sym{Eo}{E_o}}'],
 [S('md', 'G', r'\bar\mu_d', 'downward average cosine', '—', 'Mean cosine of the downward light.', 'Close to 1 for light going straight down; smaller when the field is diffuse.', [('isotropic downward light', f'{C2["isotropic_mean_cosine"]:.1f}', 'verified')]),
  S('mu_', 'O', r'\bar\mu_u', 'upward average cosine', '—', 'Mean cosine of the upward light.', ''),
  S('m', 'P', r'\bar\mu', 'average cosine of the whole field', '—', 'Net downward flux per unit scalar irradiance.', 'An AOP: it depends on the water and on the light.'),
  S('Ed', 'B', 'E_d', 'downward plane irradiance', 'W m⁻²', '', ''), S('Eu', 'B', 'E_u', 'upward plane irradiance', 'W m⁻²', '', ''),
  S('Eod', 'K', 'E_{od}', 'downward scalar irradiance', 'W m⁻²', '', ''), S('Eou', 'K', 'E_{ou}', 'upward scalar irradiance', 'W m⁻²', '', ''), S('Eo', 'K', 'E_o', 'total scalar irradiance', 'W m⁻²', '', '')],
 [r'\text{isotropic downward light: }\bar\mu_d=%.1f' % C2['isotropic_mean_cosine']],
 'Ý nghĩa: cosine trung bình cho biết trường ánh sáng đi thẳng xuống hay tỏa đều.')

eq('kd_def', 'Diffuse attenuation coefficient of downwelling irradiance (IOP–AOP p. 14; the slide omits the minus sign)',
 [r'\sym{Kd}{K_d(\lambda,z)}=-\,\frac{1}{\sym{Ed}{E_d(\lambda,z)}}\,\frac{d\,\sym{Ed}{E_d(\lambda,z)}}{d\sym{z}{z}}', r'\sym{Ed2}{E_d(z_2)}=\sym{Ed1}{E_d(z_1)}\,\exp\!\big(\!-\sym{Kd}{K_d}\,\sym{dz}{\Delta z}\big)\qquad(\text{constant }K_d)'],
 [S('Kd', 'R', 'K_d', 'diffuse attenuation coefficient', 'm⁻¹', 'Relative loss of downwelling irradiance per metre.', 'An AOP: it controls light for photosynthesis, heating, visibility and water classification.', [('K_d = 0.1 m⁻¹: 1 % depth', f'{C2["z_1percent_m"]:.1f} m', 'verified, illustrative'), ('K_d = 0.1 m⁻¹: 1/e depth', f'{C2["z_first_optical_depth_m"]:.0f} m', 'verified')]),
  S('Ed', 'G', 'E_d', 'downwelling irradiance', 'W m⁻² nm⁻¹', 'Decreases with depth.', 'Because it decreases, the derivative is negative and the minus sign makes K_d positive.'),
  S('z', 'K', 'z', 'depth', 'm', 'Positive downwards.', ''), S('Ed1', 'B', 'E_d(z_1)', 'irradiance at the upper depth', 'W m⁻² nm⁻¹', '', ''),
  S('Ed2', 'B', 'E_d(z_2)', 'irradiance at the lower depth', 'W m⁻² nm⁻¹', '', ''), S('dz', 'O', r'\Delta z', 'layer thickness', 'm', '', '')],
 [r'K_d=0.1\ \mathrm{m^{-1}}:\quad z_{1\%%}=\frac{\ln 100}{0.1}=%.1f\ \mathrm{m}' % C2['z_1percent_m']],
 'Ý nghĩa: Kd là phần suy giảm tương đối của độ rọi trên mỗi mét; dấu trừ làm Kd dương (slide bỏ dấu này).')

eq('kd_sp', 'Simplified model of Sathyendranath and Platt (1988, 1989) (IOP–AOP p. 14)',
 [r'\sym{Kdd}{K_{d,d}(z,\lambda)}=\frac{\sym{a}{a}+\sym{bb}{b_b}}{\sym{md}{\mu_d}},\qquad\sym{Kds}{K_{d,s}(z,\lambda)}=\frac{\sym{a}{a}+\sym{bb}{b_b}}{\sym{ms}{\mu_s}}'],
 [S('Kdd', 'R', 'K_{d,d}', 'attenuation of the direct light', 'm⁻¹', 'For the direct (Sun) component.', 'Larger when the Sun is low, because the path per metre of depth is longer.'),
  S('Kds', 'O', 'K_{d,s}', 'attenuation of the sky (diffuse) light', 'm⁻¹', 'For the scattered sky component.', ''),
  S('a', 'B', 'a', 'absorption', 'm⁻¹', 'IOP.', 'Usually the larger term.'), S('bb', 'G', 'b_b', 'backscattering', 'm⁻¹', 'IOP.', 'Light sent upward is lost from the downward stream.'),
  S('md', 'P', r'\mu_d', 'cosine for the direct light', '—', 'Cosine of the in-water direction of the direct beam.', 'Smaller cosine, faster attenuation.'),
  S('ms', 'P', r'\mu_s', 'cosine for the sky light', '—', 'Mean cosine of the diffuse light.', '')],
 [r'a=0.1,\ b_b=0.005,\ \mu_d=0.9\ (\text{illustrative}):\ \ K_{d,d}=\frac{0.105}{0.9}=0.117\ \mathrm{m^{-1}}'],
 'Ý nghĩa: Kd xấp xỉ (a + bb) chia cho cosine của hướng truyền: Mặt trời càng thấp thì suy giảm theo độ sâu càng nhanh.')

eq('kd_lee', 'Semi-analytical K_d of Lee et al. (2005) (IOP–AOP p. 14)',
 [r'\sym{Kd}{K_d(\lambda)}=(1+0.005\,\sym{th}{\theta_s})\,\sym{a}{a(\lambda)}', r'\qquad+\;4.18\,\big(1-0.52\,e^{-10.8\,\sym{a}{a(\lambda)}}\big)\,\sym{bb}{b_b(\lambda)}'],
 [S('Kd', 'R', 'K_d', 'diffuse attenuation coefficient', 'm⁻¹', 'Predicted from two IOPs and the Sun angle.', 'Absorption gets a weight near 1, backscattering a weight of several units.', [('a = 0.1, b_b = 0.005, θ = 30°', f'{C2["kd_lee_example"]:.4f} m⁻¹', 'verified, illustrative')]),
  S('th', 'O', r'\theta_s', 'solar zenith angle', 'degrees', 'Degrees are the convention of the cited paper; the slide does not state the unit.', 'Each 10° adds 5 % to the absorption term.'),
  S('a', 'B', r'a(\lambda)', 'total absorption', 'm⁻¹', 'IOP.', 'Dominates K_d in most waters.', [('contribution in the example', f'{C2["kd_lee_term_a"]:.3f} m⁻¹', 'verified')]),
  S('bb', 'G', r'b_b(\lambda)', 'backscattering', 'm⁻¹', 'IOP.', 'Its weight grows with absorption.', [('contribution in the example', f'{C2["kd_lee_term_bb"]:.4f} m⁻¹', 'verified')])],
 [r'a=0.1,\ b_b=0.005,\ \theta_s=30:\quad K_d=1.15\times0.1+%.4f=%.4f\ \mathrm{m^{-1}}' % (C2['kd_lee_term_bb'], C2['kd_lee_example'])],
 'Ý nghĩa: Kd tính được từ a, bb và góc thiên đỉnh Mặt trời; a đóng góp chính.')

# ============================================================ L2
eq('rrs_surf', 'Crossing the sea surface (IOP–AOP p. 16)',
 [r'\sym{Lw}{L_w(0^+)}=\sym{Tr}{T_r}\;\sym{Lu}{L_u(0^-)},\qquad\sym{Tr}{T_r}=\frac{1-\sym{rF}{\rho}}{\sym{n}{n_w}^{2}}\approx0.54', r'\sym{rw}{\rho}=\pi\,\sym{R}{R_{rs}}'],
 [S('Lw', 'R', 'L_w(0^+)', 'water-leaving radiance above the surface', 'W m⁻² sr⁻¹ nm⁻¹', '', 'Numerator of the remote-sensing reflectance.'),
  S('Lu', 'B', 'L_u(0^-)', 'upwelling radiance just below the surface', 'W m⁻² sr⁻¹ nm⁻¹', 'Measured in water.', 'Must be extrapolated to the surface.'),
  S('Tr', 'G', 'T_r', 'transfer factor through the surface', '—', 'Transmission loss times the spreading of the solid angle by refraction.', 'Only about half of the radiance gets out.', [('n = 1.34, normal incidence', f'{C2["interface_Tr"]:.3f}', 'verified')]),
  S('rF', 'O', r'\rho', 'surface (Fresnel) reflectance, inside T_r', '—', 'Fraction reflected at the interface.', 'Same letter as the reflectance of the second line: do not confuse them.', [('normal incidence, n = 1.34', f'{C2["fresnel_normal"]:.4f}', 'verified')]),
  S('n', 'K', 'n_w', 'refractive index of sea water', '—', '', '', [('value used', '1.34', 'typical, not on the slide')]),
  S('rw', 'P', r'\rho=\pi R_{rs}', 'water reflectance (second line)', '—', 'Dimensionless reflectance, π times R_rs.', 'This ρ is a different quantity from the Fresnel ρ.'),
  S('R', 'B', 'R_{rs}', 'remote-sensing reflectance', 'sr⁻¹', '', '')],
 [r'T_r=\frac{1-%.4f}{1.34^2}=%.3f' % (C2['fresnel_normal'], C2['interface_Tr'])],
 'Ý nghĩa: chỉ khoảng 54 % độ chói dưới mặt nước thoát ra phía trên; chữ ρ xuất hiện với hai nghĩa khác nhau trên slide.')

eq('rrs_g', 'Reflectance from backscattering and absorption, compact form (IOP–AOP p. 18)',
 [r'\sym{R}{R_{rs}(\lambda)}=\sym{G}{G}\,\frac{\sym{bb}{b_b(\lambda)}}{\sym{a}{a(\lambda)}}=\sym{T}{0.54}\,\Big(\sym{fq}{\frac{f}{Q}}\Big)\frac{\sym{bb}{b_b(\lambda)}}{\sym{a}{a(\lambda)}}'],
 [S('R', 'B', 'R_{rs}', 'remote-sensing reflectance', 'sr⁻¹', '', 'More backscattering brightens the water; more absorption darkens it.'),
  S('G', 'O', 'G', 'factor depending on the illumination', 'sr⁻¹', 'Collects everything that is not a or b_b.', 'It changes with Sun angle and sea state.'),
  S('T', 'K', '0.54', 'transfer factor through the surface', '—', 'The value of slide 16.', ''),
  S('fq', 'P', r'f/Q', 'bidirectional factor', 'sr⁻¹', 'f links irradiance reflectance to IOPs, Q links irradiance to radiance.', 'Depends on geometry and water type.'),
  S('bb', 'G', 'b_b', 'total backscattering', 'm⁻¹', '', ''), S('a', 'R', 'a', 'total absorption', 'm⁻¹', '', 'This compact form is only good while backscattering is much smaller than absorption.',
    [('b_b/a = 0.01', f'{C2["bb_over_a_excess_pct_0.01"]:.0f} % above b_b/(a+b_b)', 'verified'), ('b_b/a = 0.1', f'{C2["bb_over_a_excess_pct_0.1"]:.0f} % above', 'verified'), ('b_b/a = 0.4', f'{C2["bb_over_a_excess_pct_0.4"]:.0f} % above', 'verified')])],
 [r'\frac{b_b/a}{b_b/(a+b_b)}-1=\frac{b_b}{a}\quad\Rightarrow\quad b_b/a=0.1\ \text{gives}\ +10\,\%'],
 'Ý nghĩa: dạng gọn Rrs tỉ lệ với bb/a chỉ đúng khi bb nhỏ hơn a nhiều.')

eq('rrs_full', 'Reflectance with every constituent (IOP–AOP p. 19; bio-optical slide 3)',
 [r'\sym{R}{R_{rs}(\lambda)}=\sym{fq}{\frac{f^{\prime}(\lambda)}{Q(\lambda)}}\;\frac{\sym{bbw}{b_{b,w}}+\sym{bbp}{b_{b,p}}}{\sym{bbw}{b_{b,w}}+\sym{bbp}{b_{b,p}}+\sym{aw}{a_w}+\sym{aph}{a_{ph}}+\sym{anp}{a_{np}}+\sym{ads}{a_{ds}}}'],
 [S('R', 'B', 'R_{rs}', 'reflectance', 'sr⁻¹', '', 'The forward model: IOPs give the colour.'),
  S('fq', 'P', r"f'/Q", 'geometric factor', 'sr⁻¹', 'Value quoted on the slide.', 'Other conventions in the course use other constants; do not mix them.', [('range on the slide', '0.085 to 0.1', 'slide'), ('Practical 1 workbook constant', '0.0689', 'a different product of two constants')]),
  S('bbw', 'K', 'b_{b,w}', 'backscattering of pure water', 'm⁻¹', '', 'Largest share of b_b in clear blue water.'),
  S('bbp', 'G', 'b_{b,p}', 'backscattering of particles', 'm⁻¹', '', 'Raises the reflectance, mainly in turbid water.'),
  S('aw', 'K', 'a_w', 'absorption of water', 'm⁻¹', '', 'Dominates the red.'), S('aph', 'G', 'a_{ph}', 'absorption of phytoplankton', 'm⁻¹', '', 'Blue and about 675 nm.'),
  S('anp', 'O', 'a_{np}', 'absorption of non-algal particles', 'm⁻¹', '', 'Falls exponentially toward the red.'), S('ads', 'R', 'a_{ds}', 'absorption of dissolved matter', 'm⁻¹', '', 'Strong in the blue.')],
 [r'b_b=0.002,\ a=0.05,\ f^{\prime}/Q=0.09\ (\text{illustrative}):\ R_{rs}=0.09\times\frac{0.002}{0.052}=%.4f\ \mathrm{sr^{-1}}' % (0.09 * 0.002 / 0.052)],
 'Ý nghĩa: tử số là tán xạ ngược, mẫu số là tổng tán xạ ngược và hấp thụ của mọi thành phần.')

# ============================================================ BO1
OC = C2['oc4_coefficients']
eq('oc4', "OC4 maximum band ratio polynomial (O'Reilly and Werdell, 2019; coefficients from its Table 6)",
 [r'\log_{10}\sym{C}{\mathrm{CHL}}=\sym{a0}{a_0}+\sym{a1}{a_1}\sym{X}{X}+\sym{a2}{a_2}\sym{X}{X}^2+\sym{a3}{a_3}\sym{X}{X}^3+\sym{a4}{a_4}\sym{X}{X}^4',
  r'\sym{X}{X}=\log_{10}\!\left(\frac{\sym{blue}{\max\left[R_{rs}(443),R_{rs}(490),R_{rs}(510)\right]}}{\sym{green}{R_{rs}(555)}}\right)'],
 [S('C', 'G', r'\mathrm{CHL}', 'chlorophyll-a concentration', 'mg m⁻³', 'The output.', 'Empirical: valid for the kind of waters used to fit it, mainly open ocean.', [('ratio 0.5', f'{C2["oc4_chl_seawifs_mbr0.5"]:.1f}', 'verified, SeaWiFS'), ('ratio 1', f'{C2["oc4_chl_seawifs_mbr1"]:.2f}', 'verified'), ('ratio 2', f'{C2["oc4_chl_seawifs_mbr2"]:.2f}', 'verified'), ('ratio 5', f'{C2["oc4_chl_seawifs_mbr5"]:.2f}', 'verified'), ('ratio 10', f'{C2["oc4_chl_seawifs_mbr10"]:.3f}', 'verified')]),
  S('a0', 'K', 'a_0', 'constant term', '—', 'Sensor specific.', 'Equals log10 of the chlorophyll when the ratio is 1.', [('SeaWiFS', f'{OC["seawifs"][0]}', 'Table 6'), ('MERIS (560 nm)', f'{OC["meris"][0]}', 'Table 6'), ('OLCI (560 nm)', f'{OC["olci"][0]}', 'Table 6')]),
  S('a1', 'K', 'a_1', 'linear coefficient', '—', 'Negative: chlorophyll falls as the blue band brightens.', '', [('SeaWiFS', f'{OC["seawifs"][1]}', 'Table 6'), ('MERIS', f'{OC["meris"][1]}', 'Table 6'), ('OLCI', f'{OC["olci"][1]}', 'Table 6')]),
  S('a2', 'K', 'a_2', 'second-order coefficient', '—', '', '', [('SeaWiFS', f'{OC["seawifs"][2]}', 'Table 6'), ('MERIS', f'{OC["meris"][2]}', 'Table 6')]),
  S('a3', 'K', 'a_3', 'third-order coefficient', '—', '', '', [('SeaWiFS', f'{OC["seawifs"][3]}', 'Table 6'), ('MERIS', f'{OC["meris"][3]}', 'Table 6')]),
  S('a4', 'K', 'a_4', 'fourth-order coefficient', '—', '', '', [('SeaWiFS', f'{OC["seawifs"][4]}', 'Table 6'), ('MERIS', f'{OC["meris"][4]}', 'Table 6')]),
  S('X', 'O', 'X', 'logarithm of the maximum band ratio', '—', 'Large in clear blue water, negative in rich or turbid water.', ''),
  S('blue', 'B', r'\max[\ldots]', 'brightest of the three blue-green bands', 'sr⁻¹', '443 nm wins in clear water, then 490, then 510 as chlorophyll rises.', 'Using the maximum keeps a good signal-to-noise ratio over the whole range.'),
  S('green', 'G', r'R_{rs}(555)', 'green reference band', 'sr⁻¹', '555 nm for SeaWiFS; 560 nm for MERIS and OLCI.', '')],
 [r'\text{ratio}=2,\ X=0.3010\ (\text{SeaWiFS}):\quad\mathrm{CHL}=%.2f\ \mathrm{mg\,m^{-3}}' % C2['oc4_chl_seawifs_mbr2']],
 'Ý nghĩa: đa thức bậc 4 của log tỉ số băng cực đại cho ra log chlorophyll; hệ số tùy cảm biến.')

eq('kd490', 'Empirical K_d(490) from a band ratio (Mueller, 2000; bio-optical slide 6)',
 [r'\sym{Kd}{K_d(490)}=\sym{c0}{0.016}+\sym{c1}{0.1565}\left[\frac{\sym{L490}{L_{nw}(490)}}{\sym{L555}{L_{nw}(555)}}\right]^{\sym{p}{-1.540}}'],
 [S('Kd', 'R', 'K_d(490)', 'diffuse attenuation at 490 nm', 'm⁻¹', 'SeaWiFS version; the MODIS version uses 488 and 547 nm with the same constants.', 'A regression: valid where its training data were collected.', [('ratio 2', f'{C2["kd_mueller_ratio2"]:.4f} m⁻¹', 'verified')]),
  S('c0', 'K', '0.016', 'offset', 'm⁻¹', 'Limit for very blue water.', ''), S('c1', 'K', '0.1565', 'amplitude', 'm⁻¹', '', ''),
  S('p', 'P', '-1.540', 'exponent', '—', 'Negative: a bluer ratio means clearer water.', ''),
  S('L490', 'B', 'L_{nw}(490)', 'normalised water-leaving radiance at 490 nm', 'mW cm⁻² µm⁻¹ sr⁻¹', 'The slide uses normalised radiances, not reflectances.', 'A ratio of normalised radiances differs from a ratio of reflectances by the ratio of the solar irradiances.'),
  S('L555', 'G', 'L_{nw}(555)', 'normalised water-leaving radiance at 555 nm', 'mW cm⁻² µm⁻¹ sr⁻¹', '', '')],
 [r'\text{ratio}=2:\quad K_d=0.016+0.1565\times2^{-1.540}=%.4f\ \mathrm{m^{-1}}' % C2['kd_mueller_ratio2']],
 'Ý nghĩa: công thức hồi quy tính Kd(490) từ tỉ số hai băng; tỉ số càng xanh thì nước càng trong.')

eq('giop', 'Building blocks of a semi-analytical inversion (GIOP-DC, Werdell et al. 2009, as drawn on bio-optical slide 7)',
 [r'\sym{a}{a(\lambda)}=\sym{adg}{a_{dg}(\lambda)}+\sym{aph}{a_{ph}(\lambda)}+\sym{aw}{a_w(\lambda)},\qquad\sym{bb}{b_b(\lambda)}=\sym{bbp}{b_{bp}(\lambda)}+\sym{bbw}{b_{bw}(\lambda)}',
  r'\sym{sb}{b_{bp}^{*}(\lambda)}=\left(\frac{\lambda}{\lambda_0}\right)^{-\sym{eta}{\eta}},\qquad\sym{sa}{a_{dg}^{*}(\lambda)}=\exp\!\big[-\sym{S}{S_{dg}}\,(\lambda-\lambda_0)\big]'],
 [S('a', 'R', 'a', 'total absorption', 'm⁻¹', 'Sum of three parts.', ''), S('bb', 'G', 'b_b', 'backscattering', 'm⁻¹', 'The drawing labels this line b; the symbols on it are backscattering terms.', ''),
  S('adg', 'O', 'a_{dg}', 'detritus plus dissolved matter', 'm⁻¹', 'One term, because the two spectra look alike.', 'They cannot be separated from colour alone.'),
  S('aph', 'G', 'a_{ph}', 'phytoplankton absorption', 'm⁻¹', 'Shape from the Chl-dependent law.', '', [('normalised value on the slide', '0.055 at 443 nm', 'slide 7')]),
  S('aw', 'K', 'a_w', 'water', 'm⁻¹', 'Known.', ''), S('bbp', 'G', 'b_{bp}', 'particle backscattering', 'm⁻¹', 'Amplitude retrieved.', ''), S('bbw', 'K', 'b_{bw}', 'water backscattering', 'm⁻¹', 'Known.', ''),
  S('sb', 'B', 'b_{bp}^{*}', 'spectral shape of particle backscattering', '—', 'Equals 1 at the reference wavelength.', ''), S('eta', 'P', r'\eta', 'backscattering slope', '—', 'Estimated as in QAA.', ''),
  S('sa', 'B', 'a_{dg}^{*}', 'spectral shape of a_dg', '—', 'Equals 1 at the reference wavelength.', ''), S('S', 'P', 'S_{dg}', 'slope of a_dg', 'nm⁻¹', 'Fixed before the fit.', 'The retrieval depends on this assumption.', [('GIOP-DC on the slide', '0.024', 'slide 7'), ('QAA on the slide', '0.015', 'slide 7')])],
 [r'S_{dg}=0.015,\ \lambda=412,\ \lambda_0=443:\quad a_{dg}^{*}=e^{0.015\times31}=%.3f' % math.exp(0.015 * 31)],
 'Ý nghĩa: giả định dạng phổ của từng thành phần, rồi tìm biên độ sao cho Rrs mô phỏng khớp Rrs đo được.')

# ============================================================ BO2
eq('rmslog', 'Root-mean-square error in logarithmic units (slide 14 quotes its value; the definition is the usual one)',
 [r'\sym{e}{\mathrm{RMSE_{log}}}=\sqrt{\frac{1}{\sym{N}{N}}\sum_{i=1}^{N}\Big(\log_{10}\sym{s}{C_i^{sat}}-\log_{10}\sym{m}{C_i^{situ}}\Big)^{2}}'],
 [S('e', 'R', r'\mathrm{RMSE_{log}}', 'error in log10 units', '—', 'Typical distance between satellite and field values on a logarithmic scale.', 'Convert it to a factor with a power of ten.', [('0.31', f'factor {C2["rms_log_factor_0p31"]:.2f}', 'verified'), ('global SeaWiFS comparison', '0.31', 'slide 14, Gregg and Casey 2004')]),
  S('N', 'K', 'N', 'number of matchups', '—', '', '', [('slide 14 figure', '4168', 'read from the figure')]),
  S('s', 'B', 'C_i^{sat}', 'satellite chlorophyll', 'mg m⁻³', '', ''), S('m', 'G', 'C_i^{situ}', 'field chlorophyll', 'mg m⁻³', '', 'It has errors too: the comparison is never perfect.')],
 [r'\mathrm{RMSE_{log}}=0.31:\quad 10^{0.31}=%.2f' % C2['rms_log_factor_0p31']],
 'Ý nghĩa: sai số 0,31 trên thang log10 tương đương sai khác khoảng gấp 2 lần.')

eq('ndwi', 'Water indices for Landsat-8 (bio-optical slide 18: McFeeters 1996; Xu 2006)',
 [r'\sym{n}{\mathrm{NDWI}}=\frac{\sym{g}{B_3}-\sym{nir}{B_5}}{\sym{g}{B_3}+\sym{nir}{B_5}},\qquad\sym{m}{\mathrm{MNDWI}}=\frac{\sym{g}{B_3}-\sym{sw}{B_6}}{\sym{g}{B_3}+\sym{sw}{B_6}}'],
 [S('n', 'B', r'\mathrm{NDWI}', 'normalised difference water index', '—', 'Water is typically above 0, but the threshold depends on the scene.', 'Weak in turbid water, where the near-infrared signal is not negligible.', [('B3 = 0.060, B5 = 0.020', f'{C2["ndwi_example"]:.2f}', 'verified, illustrative')]),
  S('m', 'P', r'\mathrm{MNDWI}', 'modified index', '—', 'Uses the short-wave infrared.', 'More robust against built-up areas and suspended sediment.', [('B3 = 0.060, B6 = 0.005', f'{C2["mndwi_example"]:.2f}', 'verified, illustrative')]),
  S('g', 'G', 'B_3', 'green band', 'reflectance', 'Landsat-8 band 3.', ''), S('nir', 'R', 'B_5', 'near-infrared band', 'reflectance', 'Landsat-8 band 5.', 'Water absorbs strongly there.'),
  S('sw', 'O', 'B_6', 'short-wave infrared band', 'reflectance', 'Landsat-8 band 6 (SWIR1).', 'Water absorbs even more strongly.')],
 [r'B_3=0.060,\ B_5=0.020,\ B_6=0.005:\quad\mathrm{NDWI}=%.2f,\quad\mathrm{MNDWI}=%.2f' % (C2['ndwi_example'], C2['mndwi_example'])],
 'Ý nghĩa: nước hấp thụ mạnh ở hồng ngoại nên hiệu giữa băng xanh lá và băng hồng ngoại dương trên mặt nước.')

# ============================================================ V
eq('fresnel', 'Reflection of unpolarised light at a flat sea surface (standard physics; it checks two numbers quoted in film part 2)',
 [r'\sym{r}{\rho(\theta_i)}=\tfrac12\,(A+B),\qquad\sin\sym{ti}{\theta_i}=\sym{n}{n_w}\,\sin\sym{tt}{\theta_t}',
  r'A=\dfrac{\sin^2(\sym{ti}{\theta_i}-\sym{tt}{\theta_t})}{\sin^2(\sym{ti}{\theta_i}+\sym{tt}{\theta_t})},\qquad B=\dfrac{\tan^2(\sym{ti}{\theta_i}-\sym{tt}{\theta_t})}{\tan^2(\sym{ti}{\theta_i}+\sym{tt}{\theta_t})}'],
 [S('r', 'R', r'\rho', 'Fresnel reflectance', '—', 'Fraction of incident light reflected by a flat surface.', 'Rises steeply at grazing angles: that is why the low Sun paints the sea red.', [('normal incidence', f'{100 * C2["fresnel_normal"]:.1f} %', 'verified; film: 2 %'), ('60°', f'{100 * C2["fresnel_60deg"]:.1f} %', 'verified'), ('75°', f'{100 * C2["fresnel_75deg"]:.1f} %', 'verified; film: 21 %')]),
  S('ti', 'B', r'\theta_i', 'angle of incidence in air', 'degrees', 'Measured from the vertical.', ''),
  S('tt', 'G', r'\theta_t', 'angle in water', 'degrees', 'From the Snell–Descartes law.', 'Never exceeds about 48°.', [('largest value', f'{C2["critical_angle_deg"]:.1f}°', 'verified')]),
  S('n', 'K', 'n_w', 'refractive index of water', '—', '', '', [('value used', '1.34', 'typical')])],
 [r'\theta_i=75^\circ:\ \theta_t=\arcsin\frac{\sin75^\circ}{1.34}=46.1^\circ\ \Rightarrow\ \rho=%.3f' % C2['fresnel_75deg']],
 'Ý nghĩa: phản xạ gương trên mặt biển khoảng 2 % khi chiếu thẳng đứng và khoảng 21 % ở góc 75 độ.')

GIST = {
 'rad_def': 'Emittance and irradiance are integrals of radiance weighted by the cosine of the angle.',
 'rrs_def': 'Remote-sensing reflectance is the radiance leaving the water divided by the irradiance falling on it.',
 'planck': "A black body's radiance depends only on temperature and wavelength.",
 'stefan_wien': 'Hotter bodies emit much more (fourth power) and peak at shorter wavelengths.',
 'kepler3': 'The period is set by the distance from the centre of the Earth.',
 'gsd': 'Pixel size on the ground is the viewing angle of one detector times the altitude.',
 'atm': 'The sensor sees a sum of atmospheric, surface and water signals; the water part is about one tenth.',
 'malus': 'A polariser passes a fraction set by the squared cosine of the angle.',
 'ssh': 'Sea height is satellite altitude minus measured range; removing the geoid leaves the dynamic topography.',
 'radar_wl': 'Wavelength is the speed of light divided by the frequency.',
 'geostro': 'A sloping sea surface balances the Coriolis force and gives the current.',
 'irr3': 'Scalar irradiance counts all directions equally; plane irradiance weights them by the cosine.',
 'avgcos': 'Average cosines describe how directional the light field is.',
 'kd_def': 'The diffuse attenuation coefficient is the relative decrease of downwelling irradiance per metre.',
 'kd_sp': 'Attenuation is absorption plus backscattering divided by the cosine of the light direction.',
 'kd_lee': 'Attenuation predicted from absorption, backscattering and the Sun angle.',
 'rrs_surf': 'About half of the upwelling radiance crosses the surface.',
 'rrs_g': 'Reflectance grows with backscattering and falls with absorption.',
 'rrs_full': 'Backscattering over backscattering plus all absorptions, times a geometric factor.',
 'oc4': 'Chlorophyll from the brightest blue-green band divided by the green band.',
 'kd490': 'A regression between a two-band ratio and the attenuation at 490 nm.',
 'giop': 'Assume the spectral shapes, retrieve the amplitudes.',
 'rmslog': 'An error measured on a logarithmic scale is a multiplicative error.',
 'ndwi': 'Water is dark in the infrared, so the normalised difference with the green band is positive.',
 'fresnel': 'Surface reflection is small when the Sun is high and large at grazing angles.',
}
for _k, _v in GIST.items(): EQS[_k]['gist'] = _v
SLIDE_FS.update({'rad_def': 30, 'rrs_def': 36, 'planck': 32, 'stefan_wien': 36, 'kepler3': 32, 'gsd': 34, 'atm': 34, 'malus': 36, 'ssh': 34, 'radar_wl': 36, 'geostro': 32, 'irr3': 28, 'avgcos': 30, 'kd_def': 30, 'kd_sp': 30,
                 'kd_lee': 30, 'rrs_surf': 30, 'rrs_g': 32, 'rrs_full': 26, 'oc4': 28, 'kd490': 30, 'giop': 28, 'rmslog': 28, 'ndwi': 30, 'fresnel': 30})
NEW_EQS = list(GIST)
