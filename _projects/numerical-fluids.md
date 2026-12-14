---
title: Computational Fluid Dynamics for Astrophysics
start: 2026-01
period: 2026
place: UNITOV, Rome, Italy
description: A presentation for the course “Introduction to Numerical Methods for Astrophysics” on how computational fluid dynamics codes solve the equations of gas flow.
image: projects/numerical-fluids/cover
author: Fritz Agildere
---
> Part of the course “Introduction to Numerical Methods for Astrophysics” by Prof. Dr. Valentina D’Orazi at the University of Rome Tor Vergata.

In this presentation, I go from the basic ideas of fluid dynamics to small working solvers. I followed established literature[^1] and online
resources[^2]<sup>,</sup>[^3] to write finite difference codes in Python that start with advection in one dimension and end with the full Navier-Stokes
equations, and then used those to simulate a set of classic instabilities. All code and animations can be found in a notebook on
[GitHub](https://github.com/fritzali/notes/tree/main/MASS/Numerical/test) together with the slides.

### Fluid Elements

Fluids are things that flow, conventionally liquids and gases, in contrast to solids with their rigid lattice. To describe them with continuous fields,
we average over fluid elements, regions with well defined local variables. The size {% include m.html tex="\ell" %} of such an element is required
to meet certain conditions:

- **Small.** It stays below every scale on which a quantity {% include m.html tex="q" %} varies, so systematic gradients across the element can be neglected.
- **Large.** It holds {% include m.html tex="n \ell^3 \gg 1" %} particles for a number density {% include m.html tex="n" %} so that discreteness noise averages out over its volume.
- **Collisional.** In a collisional fluid, it is much larger than the mean free path {% include m.html tex="\lambda" %} so that particles share local conditions through collisions.

There are two ways to follow these elements. The Eulerian view divides space into fixed cells and records the rate of change
{% include m.html tex="\partial Q / \partial t" %} of any quantity {% include m.html tex="Q" %} at a fixed position. The Lagrangian view moves along
with each element and measures the rate {% include m.html tex="DQ / Dt" %} in its comoving frame instead. The convective derivative links the two by
adding the transport with the flow velocity {% include m.html tex="u" %} to the local change:

{% include md.html tex="\frac{DQ}{Dt} = \frac{\partial Q}{\partial t} + u \cdot \nabla Q" %}

A fluid is described by the primitive fields velocity, density, pressure, and temperature. These determine the conserved mass, momentum, and energy,
as well as derived quantities like the viscosity and the vorticity.

### Dimensionless Numbers

Characteristic dimensionless numbers sort flows into regimes. The Reynolds number compares inertial to viscous forces,

{% include md.html tex="R = \frac{\rho u L}{\eta} = \frac{u L}{\nu}" %}

where {% include m.html tex="u" %} is the flow speed, {% include m.html tex="L" %} the length scale, and {% include m.html tex="\eta" %} and {% include m.html tex="\nu" %} the dynamic and kinematic viscosity. Flows are laminar, ordered, and reversible at low Reynolds numbers and become turbulent and chaotic at high ones, passing through several stages:

| Reynolds Number | Regime | Behavior |
|:---------------:|:-------|:---------|
| {% include m.html tex="R < 1" %} | Stokes Flow | no separation behind obstacles |
| {% include m.html tex="10 \lesssim R \lesssim 40" %} | Separation Zone | stable and stationary vortices |
| {% include m.html tex="40 \lesssim R \lesssim 4000" %} | Kármán Street | periodic vortex shedding |
| {% include m.html tex="R > 4000" %} | Kolmogorov Turbulence | energy cascade to small scales |

The Mach number compares the bulk velocity to the local sound speed {% include m.html tex="c" %} and decides how much the density can change:

{% include md.html tex="M = \frac{u}{c}" %}

| Mach Number | Regime | Behavior |
|:-----------:|:-------|:---------|
| {% include m.html tex="M \lesssim 0.3" %} | incompressible | pressure signals outrun the flow |
| {% include m.html tex="M \approx 1" %} | transonic | weak shocks create drag |
| {% include m.html tex="M > 1" %} | supersonic | thin shock fronts and bow shock heating |
| {% include m.html tex="M > 3" %} | hypersonic | ram pressure stripping, dissociation, and ionization |

All solvers here assume an incompressible flow, which is valid in the first regime.

### Model Equations

The continuity equation states that the density has to increase where the flow converges:

{% include md.html tex="\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho u) = 0" %}

The simplest transport problem is linear advection, where a fixed background flow {% include m.html tex="v" %} carries the
field {% include m.html tex="u" %} along without changing its shape. Letting the field carry itself instead gives nonlinear advection,
faster parts overtake slower ones and steepen into shocks:

{% include md.html tex="\frac{\partial u}{\partial t} + (v \cdot \nabla) u = 0 \qquad \frac{\partial u}{\partial t} + (u \cdot \nabla) u = 0" %}

Diffusion spreads the field through random motion at a rate set by the kinematic viscosity. The Bateman-Burgers equation combines both effects, so
viscous smoothing counteracts the nonlinear steepening:

{% include md.html tex="\frac{\partial u}{\partial t} = \nu \nabla^2 u \qquad \frac{\partial u}{\partial t} + (u \cdot \nabla) u = \nu \nabla^2 u" %}

Each of these got its own test, starting from a square wave in one and two dimensions. Linear advection moves the profile along, nonlinear advection
forms a shock at the front and a rarefaction tail behind it, and diffusion lets the profile decay in place while its edges smooth out. With periodic
boundaries and a sawtooth wave, the Bateman-Burgers case shows steepening, smoothing, and a slowly dissipating translation all at once.

{% include figure.html src="projects/numerical-fluids/transport" alt="Four line plots of the transport tests in one dimension" caption="Tests in one dimension with the initial state dashed and the final state solid. The Bateman-Burgers test starts from a sawtooth wave on a periodic domain." %}

{% include figure.html src="projects/numerical-fluids/transport-2d" alt="Four maps of the transport tests in two dimensions" caption="The same tests in two dimensions, each starting from a raised square. Advection moves it, nonlinear advection also deforms it, and diffusion spreads it out." %}

### Pressure Equation

In equilibrium, the Laplace equation gives the smoothest field allowed by the boundary conditions, and the Poisson equation adds internal sources and sinks:

{% include md.html tex="\nabla^2 p = 0 \qquad \nabla^2 p = f" %}

The same equation describes gravity with {% include m.html tex="\nabla^2 \Phi = 4 \pi G \rho" %} and electrostatics
with {% include m.html tex="\nabla^2 V = - \rho / \varepsilon" %} and, most important here, the pressure in an incompressible flow. Solved by iteration,
a source and a sink relax into the familiar dipole potential.

{% include figure.html src="projects/numerical-fluids/pressure" alt="Maps of the Laplace and Poisson solutions" caption="Relaxed solutions of the Laplace equation with a linear slope along the right boundary and of the Poisson equation with a source and a sink." %}

### Navier-Stokes Equations

Adding pressure and viscosity to nonlinear advection gives the momentum equation of an incompressible fluid:

{% include md.html tex="\frac{\partial u}{\partial t} + (u \cdot \nabla) u = - \frac{1}{\rho} \nabla p + \nu \nabla^2 u" %}

The pressure gradient keeps the flow free of divergence by canceling any compression the advection would build up. Taking the divergence of the
momentum equation shows that the pressure has to satisfy a Poisson equation at every moment:

{% include md.html tex="\nabla^2 p = - \rho \, \nabla \cdot \bigl( (u \cdot \nabla) u \bigr)" %}

Every step therefore first relaxes the pressure for the current velocity and then advances the velocity with it. Three standard examples test this.
In a cavity driven by a moving lid, a large vortex forms along with a pressure gradient across the box. In a channel driven by a constant force,
the Poiseuille flow develops its curved velocity profile and boundary layers at the walls. Forcing the channel only in a small region instead
creates a central jet with recirculating eddies around it.

{% include figure.html src="projects/numerical-fluids/cavity" alt="Pressure map with velocity arrows in the lid driven cavity" caption="Pressure and velocity in the cavity, with the lid moving to the right along the top." %}

{% include figure.html src="projects/numerical-fluids/channels" alt="Pressure maps with velocity arrows in two channel flows" caption="Pressure and velocity in a periodic channel, driven by a constant force everywhere and by a force in a small rectangular region only." %}

### Numerical Methods

There are three main families of methods to turn these equations into something a computer can solve:

- **Finite Difference.** Derivatives are estimated at grid points from differences between neighbors, following a series expansion. This is easy to implement, efficient, and accurate for simple problems, but struggles with complex geometries, adds strong numerical diffusion at low order, and can leak mass and energy.
- **Finite Volume.** The domain is divided into control volumes, and the integral form of each conservation law tracks the fluxes through their faces. This conserves mass and energy exactly, handles unstructured grids and shocks well, and becomes mathematically complex at higher order.
- **Finite Element.** Polynomial shape functions are fitted to approximate the solution across whole grid elements. This is mathematically robust, gives precise gradients at boundaries, and handles very complex meshes, but is expensive in memory and time and less stable for fast turbulent flows.

The integral form behind finite volume codes balances the change of a quantity {% include m.html tex="Q" %} inside a volume against its
flux {% include m.html tex="F" %} through the surface and any sources {% include m.html tex="\Sigma" %} inside:

{% include md.html tex="\frac{\partial}{\partial t} \int_V Q \, dV + \oint_S F \cdot n \, dS = \int_V \Sigma \, dV" %}

All codes in this project use finite differences. In space, an upwind scheme looks back against the direction of transport, which is very stable
but diffusive and suits directed transport like advection. A downwind scheme looks forward instead and is unstable because it violates causality.
Central differences consider both directions, are more precise, and can oscillate, which suits symmetric processes like diffusion and the pressure
Laplacian. In time, the forward Euler method finds the next step explicitly from the current one, while the backward Euler method solves for it
implicitly and is extremely stable. More advanced schemes take intermediate or trial steps, such as Lax-Wendroff, Runge-Kutta, and predictor
corrector methods, or reach back one step further, like the symplectic leapfrog. With forward Euler in time, upwind advection, and central
diffusion, the Bateman-Burgers equation becomes

{% include md.html tex="\frac{u_i^{n+1} - u_i^n}{\Delta t} + u_i^n \, \frac{u_i^n - u_{i-1}^n}{\Delta x} = \nu \, \frac{u_{i+1}^n - 2 u_i^n + u_{i-1}^n}{\Delta x^2}" %}

for the value at grid point {% include m.html tex="i" %} and time step {% include m.html tex="n" %} on a grid with
spacing {% include m.html tex="\Delta x" %} and step size {% include m.html tex="\Delta t" %} in time. Explicit schemes like this one are only
stable for small enough steps. Information may not travel further than one cell per step, which is the Courant-Friedrichs-Lewy condition, and
diffusion sets a similar limit:

{% include md.html tex="\frac{v \, \Delta t}{\Delta x} \leq 1 \qquad \frac{2 \nu \, \Delta t}{\Delta x^2} \leq 1" %}

### Kelvin-Helmholtz Instability

The first application is a shear layer between two fluid layers moving in opposite directions. A smooth {% include m.html tex="\tanh" %} profile
sets up the horizontal velocity, and a small vertical perturbation following a {% include m.html tex="\sin" %} wave triggers the instability.
The domain is periodic in both directions, so it is effectively a torus. The solver runs on a grid of about 200 by 200 points with a very low
viscosity and relaxes the pressure with 100 iterations in each of the 21000 time steps. The scalar curl

{% include md.html tex="\omega = \frac{\partial v}{\partial x} - \frac{\partial u}{\partial y}" %}

shows the vorticity concentrated in the shear layer. As the perturbation grows, the layer rolls up into distinct spirals, which grow into rotating
billows joined by thin filaments and start to mix the two layers. The cover picture shows one of these vortices after it has fully rolled up. In
astrophysics, this drives the iconic cloud eddies in the atmospheres of gas giants like Jupiter and Saturn, as well as turbulent mixing along the
edges of jets.

{% include figure.html src="projects/numerical-fluids/kelvin-helmholtz" alt="Four vorticity maps of the Kelvin-Helmholtz instability" caption="Vorticity of the shear layers, which spin in opposite directions, roll up into vortices, and merge." %}

### Rayleigh-Taylor Instability

The second application puts a heavy fluid on top of a light one. A concentration field {% include m.html tex="C" %} between zero and one marks the two fluids with a thin {% include m.html tex="\tanh" %} interface, again perturbed by a {% include m.html tex="\sin" %} wave. The concentration is advected with the flow and sets the buoyancy force on each cell. In the Boussinesq approximation, the densities of both fluids are treated as equal everywhere except in this force. The domain is periodic in the horizontal direction, and fixed walls at the top and bottom contain the fluids. Fingers of heavy fluid sink from the perturbation and form mushroom caps, while friction along their flanks drives Kelvin-Helmholtz spirals that lead to turbulent mixing.

{% include figure.html src="projects/numerical-fluids/rayleigh-taylor" alt="Four concentration maps of the Rayleigh-Taylor instability" caption="Concentration of the heavy fluid as it sinks into the light one and rolls up into spirals." %}

### Outlook

Codes used in astrophysics go well beyond these simple solvers. Smoothed particle hydrodynamics works without a mesh and lets particles interact through kernel weighting, lattice Boltzmann methods simulate statistical particle collisions and streaming in cells, and adaptive mesh refinement increases the resolution only where more precision is needed. Many astrophysical regimes also need more physics. Plasmas require magnetohydrodynamics, fast flows near compact objects require relativistic hydrodynamics, degenerate matter needs quantum effects, and collisionless systems need the full distribution of particle velocities. Typical applications range from stellar evolution to accretion disks and cosmic filaments.

[^1]: C. Clarke, B. Carswell, *Principles of Astrophysical Fluid Dynamics*, Cambridge, 2007
[^2]: L. A. Barba, blog post [Twelve Steps to Navier-Stokes](https://lorenabarba.com/blog/cfd-python-12-steps-to-navier-stokes/) from 2022
[^3]: P. Mocz, articles on [Medium](https://philip-mocz.medium.com/) from 2020 to 2025
