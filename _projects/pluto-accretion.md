---
title: Radiative Accretion Disk Simulations with PLUTO
start: 2026-08
period: 2026
place: CAMK, Warsaw, Poland
description: Adapting MHD simulations of disks around stars to an accretion disk around a black hole, with radiation coupling and a classifier in place of the passive tracer.
image: projects/pluto-accretion/cover
author: Fritz Agildere
---
> Supervised by Dr. Miljenko Čemeljić at the Nicolaus Copernicus Astronomical Center of the Polish Academy of Sciences in Warsaw, with Sukalpa Kundu as daily supervisor.

During a research internship at CAMK, I built two dimensional radiation hydrodynamic simulations of a thin accretion disk around a supermassive
black hole in the PLUTO code[^1] starting from an existing setup for disks around magnetized stars. Most of the work went into a problem that
appeared only with radiation, when the passive tracer that marks the disk stopped following the gas. I replaced it with a classifier that decides
from the state of each cell alone, validated it against the tracer, and then ran the radiation setup at two resolutions until both settled into a
steady state. The [report](https://cdn.jsdelivr.net/gh/fritzali/notes@main/CAMK/report/report.pdf) and the
[slides](https://cdn.jsdelivr.net/gh/fritzali/notes@main/CAMK/presentation/FINAL/build/flat.pdf) go into more detail, and all setups, the analysis
notebook, and the plotting scripts are on [GitHub](https://github.com/fritzali/notes/tree/main/CAMK) together with the modified PLUTO sources.

### Accretion Disks

Active galactic nuclei are thought to be powered by gas that falls onto a supermassive black hole. Since the gas keeps its angular momentum, it
settles into a disk in which an effective viscosity moves angular momentum outward and lets mass spiral inward. In the standard picture of Shakura
and Sunyaev[^2] the disk is geometrically thin, the viscous stress is a fraction {% include m.html tex="\alpha" %} of the pressure, and the
gravitational energy released by the inflow is turned into heat and radiated away where it is released. A steady disk with a stress free inner edge
at the radius {% include m.html tex="R_\mathrm{in}" %} then has the surface density

{% include md.html tex="\Sigma_\mathrm{ss} = \frac{\dot M}{3 \pi \nu} \left( 1 - \sqrt{\frac{R_\mathrm{in}}{R}} \kern+0.5pt\right)" %}

for an accretion rate {% include m.html tex="\smash{\dot M}" %} and a kinematic viscosity {% include m.html tex="\nu" %} at the cylindrical
radius {% include m.html tex="R" %} so that mass, viscosity, and structure are tied together. Radiation pressure limits the accretion through the Eddington
luminosity, at which it balances gravity on ionized gas. Near a tenth of this limit, the inner regions of such disks are dominated by radiation
pressure, and there the standard disk is thermally and viscously unstable as shown by Lightman and Eardley[^3] and by Shakura and Sunyaev[^4] again.
Whether real disks follow this prediction can only be decided by simulations that follow gas and radiation together in time.

### Base Model

The starting point is a setup from a numerical atlas of disks around magnetized stars by Čemeljić[^5] which solves the equations of viscous and
resistive magnetohydrodynamics. Its initial disk follows the analytic thin viscous disk of Kluźniak and Kita[^6] with an aspect
ratio {% include m.html tex="\epsilon = H / R" %} of one tenth and sits inside a corona in hydrostatic equilibrium. Viscosity and resistivity follow
an {% include m.html tex="\alpha" %} prescription and are restricted to the disk by a passive tracer. This tracer is advected with the flow and starts
at one in the disk and zero in the corona. To keep the disk thin without radiation, the setup also removes part of the viscous and Ohmic heat
wherever the tracer marks disk material.

All runs here are two dimensional in spherical coordinates, with the radius {% include m.html tex="r" %} and the polar
angle {% include m.html tex="\theta" %} as well as axial and equatorial symmetry, so only one quarter of the meridional plane is simulated. The
cylindrical radius {% include m.html tex="R" %} and the height {% include m.html tex="z" %} above the midplane describe the disk in its natural
geometry.

### Stellar Runs

Before adapting anything, I ran the stellar setups of the atlas in hydrodynamics, magnetohydrodynamics, and resistive magnetohydrodynamics to get to
know the code and the model. Lengths there are measured in stellar radii and times in rotation periods of the star, which spins at a tenth of the
orbital rate at its surface. For a young star of half a solar mass and two solar radii, an orbit at the surface takes about eleven hours and a
rotation about four and a half days. The domain reaches from the stellar surface to thirty stellar radii, the disk starts at a little less than
two stellar radii, and the star carries a dipole field in the magnetic runs, with more complex configurations available as well.

In the resistive run, the closed dipole opens up early on. Field lines anchored in the star stretch outward into the corona, while those that
thread the disk stand nearly upright.

{% include figure.html src="projects/pluto-accretion/star" alt="Density and magnetic field lines of the resistive stellar run" caption="Density and poloidal magnetic field lines of the resistive stellar run over ten rotation periods of the star, mirrored about the axis and the midplane, with lengths in stellar radii." %}

### Black Hole

For a black hole, I first replaced only the stellar surface with an absorbing inner boundary that lets gas and radiation flow only inward, and kept
Newtonian gravity. Then I replaced Newtonian gravity with the pseudo Newtonian potential of Paczyński and Wiita[^7]

{% include md.html tex="\Phi = -\frac{G M}{r - r_s}" %}

with the Schwarzschild radius {% include m.html tex="r_s = 2 G M / c^2" %} which reproduces the innermost stable circular orbit of a nonrotating
black hole at six gravitational radii {% include m.html tex="r_g = G M / c^2" %} within Newtonian dynamics. Lengths are measured in these radii,
times in {% include m.html tex="t_g = r_g / c" %} and velocities in units of the speed of light. The domain reaches from just outside 2 to 30
gravitational radii on a logarithmic radial grid, and the disk starts at a radius of six. At the outer boundary, the analytic disk is fed in
again in a narrow wedge around the midplane, while inflow of coronal gas is blocked. Without radiation, nothing else sets a scale, so these
runs hold for any black hole mass.

{% include figure.html src="projects/pluto-accretion/map" alt="Density of the disk and corona around the black hole in the meridional plane" caption="Density of the classifier driven hydrodynamic run without radiation over its thousand gravitational times, mirrored about the axis and the midplane. The cover image of this article comes from the same run, with artificial asymmetries added for display purposes." %}

### Radiation & Units

Radiation uses the two moment module of PLUTO[^8]<sup>,</sup>[^9] without relativistic corrections and with the full speed of light. Opacities and
the radiation constant bring physical scales into the equations, so the units have to be fixed. A black hole of a hundred million solar masses gives
a gravitational radius of about {% include m.html tex="1.5 \times 10^{13} \, \mathrm{cm}" %} and a gravitational time of about eight minutes. The
density unit of {% include m.html tex="5.8 \times 10^{-10} \, \mathrm{g \, cm^{-3}}" %} together with a viscosity
parameter {% include m.html tex="\alpha = 0.5" %} roughly balances viscous heating and radiative cooling in the initial disk, which corresponds to
accretion at about a tenth of the Eddington rate. The artificial cooling of the base model is switched off, since the radiation now carries the
heat away.

The opacities include free free and bound free absorption after Kramers[^10] and Thomson scattering for a hydrogen mass fraction of 0.70 and a
0.02 metal mass fraction. PLUTO treats scattering as coherent, so electron scattering never exchanges energy between gas and radiation. In active
galactic nuclei, however, Compton scattering keeps the gas close to the radiation temperature, and without it viscous heating drove the inner disk
to temperatures of ten to a hundred billion kelvin until overpressured bubbles broke it apart. The setup therefore adds the effective absorption
opacity

{% include md.html tex="\kappa_C = \kappa_\mathrm{es} \frac{4 k_B T_r^4}{m_e c^2 \left( T_g + T_r \right) \left( T_g^2 + T_r^2 \right)}" %}

for the gas temperature {% include m.html tex="T_g" %} and the radiation temperature {% include m.html tex="T_r" %} whose absorption term
reproduces the nonrelativistic Compton exchange rate exactly

{% include md.html tex="\Lambda_C = 4 \rho \kappa_\mathrm{es} c E_r \frac{k_B \left( T_g - T_r \right)}{m_e c^2}" %}

since the difference of the temperatures cancels against the difference of their fourth powers. The Compton part moves from scattering to
absorption, so the total extinction stays that of Thomson scattering and only the energy exchange changes. Further safeguards hold the rate fixed
above a billion kelvin and switch the exchange off in the corona and in gas that moves faster than nine tenths of the speed of light.

### Disk Classifier

Once radiation is switched on, the passive tracer stays at its initial distribution while the disk itself evolves, and with it viscosity and
opacities act in the wrong places. Instead of hunting down the cause, I replaced the tracer with a classifier called DiskFraction that derives disk
membership from the current state of each cell. It compares the density with a corona reference {% include m.html tex="\rho_c" %} and a disk
reference {% include m.html tex="\rho_d" %} at that radius through the relative position

{% include md.html tex="s = \frac{\log \rho - \log \rho_c}{\max\left( \log \rho_d - \log \rho_c, 0.5 \right)}" %}

in logarithmic density, and combines this with the rotation velocity {% include m.html tex="v_\phi" %} compared to the Keplerian one through the
logistic function {% include m.html tex="\sigma" %} as

{% include md.html tex="f = \sigma\left( \frac{s - 1/6}{0.3} \right) \sigma\left( \frac{\left| v_\phi \right| \sqrt{R} - 0.5}{0.1} \right)" %}

so that only dense and rotating gas counts as disk. Soft transitions instead of hard cuts keep viscosity and opacities from jumping between
neighboring cells, which keeps the runs stable, and let the classifier behave like the passive tracer, whose edge is also spread over a few cells.
The references live in radial bins and are built from the classification itself. After every step, the corona reference becomes the mean density
weighted with {% include m.html tex="1 - f" %} and the disk reference the mean density weighted with {% include m.html tex="f" %} and both are
smoothed in time with a fixed time constant of six gravitational times.

A first version used a fixed weight per update instead, so the memory of the references depended on resolution. At high resolution, the disk
reference then fell below the corona reference after a disruption of the disk, so that dense gas counted as corona, and since the references kept
being built from the classification, this inversion sustained itself. The final version therefore requires a span of at least half a decade between
both references, repairs bins with a smaller span from their neighbors, and uses the time constant above, so that the classifier corrects its own
errors instead of locking them in.

### Validation

To test the classifier, I ran the black hole setup without radiation in hydrodynamics, magnetohydrodynamics, and resistive magnetohydrodynamics, each
twice. In the first run, the tracer decides where the disk physics acts, in the second the classifier, while the tracer is still advected passively
and can be compared. These runs still used the first version of the classifier. As a first step, I therefore ported the final version from the C
code to Python and applied it after the fact to the saved states of the tracer driven runs, every five gravitational times with the same time
constant. Run with the settings of the first version instead, the port reproduces the classification stored by the classifier driven runs to better
than half a percent in every cell.

Weighted by mass, the final classifier agrees with the tracer to about 95 percent in all three runs. Most of the remaining difference comes from the
soft transitions, since the classifier stays slightly below one inside the disk, and with a hard cut at one half, both agree on 99.4 to 99.8 percent
of the mass. Weighted by volume, the agreement dips to between 88 and 90 percent around five hundred gravitational times, while the surface layer is
most disturbed, and recovers to between 92 and 97 percent by the end.

{% include figure.html src="projects/pluto-accretion/agreement" alt="Agreement between classifier and tracer over time in three runs without radiation" caption="Agreement between classifier and passive tracer over time in the three setups without radiation, weighted by mass as solid and by volume as dashed lines, for the final classifier applied after the fact to the tracer driven runs on the left and for the first version within the classifier driven runs on the right." %}

Within the classifier driven runs, the first version reaches the same 95 percent by mass, while by volume it dips to between 84 and 87 percent and
falls to about 78 percent at the end of the hydrodynamic run. Tracer and classifier still mark the same disk body there, but the tracer extends further
into the lifted surface layer. This gas left the disk in density and rotation, so the classifier counts it as corona, while the tracer remembers its origin.
In the magnetic runs, the lifted layer stays closer to the disk, and the agreement by volume recovers to 94 and 96 percent by the end.

{% include figure.html src="projects/pluto-accretion/validation" alt="Passive tracer and classifier in the classifier driven hydrodynamic run at three times" caption="Passive tracer on top and classifier below within the classifier driven hydrodynamic run without radiation at three times, with one for disk and zero for corona." %}

Whichever field decides where the disk physics acts, the runs evolve much the same. The disks match closely in all three setups, and the largest
difference is the denser gas above the inner disk at the end of the classifier driven hydrodynamic run, where the lifted gas no longer counts as disk.

{% include figure.html src="projects/pluto-accretion/compare" alt="Density of the three setups without radiation, driven by the tracer and by the classifier" caption="Density in the hydrodynamic, magnetohydrodynamic, and resistive magnetohydrodynamic setups without radiation physics over their thousand gravitational times, driven by the passive tracer on the left and by the classifier on the right." %}

With radiation, the passive tracer keeps its initial wedge for the entire run, while the classifier still marks the dense and rotating gas.

### Evolution

With the Compton coupling and the classifier in place, I ran the radiation setup twice. The low resolution run LR uses 90 by 45 cells and reaches
fifty thousand gravitational times, the high resolution run HR uses 120 by 90 cells and reaches forty thousand, which corresponds to about 230 days
for this black hole mass. LR still uses the first version of the classifier and HR the final one, so not every difference between both comes from
resolution alone. In the first few hundred gravitational times, the disk adjusts to the radiation. It inflates, a dense layer forms at its surface,
and this layer breaks up into sheets that are lifted to several gravitational radii above the midplane.

{% include figure.html src="projects/pluto-accretion/early" alt="Density of the high resolution radiation run at six early times" caption="Density of the high resolution radiation run during the first six hundred gravitational times." %}

After this, both runs part ways. In HR, the disk is blown apart, its mass falls to about one sixtieth of the initial value within two thousand
gravitational times, and it stays fragmented until it is rebuilt between about ten and fifteen thousand gravitational times. In LR, the disk mass
declines smoothly without any breakup, most likely because the stronger numerical diffusion at low resolution damps the growing perturbations. In
both runs, the corona loses most of its mass early and is not replenished, since the outer boundary blocks its inflow. A run counts as steady once
running means of disk mass, radiation energy, accretion rate, and luminosity all stay within two standard errors of their mean over
the last fifth of the run, which happens after 23725 gravitational times for HR and after 9225 for LR.

{% include figure.html src="projects/pluto-accretion/masses" alt="Total, disk, and corona mass of both radiation runs over time" caption="Total mass, disk mass, and corona mass split by the classifier over time, for the high resolution run as solid and the low resolution run as dashed lines." %}

### Steady State

In the steady state, the disk is thinner than at the start, with an aspect ratio of about 0.057 in HR and 0.042 in LR at a radius of ten, so that LR
resolves a scale height with barely one cell. The corona has drained to the density floor. A faint stream falls toward the black hole at
intermediate altitudes, which appears as a diagonal band in the averaged density.

{% include figure.html src="projects/pluto-accretion/domain" alt="Density of the high resolution run initially and averaged over the steady state" caption="Density of the high resolution run initially and averaged over its last ten thousand gravitational times, with the inner and outer boundary as thin arcs." %}

Most of the accretion happens close to the midplane. At most radii, half of the net inflow passes within one to three degrees of it and nine
tenths within five to eight degrees, while the disk surface sits between five and nine degrees, so about nine tenths of the inflow passes through the
disk. Above the disk, the angular distribution shows a second and much weaker maximum between about 20 and 50 degrees of elevation at around one
percent of the peak. This is the faint stream, which may well be an artifact, since the corona starts from hydrostatic equilibrium in the Newtonian
potential but evolves in the deeper pseudo potential, and the outer boundary changes from the fed in disk near the midplane to blocked inflow at
higher latitudes.

{% include figure.html src="projects/pluto-accretion/angular" alt="Angular distribution of the net inflow at six radii in the high resolution run" caption="Distribution of the net inflow over the elevation above the midplane at six radii in the high resolution run, averaged over its steady state and relative to the peak at each radius." %}

The accretion rate is flat in radius out to about seventeen gravitational radii in both runs, so the inner disk is in inflow equilibrium. At the
inner boundary, it reaches 0.073 of the Eddington rate in HR and 0.091 in LR, or about a third of a solar mass per year, and the corona carries about
an eighth of it. The luminosity at the outer boundary is 0.056 and 0.070 of the Eddington luminosity, so both runs convert about 4.8 percent of the
accreted rest mass into radiation, somewhat below the one sixteenth that gas releases on its way down to the innermost stable orbit in this
potential. Part of the heat released close to the black hole is therefore advected inward instead of being radiated.

{% include figure.html src="projects/pluto-accretion/mdot" alt="Accretion rate against radius in total and split into disk and corona for both runs" caption="Time averaged accretion rate relative to the Eddington rate against radius in total and split into disk and corona, for the high resolution run as solid and the low resolution run as dashed lines." %}

The surface density lies below the steady profile for the measured accretion rate at almost all radii, apart from a ring around seventeen
gravitational radii where the inflow equilibrium ends. Inverting the steady profile for an effective viscosity parameter gives two to three times
the prescribed value in both runs, so angular momentum is carried more efficiently than the prescription alone allows. This additional transport
may come from resolved flows like the waves below or from numerical effects, which cannot be separated here.

{% include figure.html src="projects/pluto-accretion/sigma" alt="Surface density with the steady profile and the effective viscosity parameter of both runs" caption="Time averaged surface density with its standard error and the steady profile for the measured accretion rate as dashed lines, and the effective viscosity parameter relative to the prescribed value." %}

The thermal balance of the disk is set by the Compton exchange. Between radii of eight and fifteen, viscous heating would double the thermal energy
of the gas at the midplane within about a fifth of a gravitational time, Compton cooling removes it slightly faster, and Kramers absorption is two to
three orders of magnitude slower. Heating and cooling therefore balance closely, with a ratio of about 0.8 to 0.9 in both runs.

{% include figure.html src="projects/pluto-accretion/heating" alt="Heating and cooling times at the midplane and the ratio of heating to cooling" caption="Midplane times for viscous heating, Compton cooling, and Kramers cooling in the high resolution run with the inverse orbital frequency for comparison, and the ratio of viscous heating to radiative cooling in both runs. Lines are medians over the steady state and bands the central two thirds." %}

This balance is reached far from thermodynamic equilibrium, however. The median gas temperature at the midplane falls from about 170 million kelvin
at a radius of six to about ten million at sixteen, while the radiation stays near 80 thousand kelvin, so the gas is a hundred to almost two
thousand times hotter than the radiation. Since the Compton rate grows with the difference of temperatures, the gas has to heat up this far
before it can radiate the viscous heat. The corona is hotter still and exceeds a hundred billion kelvin.

{% include figure.html src="projects/pluto-accretion/thermal" alt="Gas temperature and ratio of gas to radiation temperature averaged over the steady state" caption="Gas temperature and its ratio to the radiation temperature in the high resolution run, averaged over its last ten thousand gravitational times." %}

### Density Waves

Both runs carry quasiperiodic density waves in their steady states. In the relative perturbation of the surface density, they appear as ridges that
start near the innermost stable orbit and travel outward beyond the ring at seventeen gravitational radii. Their amplitude grows from about a
quarter of the mean surface density near the inner boundary to about four fifths further out, so the waves are strongly nonlinear. The power
spectra peak at the same period of roughly 350 gravitational times in both runs, about two days for this black hole mass.

{% include figure.html src="projects/pluto-accretion/waves" alt="Relative surface density perturbation of the high resolution run against radius and time" caption="Relative perturbation of the surface density in the high resolution run over its last three thousand gravitational times at the dense output cadence. The dotted line marks the innermost stable orbit." %}

At this period, the phase of the perturbation grows steadily with radius, and its slope gives a phase speed of about 0.019 of the speed of light
between radii of four and seventeen in both runs. This is about twice the sound speed including radiation pressure and six and a half times that of
the gas alone, so the waves are no plain sound waves, and their nature remains open. That the period is the same in both runs despite their
different resolutions and classifier versions suggests that the setup sets it rather than the numerics. It lies close to the thermal
time {% include m.html tex="1 / \alpha \Omega" %} of about 330 gravitational times at the outer boundary, which hints at an origin there.

{% include figure.html src="projects/pluto-accretion/speed" alt="Phase of the density waves against radius and their phase speed compared with sound speeds" caption="Phase of the surface density perturbation at the peak period relative to the dotted reference radius, with filled points where the coherence is significant, and the local phase speed compared with the adiabatic, isothermal, and gas sound speeds and the mean radial velocity." %}

### Limitations

Several features of the setup limit how far the results can be read physically. The sound speed in the viscosity comes from the initial disk and
stays fixed in time, so the stress cannot grow when the gas heats up. This removes exactly the feedback that drives the instability of radiation
pressure dominated disks, and the stable steady states are therefore no test of it. The boundaries set the supply of gas and never refill the
corona, and the mass budget of the steady state does not close by about three percent in the inner disk and eighteen percent over the whole domain.
The gas temperatures reach far beyond the validity of the nonrelativistic Compton rate in the corona, and the plunging gas inside about four
gravitational radii moves faster than light in the pseudo potential. Finally, the runs are axisymmetric and hydrodynamic, so the turbulence that
magnetic fields would drive is replaced by the viscosity prescription.

### Outlook

The classifier made long radiation runs possible in a setup where the tracer could no longer keep track of the disk, and both runs reached steady
states at about a tenth of the Eddington rate with closely balanced Compton cooling, strong effective transport, and outward traveling waves.
Whether these features are physical or result from the fixed sound speed, boundaries, and missing high temperature physics has to be tested
next.

### Future Work

The plan for these tests changes one thing at a time and measures each step against the HR run. In the quarter plane, the outer boundary moves out
to a few hundred gravitational radii with a damping zone that lets waves leave, the corona is rebuilt in equilibrium with the pseudo Newtonian
potential, and a ring or a large torus far outside supplies the gas instead of the analytic disk. This shows whether the wave period and the faint
stream come from the setup. Only then does the viscosity take its sound speed from the evolving total pressure, which may turn the steady state into
cycles of heating and cooling.

A run over both hemispheres then checks whether the symmetry about the midplane hides any physics. Spiral waves and vortices vary with azimuth and
need a run in the equatorial plane, which takes its vertical structure and effective viscosity from the axisymmetric steady state. Both views are
calibrated against each other, with the transport by spirals and vortices returning to the axisymmetric run as an additional viscosity, until
neither changes much. Three dimensional runs become necessary only if these structures are strong, for a tilted disk, or for turbulence driven by
magnetic fields.

A [scaling test](https://github.com/fritzali/notes/tree/main/CAMK/PLUTO/Scaling_Test) of the HR run shows that the two dimensional plan fits a
laptop, research cloud credits, or a small development allocation, while even a coarse three dimensional run would need a dedicated allocation on a
national or European system. At the end, the plan should show whether the waves and the stream survive realistic boundaries, whether the disk stays
steady once its viscosity follows its own pressure, and whether three dimensional radiation magnetohydrodynamics is needed at all.

> After the internship, I found why the tracer stops following the gas. With nonrelativistic radiation, PLUTO 4.4 Patch 4 restricts the hydrodynamic
> update to the fluid variables, and since passive scalars are stored after the radiation variables, their fluxes are computed but never applied.
> The conserved tracer density therefore keeps its initial value in every cell, so the tracer only changes as the density does and even rises
> above one where the gas thins out. A patch of five lines in two source files fixes this, and a short test confirms that the tracer then follows
> the gas while all other variables stay exactly the same. The radiation setups also enabled consistent multifluid advection, which makes the fluxes
> of a single tracer invalid once the fix is in place and has to be disabled. The disk gas supplied at the outer boundary also needs a corrected tracer
> value. With these changes, a full high resolution run reaches nearly the same steady state as the classifier run above, only earlier. The classifier
> results therefore hold, and future radiation runs can again use the tracer. The fix is detailed
> [here](https://github.com/fritzali/notes/tree/main/CAMK/PLUTO) and was reported to the PLUTO developers.

[^1]: A. Mignone and others, *PLUTO: A Numerical Code for Computational Astrophysics*, The Astrophysical Journal Supplement Series, 2007
[^2]: N. I. Shakura, R. A. Sunyaev, *Black Holes in Binary Systems. Observational Appearance*, Astronomy and Astrophysics, 1973
[^3]: A. P. Lightman, D. M. Eardley, *Black Holes in Binary Systems: Instability of Disk Accretion*, The Astrophysical Journal, 1974
[^4]: N. I. Shakura, R. A. Sunyaev, *A Theory of the Instability of Disk Accretion on to Black Holes and the Variability of Binary X-Ray Sources*, Monthly Notices of the Royal Astronomical Society, 1976
[^5]: M. Čemeljić, *Atlas of Numerical Solutions for Star-Disk Magnetospheric Interaction*, Astronomy and Astrophysics, 2019
[^6]: W. Kluźniak, D. Kita, *Three-Dimensional Structure of an Alpha Accretion Disk*, arXiv, 2000
[^7]: B. Paczyński, P. J. Wiita, *Thick Accretion Disks and Supercritical Luminosities*, Astronomy and Astrophysics, 1980
[^8]: J. D. Melon Fuksman, A. Mignone, *A Radiative Transfer Module for Relativistic Magnetohydrodynamics in the PLUTO Code*, The Astrophysical Journal Supplement Series, 2019
[^9]: J. D. Melon Fuksman and others, *A Two-Moment Radiation Hydrodynamics Scheme Applicable to Simulations of Planet Formation in Circumstellar Disks*, The Astrophysical Journal, 2021
[^10]: H. A. Kramers, *On the Theory of X-Ray Absorption and of the Continuous X-Ray Spectrum*, Philosophical Magazine, 1923
