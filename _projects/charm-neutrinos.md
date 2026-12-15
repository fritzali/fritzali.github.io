---
title: Neutrinos via Charm Decays in Astrophysical Sources
start: 2024-04
period: 2024
place: TUDO and RUB, Ruhr Area, Germany
description: Estimating how much decays of short lived charmed hadrons add to the neutrino flux at very high energies from newborn magnetars and accretion disks.
image: projects/charm-neutrinos/cover
author: Fritz Agildere
---
> Supervised by Prof. Dr. Julia Becker Tjus at Ruhr University Bochum and Prof. Dr. Dominik Elsässer at the Technical University of Dortmund, with Marcel Schroller as daily advisor for the thesis.

With the advent of multimessenger astronomy, neutrinos have become promising messengers for the most energetic processes in the universe. At very
high energies, decays of hadrons that contain a charm quark can dominate the neutrino flux because of their short lifetimes. In my bachelor thesis, I
estimated how large this contribution is for different kinds of sources. I reproduced the newborn magnetar case by Carpio[^1] and
then applied the same method to the accretion disk of an active galactic nucleus.

The thesis, its slides, and the original code are on [GitHub](https://github.com/fritzali/bachelor) as submitted. Two years later, I rechecked
the code, found errors in the units of the cross sections, the normalization of charm production, and the treatment of the optical depth, and rebuilt
it as a vectorized [notebook](https://github.com/fritzali/notes/tree/main/BACHELOR) that runs about sixty times faster. A short
[report](https://cdn.jsdelivr.net/gh/fritzali/notes@main/BACHELOR/pages/revision.pdf) summarizes what changed. The magnetar conclusions hold and
become stronger, while the result for the accretion disk changes. Everything below uses the corrected code.

### Particle Physics

The Standard Model describes all known elementary particles and their interactions except gravity. Quarks carry color charge and couple to gluons,
which carry color themselves. The binding energy therefore grows with distance until it suffices to create a new quark pair, so quarks never appear
alone but always bound in colorless hadrons. Baryons like the proton consist of three quarks, while mesons like pions and kaons consist of a quark
and an antiquark. Leptons carry no color, and neutrinos as their neutral members interact only through the weak force.

The charmed hadrons considered here are the neutral and charged D mesons, the strange {% include m.html tex="D_s^+" %} meson, and
the {% include m.html tex="\Lambda_c^+" %} baryon. Collisions are described by the squared center of mass energy {% include m.html tex="s" %} which
for a projectile with energy {% include m.html tex="E" %} on a target of mass {% include m.html tex="m" %} at rest
becomes {% include m.html tex="s \approx 2 E m c^2" %} at high energies. Cross sections then measure the probability of an interaction as an
effective area, and their inelastic part describes collisions in which the projectile loses energy.

### Cooling & Decay

A particle that crosses a medium of number density {% include m.html tex="n" %} interacts after a mean free
path {% include m.html tex="\lambda = \smash{\left( \kappa \sigma n \right)^{-1}}" %} where the inelasticity {% include m.html tex="\kappa" %} is the
share of energy lost per collision. The number of particles that have not interacted then falls exponentially with the distance traveled. In the
same way, an unstable particle with lifetime {% include m.html tex="\tau" %} at rest decays with a probability that grows exponentially in time,
stretched by its Lorentz factor. This defines two time scales for a hadron with energy {% include m.html tex="E_h" %} and
mass {% include m.html tex="m_h" %} as

{% include md.html tex="t_\mathrm{cool} = \frac{1}{\kappa \, \sigma_{hp} \, n \, c} \qquad t_\mathrm{dec} = \frac{\tau_h E_h}{m_h c^2}" %}

with the inelastic cross section {% include m.html tex="\sigma_{hp}" %} on protons. The cooling factor

{% include md.html tex="C = 1 - \exp\left( -\frac{t_\mathrm{cool}}{t_\mathrm{dec}} \right)" %}

is the probability that a hadron decays before it loses energy. Time dilation lets pions and kaons travel long enough to scatter in a dense target,
while charmed hadrons live tens of thousands of times shorter and decay almost immediately. Their neutrinos keep the energy of the original
collision, which is why charm can dominate the neutrino flux at the highest energies even though it is produced far more rarely.

Protons that cross a target of size {% include m.html tex="d" %} have the optical depth {% include m.html tex="d / \lambda" %} and interact with

{% include md.html tex="P = 1 - \exp\left( -\frac{d}{\lambda} \right)" %}

probability, which approaches one for an opaque target. The thesis used the optical depth itself as a factor, which can exceed one, and the corrected
code uses {% include m.html tex="P" %} instead.

### Multimessenger Astronomy

A particle with charge {% include m.html tex="Z e" %} can only be accelerated as long as its gyration radius fits inside the magnetic field region.
This gives the Hillas[^2] criterion

{% include md.html tex="E < Z e \, \beta c B D" %}

for a field {% include m.html tex="B" %} of extent {% include m.html tex="D" %} with scattering centers that move at the
speed {% include m.html tex="\beta c" %} and relates the size of a source to its field strength. Cosmic rays reach energies of up
to {% include m.html tex="10^{11} \, \mathrm{GeV}" %} at Earth, which requires extragalactic sources such as active galactic nuclei or extreme
stellar remnants. Above this energy, protons resonantly produce pions on the cosmic microwave background, and the universe becomes opaque to them in the
Greisen-Zatsepin-Kuzmin cutoff.

The most likely acceleration mechanism is stochastic. If a particle gains a fixed fraction of its energy in each crossing of a shock front and
remains in the region with a fixed probability, the number of particles above a given energy follows a power law. Diffusive shock acceleration at
strong shocks gives the differential spectrum

{% include md.html tex="\frac{dN}{dE} \propto E^{-2}" %}

as a first order Fermi process. Several messengers carry information about such sources. Cosmic rays are deflected by magnetic fields and arrive
almost isotropically. Photons travel in straight lines but are absorbed in dense regions and on background light at the highest energies.
Gravitational waves pass through everything but say little about particle acceleration. Neutrinos are produced in hadronic interactions right where
protons are accelerated, escape even dense environments, and point back to their sources, at the cost of being very hard to detect.

### Magnetars

Neutron stars are the remnants of massive stars after a core collapse supernova. Conservation of angular momentum and magnetic flux during the
collapse leaves them rotating fast and strongly magnetized, and a magnetar is a neutron star with an extreme field. A rotating dipole with the
surface field {% include m.html tex="B" %} and the stellar radius {% include m.html tex="R" %} that spins at the
frequency {% include m.html tex="\omega" %} loses energy in a force free magnetosphere with the luminosity

{% include md.html tex="L = \frac{B^2 R^6 \omega^4}{4 c^3} \left( 1 + \sin^2 \chi \right)" %}

where {% include m.html tex="\chi" %} is the angle between field and rotation axis. Since the rotational energy is stored
in {% include m.html tex="I \omega^2 / 2" %} with the moment of inertia {% include m.html tex="I" %} the frequency falls
as {% include m.html tex="\omega = \omega_0 \smash{\left( 1 + t / t_\mathrm{sd} \right)^{-1/2}}" %} after the spindown time

{% include md.html tex="t_\mathrm{sd} = \frac{2 I c^3}{B^2 R^6 \omega_0^2 \left( 1 + \sin^2 \chi \right)}" %}

which is about an hour for the parameters used here. Field lines that cross the light cylinder at {% include m.html tex="c / \omega" %} are open
and carry a voltage across the polar caps that after Goldreich and Julian[^3] accelerates charges. Protons reach the single energy

{% include md.html tex="E^M = \frac{\eta \, e B R^3 \omega_0^2}{2 c^2} \left( 1 + \frac{t}{t_\mathrm{sd}} \right)^{-1}" %}

with an efficiency {% include m.html tex="\eta" %} of one tenth, and their injection rate falls in the same way. The supernova ejecta around the
star serve as the target. They expand with a tenth of the speed of light, so their radius and proton density are

{% include md.html tex="r = \beta c \, t \qquad n = \frac{3 M}{4 \pi r^3 m_p}" %}

for an ejecta mass {% include m.html tex="M" %} of ten solar masses. With a field of {% include m.html tex="10^{14.5} \, \mathrm{G}" %} and an
initial frequency of {% include m.html tex="10^4 \, \mathrm{s^{-1}}" %} the spindown time
is {% include m.html tex="3.24 \times 10^3 \, \mathrm{s}" %} and protons start
at {% include m.html tex="5.27 \times 10^{11} \, \mathrm{GeV}" %} as in the thesis.

### Accretion Disks

Active galactic nuclei are the bright centers of some galaxies and are powered by supermassive black holes. Gas that falls towards the black hole
keeps its angular momentum and settles into a flat accretion disk, where friction heats it until it radiates. Under hydrostatic equilibrium, the density
falls with the height {% include m.html tex="z" %} above the midplane as

{% include md.html tex="\rho = \rho_0 \exp\left( -\frac{z^2}{2 h^2} \right)" %}

and describes a Gaussian with scale height {% include m.html tex="h" %} that is small compared to the radius as long as the orbital velocity far
exceeds the speed of sound. Radiation pressure limits accretion through the Eddington luminosity, above which infalling gas is blown away. The
thesis assumes that shocks somewhere in the nucleus accelerate protons with the spectrum of diffusive shock acceleration onto the disk, which
acts as a uniform slab with a density of {% include m.html tex="10^{14} \, \mathrm{cm^{-3}}" %} and a height
of {% include m.html tex="10^{15} \, \mathrm{cm}" %} and without magnetic fields.

### Cross Sections

Total hadron proton cross sections follow the parametrization of Belousov[^4] with a characteristic scale {% include m.html tex="s_h" %} for each
hadron:

{% include md.html tex="\sigma_\mathrm{tot} = H \ln^2 \frac{s}{s_h} + P_h + R_h^1 \left( \frac{s_h}{s} \right)^{\eta_1} + R_h^2 \left( \frac{s_h}{s} \right)^{\eta_2}" %}

The coefficients are named after Heisenberg, Pomeranchuk, and Regge. An almost universal ratio between elastic and total cross section leaves the
inelastic part, which slowly grows with energy and is largest for protons. Charm quarks are produced with the energy
fraction {% include m.html tex="x_c" %} of a proton with energy {% include m.html tex="E_p" %} following Gonçalves and Machado[^5]

{% include md.html tex="\frac{d\sigma}{dx_c} = \frac{a}{A} \, x_c^{\,b-1} \left( 1 - x_c^{\,1.2} \right)^{n}" %}

where the coefficients {% include m.html tex="a" %} and {% include m.html tex="b" %} and {% include m.html tex="n" %} depend on the logarithm
of {% include m.html tex="E_p" %} and the nucleon number {% include m.html tex="A = 14.5" %} converts from the nuclei of air to single protons.
A quark then fragments into a hadron that keeps the energy fraction {% include m.html tex="z" %} following Kniehl and Kramer[^6]

{% include md.html tex="D_h = \frac{N_h \, z \left( 1 - z \right)^2}{\left( \left( 1 - z \right)^2 + \epsilon_h z \right)^2}" %}

which enters the hadron cross section at the energy fraction {% include m.html tex="x_h" %} through a convolution with a threshold for the hadron mass:

{% include md.html tex="\frac{d\sigma}{dx_h} = \sqrt{1 - \frac{m_h}{x_h E_p}} \int_{x_h}^{1} \frac{dz}{z} \, \frac{d\sigma}{dx_c} \, D_h" %}

Inside the forward rapidity window of the LHCb measurement[^7] this parametrization matches the measured charm meson cross sections within about
seven percent. The thesis had compared the integral over all energy fractions instead, which is dominated by fractions far outside the measured
window, and suppressed charm by an additional factor of about 22 that the corrected code drops.

{% include figure.html src="projects/charm-neutrinos/crosssections" alt="Inelastic cross sections of protons, pions, and kaons and the production cross section of neutral D mesons" caption="Inelastic cross sections of protons, pions, and kaons on protons against the squared collision energy, and the production cross section of neutral D mesons against their energy fraction for four proton energies." %}

### Spectral Distributions

The number of charmed hadrons per proton interaction and hadron energy follows from the cross section as

{% include md.html tex="F_{ph} = \frac{1}{E_p \, \sigma_{pp}} \frac{d\sigma}{dx_h}" %}

with the inelastic proton cross section {% include m.html tex="\sigma_{pp}" %} as normalization. Pions use the fit of Kelner[^8] to
event generator results, and kaons reuse the same shape with their own mass and a constant weight. Pions and kaons decay into a muon and a neutrino,
which receives a flat share of the parent energy up to a kinematic limit. Charmed hadrons decay into three bodies, and their neutrino distributions
follow Bhattacharya[^9] with the semileptonic branching fractions as weights. Neutrinos from the later decay of muons are left out
throughout, whereas the reference work includes them.

### Computation

The magnetar injects protons at the single energy {% include m.html tex="E^M" %} with a rate that falls on the spindown time, while the disk
receives a power law with an arbitrary normalization, since only the relative contributions matter. Each step from protons to hadrons and from
hadrons to neutrinos is a folding integral

{% include md.html tex="\frac{dN_\nu}{dE_\nu} = \int dE_h \, \frac{dN_h}{dE_h} \, C \, F_{h\nu}" %}

with the cooling factor {% include m.html tex="C" %} and the distribution {% include m.html tex="F_{h\nu}" %} of neutrinos per decay. On a
logarithmic energy grid, every such integral becomes a matrix product with the quadrature weights on the diagonal. The thesis used first order sums
and a cooling factor that lost all precision at early times. The corrected code uses trapezoid weights and a stable exponential, and computes every
spectrum of a source in well under a second. Results change by less than three thousandths when both grids are doubled.

{% include figure.html src="projects/charm-neutrinos/cooling" alt="Cooling factors of pions, kaons, and D mesons over time with the proton interaction probability" caption="Cooling factors at a hadron energy of two billion GeV in the expanding magnetar ejecta, and the interaction probability of protons at the injection energy." %}

In the ejecta of the magnetar, every hadron first cools and then decays freely once the density has dropped far enough. Neutral D mesons reach this
point after about an hour, kaons and pions only after one to several days. The ejecta stay opaque to protons for millions of seconds, so practically
every injected proton interacts. The thesis converted cross sections from millibarn with the factor for barn, which made every target a thousand
times denser and delayed all cooling features by one decade in time.

### Magnetar Neutrinos

The light curves at a neutrino energy of {% include m.html tex="10^9 \, \mathrm{GeV}" %} show the sequence that the cooling factors predict. Charm
peaks first, then kaons and pions follow once the ejecta have thinned out. In the calculation, charm peaks
after {% include m.html tex="7.1 \times 10^3 \, \mathrm{s}" %} shortly after the spindown time, and kaons and pions peak together after about two
days at heights of 0.37 and 0.11 relative to charm. The reference finds the charm peak a little earlier and its pions and kaons without muon decay
at about half of the charm maximum. The shapes and the order agree, and the remaining differences in height likely come from the parametrizations
used here instead of the event generator results of the reference.

{% include figure.html src="projects/charm-neutrinos/lightcurve" alt="Neutrino light curves of pions, kaons, and charm from the magnetar in the reference and in the calculation" caption="Light curves of neutrinos from pions, kaons, and charm at one billion GeV relative to the charm maximum, with a band of a factor of three around charm, digitized from the reference and calculated with the corrected code. The dotted line marks the spindown time." %}

Within charm, the neutral and charged D mesons carry about half and two fifths of the flux at its maximum, while the strange meson and the baryon
contribute a few percent each. The individual peaks follow the lifetimes, from the short lived baryon first to the long lived charged D meson last.

{% include figure.html src="projects/charm-neutrinos/charm" alt="Light curves of the four charmed hadrons from the magnetar" caption="Light curves of neutrinos from the four charmed hadrons at one billion GeV relative to the maximum of their sum as the total charm contribution." %}

The map shows the whole emission over energy and time at once and is the same data as the cover image of this article. Early on, the ejecta are so
dense that pions and kaons cool away and charm dominates at all energies. As the ejecta expand, mesons take over from low energies upward, while the
falling proton energy cuts off the emission from the high energy side. Charm holds the highest energies until the emission there ends.

{% include figure.html src="projects/charm-neutrinos/map" alt="Map of the neutrino emission of the magnetar over energy and time colored by the charm share" caption="Neutrino emission of the magnetar over energy and time. Brightness shows the emitted power relative to its maximum on a logarithmic scale, and color shows the share of charm from orange for pions and kaons to blue for charm. The dotted line marks the spindown time." %}

The fluence {% include m.html tex="\Phi_\nu" %} integrates the light curves over a time window and decides what a detector would see from a single
magnetar. For all three windows of the reference, the calculation reproduces the shapes and the relative heights closely. In the widest window,
charm exceeds both meson components above {% include m.html tex="2.9 \times 10^9 \, \mathrm{GeV}" %} and leads the larger one by a factor of 14.5
at {% include m.html tex="10^{10} \, \mathrm{GeV}" %} so that even the lower edge of its band clears pions and kaons. The reference finds the
crossing more than half a decade higher, partly because its meson curves include neutrinos from muon decay. The thesis had found a lead of only
three and could not separate charm clearly, which the corrections resolve.

{% include figure.html src="projects/charm-neutrinos/fluence" alt="Neutrino fluence of pions, kaons, and charm from the magnetar in the reference and in the calculation" caption="Fluence of neutrinos from pions, kaons, and charm for three time windows relative to the charm maximum of the widest window, with a band of a factor of three around charm, digitized from the reference and calculated with the corrected code. Meson curves of the reference include muon decay." %}

The field and the initial rotation set both the energy of the protons and the time over which the magnetar spins down. A scan of the fluence
from {% include m.html tex="10^3" %} to {% include m.html tex="10^7 \, \mathrm{s}" %} over both shows where charm wins. At the parameters used
here, charm trails the larger meson component by a factor of about five at {% include m.html tex="10^9 \, \mathrm{GeV}" %} and leads by 14.5
at {% include m.html tex="10^{10} \, \mathrm{GeV}" %} as above. With the stronger field of {% include m.html tex="10^{15} \, \mathrm{G}" %} in
the reference, the lead at the higher energy grows to 55 and charm takes over
above {% include m.html tex="1.1 \times 10^9 \, \mathrm{GeV}" %} already. Charm wins at the higher energy across most of the band of strong fields
and fast rotation, with leads of up to 70 just above {% include m.html tex="10^{15} \, \mathrm{G}" %} while at the very strongest fields the
injection energy drops so early that the lead collapses again. Weak fields with slow rotation never accelerate protons to these energies.

{% include figure.html src="projects/charm-neutrinos/scan" alt="Ratio of charm to meson fluence over magnetic field and initial rotation frequency at two neutrino energies" caption="Ratio of the charm fluence to the larger meson fluence from one thousand to ten million seconds over the magnetic field and the initial rotation frequency at two neutrino energies. Blue marks a charm lead and orange a meson lead, with navy where both are even. The meson side of the scale is compressed to show its full range, and hatched cells mark magnetars whose protons never reach the neutrino energy." %}

### Disk Neutrinos

The accretion disk has no time dependence, so the result is a single spectrum for each hadron type. Pions dominate the low energies and kaons the
intermediate range, while charm only overtakes both above {% include m.html tex="1.6 \times 10^{10} \, \mathrm{GeV}" %} and leads by a factor of
2.3 at {% include m.html tex="10^{11} \, \mathrm{GeV}" %} where the lower edge of its band still lies below the mesons. The decline of charm at
the highest energies stems from the end of the proton spectrum, not cooling.

{% include figure.html src="projects/charm-neutrinos/disk" alt="Neutrino spectra of pions, kaons, and charm from the accretion disk" caption="Neutrino spectra from pions, kaons, and charm for the accretion disk relative to the charm maximum, with a band of a factor of three around charm." %}

The energy where charm takes over depends on how strongly the mesons cool and therefore on the density of the disk. It falls steadily by almost one
decade in energy for every decade in density. The thesis had found a takeover near {% include m.html tex="4 \times 10^8 \, \mathrm{GeV}" %} because
of the unit error, and the corrected code returns this value only for a density of
about {% include m.html tex="5 \times 10^{15} \, \mathrm{cm^{-3}}" %} which lies more than one decade above the assumed one.

{% include figure.html src="projects/charm-neutrinos/density" alt="Energy at which charm overtakes pions and kaons against the disk density" caption="Neutrino energy above which charm overtakes pions and kaons in the accretion disk against its density." %}

### Outlook

The newborn magnetar remains a promising place to look for charm. Its neutrinos separate clearly at the highest energies, in agreement with the
reference, while a simple accretion disk needs a much denser target. The thesis named the next steps, and the corrected notebook now adds them one at
a time. Synchrotron losses in strong fields remove pions and muons at high energies while charm stays untouched, and muon decays together with
neutrino oscillations predict the flavor composition at Earth. A radially resolved disk lets protons interact in thin upper layers where mesons barely
cool, so the charm advantage of the uniform slab disappears. Photomeson interactions turn a magnetized corona and the wind of a tidal disruption
event into pure pion sources. For the magnetar, trapped radiation halves the charm peak, while charm still leads at the highest energies by a factor
of 25 over all meson components. A more reliable normalization would replace the parametrizations with cross sections from an event generator such
as Sibyll, which the reference uses as well.

[^1]: J. A. Carpio and others, *Charm Contribution to Ultrahigh-Energy Neutrinos from Newborn Magnetars*, Physical Review D, 2020
[^2]: A. M. Hillas, *The Origin of Ultra-High-Energy Cosmic Rays*, Annual Review of Astronomy and Astrophysics, 1984
[^3]: P. Goldreich, W. H. Julian, *Pulsar Electrodynamics*, The Astrophysical Journal, 1969
[^4]: V. I. Belousov and others, *Total Cross Sections for Hadron Collisions on the Basis of the HPR1R2 Model*, Physics of Atomic Nuclei, 2016
[^5]: V. P. Gonçalves, M. V. T. Machado, *Saturation Physics in Ultra High Energy Cosmic Rays: Heavy Quark Production*, Journal of High Energy Physics, 2007
[^6]: B. A. Kniehl, G. Kramer, *Charmed-Hadron Fragmentation Functions from CERN LEP1 Revisited*, Physical Review D, 2006
[^7]: LHCb Collaboration, *Measurements of Prompt Charm Production Cross-Sections in Proton-Proton Collisions at 13 TeV*, Journal of High Energy Physics, 2016
[^8]: S. R. Kelner and others, *Energy Spectra of Gamma Rays, Electrons, and Neutrinos Produced at Proton-Proton Interactions in the Very High Energy Regime*, Physical Review D, 2006
[^9]: A. Bhattacharya and others, *Prompt Atmospheric Neutrino Fluxes: Perturbative QCD Models and Nuclear Effects*, Journal of High Energy Physics, 2016
