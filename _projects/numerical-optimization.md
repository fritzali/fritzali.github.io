---
title: Optimization and Monte Carlo Sampling in Astrophysics
start: 2025-10
period: 2025
place: UNITOV, Rome, Italy
description: A lecture for the course “Introduction to Numerical Methods for Astrophysics” on optimization methods and Monte Carlo sampling of probability distributions.
image: projects/numerical-optimization/cover
author: Fritz Agildere
---
> Part of the course “Introduction to Numerical Methods for Astrophysics” by Prof. Dr. Valentina D’Orazi at the University of Rome Tor Vergata.

In this lecture, I show how numerical methods turn a set of measurements into model parameters with honest uncertainties. I followed lecture
materials[^1] and online notes[^2]<sup>,</sup>[^3] to write optimizers and a Markov chain Monte Carlo sampler in Python and applied them to a modified blackbody
spectrum of interstellar dust. A second, hands on notebook lets students break these methods themselves. All code and figures can be found in
notebooks on [GitHub](https://github.com/fritzali/notes/tree/main/MASS/Numerical/talk) together with the slides.

### Probability

In the frequentist view, a probability is a limiting frequency. Out of {% include m.html tex="n" %} independent measurements, an
outcome {% include m.html tex="A" %} that occurs {% include m.html tex="k" %} times has

{% include md.html tex="P(A) = \lim_{n \to \infty} \frac{k}{n}" %}

The Bayesian view instead reads {% include m.html tex="P(A \kern+1pt | \kern+0.5pt B)" %} as the plausibility of an
assumption {% include m.html tex="A" %} given the information {% include m.html tex="B" %} and calculates with it following the Kolmogorov axioms.
Since the probability {% include m.html tex="P(A \kern+1pt , B) = P(A) \, P(B \kern+0.5pt | \kern+0.5pt A)" %} of both {% include m.html tex="A" %}
and {% include m.html tex="B" %} does not depend on their order, the Bayes theorem follows:

{% include md.html tex="P(A \kern+1pt | \kern+0.5pt B) = \frac{P(B  \kern+0.5pt | \kern+0.5pt A) \, P(A)}{P(B)}" %}

For a continuous variable, the density {% include m.html tex="f(x)" %} is the derivative of the cumulative
distribution {% include m.html tex="F(x) = P(X \leq x)" %} and integrates to one. Its moments give the mean {% include m.html tex="\mu = E[X]" %} and
the variance {% include m.html tex="\sigma^2 = E[(X - \mu)^2]" %} of the distribution. Computers draw such numbers from deterministic generators like
linear congruential, linear feedback shift, or permuted congruential ones. These produce reproducible sequences with long periods that are almost
indistinguishable from true randomness, and other distributions follow from uniformly distributed numbers by transformations.

### Model Fitting

Optimization finds the model parameters that best describe a dataset by maximizing an objective function in fitting or minimizing a loss function in
machine learning. The example here is the thermal emission of galactic dust[^4] as a blackbody {% include m.html tex="B_\nu(T)" %} damped by the
optical depth {% include m.html tex="\tau_\nu \propto \nu^\beta" %} of a thin cloud. Up to constant factors, the specific intensity depends on the
temperature {% include m.html tex="T" %} and the spectral index {% include m.html tex="\beta" %} as

{% include md.html tex="I_\nu(T, \beta) = B_\nu(T) \left( 1 - e^{-\tau_\nu} \right) \approx B_\nu(T) \, \tau_\nu \propto \frac{\nu^{3 + \beta}}{e^{h \nu / k T} - 1}" %}

The test data are 25 measurements at random frequencies, drawn from this model with a temperature of 15 K and a spectral index of 1.9 and
scattered with a relative uncertainty of 25% around it. If the measurements are independent with normally
distributed errors {% include m.html tex="\sigma_i" %} only in intensity, the likelihood of the
parameters {% include m.html tex="\theta = (T, \beta)" %} is

{% include md.html tex="L(\theta) = \prod_{i=1}^N \frac{1}{\sqrt{2 \pi \sigma_i^2}} \exp\left( -\frac{\left( I_i - I_\nu(\theta) \right)^2}{2 \sigma_i^2} \right)" %}

Without prior knowledge, the posterior probability {% include m.html tex="P(\theta)" %} is proportional to this likelihood, and its logarithm differs
from the weighted squared error only by constants:

{% include md.html tex="\log P(\theta) = -\frac{1}{2} \chi^2(\theta) + \mathrm{const} \qquad \chi^2(\theta) = \sum_{i=1}^N \frac{\left( I_i - I_\nu(\theta) \right)^2}{\sigma_i^2}" %}

Minimizing {% include m.html tex="\chi^2" %} therefore maximizes the posterior.

{% include figure.html src="projects/numerical-optimization/spectrum" alt="Measured dust spectrum with the true model and the fit" caption="Measurements of the dust spectrum around the true model with its uncertainty band and the best fit, relative to the peak of the true spectrum." %}

### Parameter Grid

With only two parameters, we can simply evaluate the posterior on a grid of {% include m.html tex="N \times N" %} points. It helps to rescale each
parameter to a similar range first, here by dividing the temperature by 30 K so that both are of order one. The grid shows the typical anticorrelation between temperature
and spectral index, since a warmer and flatter spectrum fits the data almost as well as a colder and steeper one. In {% include m.html tex="D" %}
dimensions, however, the grid needs {% include m.html tex="N^D" %} points and quickly becomes intractable.

{% include figure.html src="projects/numerical-optimization/posterior" alt="Posterior map of temperature and spectral index with marginal distributions" caption="Posterior on a parameter grid with contours where Δχ² reaches one, four, and nine and the marginal distributions of both parameters. The dashed lines mark the best fit." %}

### Optimization Algorithms

Optimizers move through parameter space in a smarter way. Most of them choose a starting point, evaluate the objective function or its derivatives to
estimate the local curvature, propose a step, decide whether to take it, and repeat until a stopping criterion is met. Interactive visualizations
in the cited blog post show many of them at work. They differ mainly in how much derivative information they use:

- **Nelder-Mead.** A simplex of {% include m.html tex="d + 1" %} points in {% include m.html tex="d" %} dimensions moves downhill by reflecting,
  expanding, contracting, or shrinking around its worst point. This zeroth order method needs no derivatives.
- **Random Descent.** Random shifts are proposed and kept only if they improve the objective. This also needs no derivatives but can be very slow.
- **Gradient Descent.** Each step follows the direction of steepest descent with a learning rate {% include m.html tex="\alpha" %} as a first order
  method.
- **Conjugate Gradients.** Gradients from previous steps estimate the curvature and smooth the oscillations of plain gradient descent in narrow
  valleys.
- **Adaptive Moments.** Moving averages of the gradient and its square act like a ball rolling with friction. This method is popular in machine
  learning.
- **Newton Method.** The inverse Hessian rescales the gradient as a second order method. It finds any critical point, whether a minimum, maximum, or
  saddle, and is sensitive to the starting point.

Modern libraries combine these ideas in quasi second order methods like Broyden-Fletcher-Goldfarb-Shanno, Levenberg-Marquardt, and Migrad, and handle
bounds and constraints with sequential least squares programming. Gradient descent updates the parameters with

{% include md.html tex="\theta_{k+1} = \theta_k - \alpha \, \nabla \chi^2(\theta_k)" %}

until they stop changing. A backtracking line search[^5] instead starts each step from a large rate and multiplies it
by {% include m.html tex="\tau \in (0, 1)" %} until the step decreases the objective enough:

{% include md.html tex="\chi^2(\theta_k) - \chi^2\left( \theta_k - \alpha \nabla \chi^2(\theta_k) \right) \geq \kappa \, \alpha \left| \nabla \chi^2(\theta_k) \right|^2" %}

With the usual {% include m.html tex="\tau = \kappa = 0.5" %} the objective decreases at every step, flat regions get larger steps, and saddle points
are avoided.

### Gradient Descent

The choice of the learning rate decides everything for plain gradient descent. Starting from three points, a tiny rate creeps along smoothly but has
not converged after 100000 steps, while a large one overshoots and either oscillates across the valley or escapes it. A well tuned rate converges in about 430
steps, and the line search reaches the same optimum in 43 steps without any tuning. All converged runs agree
on {% include m.html tex="T = \smash{14.96^{+0.12}_{-0.13}} \, \mathrm{K}" %} and {% include m.html tex="\beta = 1.886 \pm 0.003" %} where the intervals come
from the profile likelihood. The fit lands a little below the true values, because the uncertainties scale with the noisy measured intensities and
thereby favor the low points.

{% include figure.html src="projects/numerical-optimization/descent" alt="Four maps of the chi squared landscape with gradient descent paths" caption="Gradient descent from three starting points with a fixed learning rate that is too small, too large, and well tuned, and with a backtracking line search that shows the current rate of one path. Brighter regions lie closer to the χ² minimum." %}

### Uncertainties

An optimizer only returns a point, so the uncertainty needs extra work. The simplest estimate draws contours of the gridded posterior. A Gaussian
approximation assumes

{% include md.html tex="P(\theta) \propto \exp\left( -\frac{1}{2} (\theta - \mu)^\top \Sigma^{-1} (\theta - \mu) \right)" %}

instead, with a covariance {% include m.html tex="\Sigma" %} estimated either from the inverse Fisher
information {% include m.html tex="I(\theta) = \smash{E\left[ \nabla \ell \, \nabla \ell^\top \right]} = -E[H_\ell]" %} with the log
posterior {% include m.html tex="\ell = \log P" %} or by integrating the posterior. For the well behaved dataset, the integrated covariance matches
the posterior closely, while the Fisher matrix underestimates the spread of the spectral index.

### Pitfalls

Optimizers can fail silently, so it is worth checking why one stopped and whether the parameters moved from their starting values at all. In many
dimensions, volumes and distances lose their intuitive meaning, and it becomes hard to tell where to step or which parameter matters. Parameters of
very different magnitude spoil the stopping criteria, and in a nonconvex problem convergence does not guarantee the global optimum. Basin hopping and
simulated annealing help with the latter.

A second dataset shows these problems. Its lower half of frequencies comes from a 12 K spectrum and its upper half from an 18 K one, so a single model
cannot describe it. The posterior splits into a colder mode at 10.93 K and a warmer mode at
16.86 K with a gap between them, and each optimizer converges to whichever mode is closer to its start. The Gaussian
approximations fail completely here, with the Fisher matrix describing only one mode and the integrated covariance smearing over both.

{% include figure.html src="projects/numerical-optimization/covariance" alt="Posterior grids and Gaussian approximations for both datasets" caption="Gridded posterior and Gaussian approximations from the Fisher information and from integration, for the well behaved dataset at the top and the mixed dataset at the bottom. The contours mark one, two, and three standard deviations." %}

### Markov Chain Monte Carlo

Instead of a single point, Monte Carlo sampling explores the whole posterior. This allows asymmetric intervals, expectation values by integration, and
the propagation of uncertainties through the model. A Markov chain is a sequence of states where each transition depends only on the current state. If
the transition probabilities {% include m.html tex="M_{i \to j}" %} satisfy detailed balance with a target distribution {% include m.html tex="f" %}

{% include md.html tex="M_{i \to j} \, f(x_i) = M_{j \to i} \, f(x_j)" %}

then the chain is reversible, and its long run average reproduces the target. The Metropolis algorithm proposes a new
state {% include m.html tex="x_j" %} from a symmetric distribution around the current state {% include m.html tex="x_i" %} and accepts it with probability

{% include md.html tex="M_{i \to j} = \min\left( 1, \frac{f(x_j)}{f(x_i)} \right)" %}

compared against a uniform random number. A common proposal is a normal distribution with width {% include m.html tex="h" %} around the current
state. Uphill steps are always taken, and downhill steps become less likely the deeper they go. A rejected proposal
repeats the current state in the chain, and the target never needs to be normalized. The Metropolis-Hastings algorithm allows asymmetric
proposals {% include m.html tex="g(x_j \mid x_i)" %} and corrects their bias in the decision:

{% include md.html tex="M_{i \to j} = \min\left( 1, \frac{f(x_j) \, g(x_i \mid x_j)}{f(x_i) \, g(x_j \mid x_i)} \right)" %}

This handles bounded parameters and asymmetric posteriors, which are common once priors are included, and lets the proposal adapt to the shape of the
target.

### Tuning

The proposal width sets the efficiency of the sampler. When more than about 70% of all proposals are accepted, the steps are too small, and the chain barely
moves through the distribution. When fewer than about 30% are accepted, the steps are too large, and the chain wastes most evaluations on rejections. A chain started far from the
bulk of the distribution also needs a burn in phase before it samples the target, which a trace plot reveals and which is then discarded. Consecutive
states of a chain are correlated, which reduces the effective number of samples. The Pearson coefficient between the chain and a copy lagged
by {% include m.html tex="t" %} steps

{% include md.html tex="\rho_t = \frac{\mathrm{Cov}(X_k, X_{k+t})}{\sqrt{\mathrm{Var}(X_k) \, \mathrm{Var}(X_{k+t})}}" %}

measures this, and the Bartlett estimate

{% include md.html tex="\sigma_t^2 = \frac{1}{M} \left( 1 + 2 \sum_{s=1}^t \rho_s^2 \right)" %}

gives its uncertainty for a window of {% include m.html tex="M" %} samples. The autocorrelation length {% include m.html tex="\ell" %} is the first
lag where {% include m.html tex="\rho_t" %} drops below this level. For the dust spectrum, the smallest proposal width accepts 98% of all steps and
needs about 5000 steps to forget its state, while the two larger ones decorrelate within about 20 steps.

{% include figure.html src="projects/numerical-optimization/chains" alt="Trace plots and autocorrelation of three Markov chains" caption="Temperature traces of three Metropolis chains with different proposal widths over the first 5000 steps relative to their mean, and their autocorrelation with the Bartlett confidence band." %}

### Sampling

Three chains with the tuned proposal width and 400000 steps each reproduce the gridded posterior, including its marginal distributions, without ever
evaluating a grid. Each sample is a plausible parameter set, so the uncertainty of any derived quantity follows by evaluating the model for every
sample. At a frequency of {% include m.html tex="10^{12} \, \mathrm{Hz}" %} the predicted intensity is uncertain by about 6% in both directions, and
the uncertainty grows quickly toward high frequencies where measurements are sparse.

{% include figure.html src="projects/numerical-optimization/sampling" alt="Histogram of Markov chain samples with marginal distributions" caption="Samples of three Metropolis chains with their current positions as dots. The chains start away from the mode and need a short burn in before they sample the posterior. The marginal histograms are compared to the gridded posterior as dashed lines." %}

{% include figure.html src="projects/numerical-optimization/prediction" alt="Uncertainty bands of the predicted spectrum and a histogram of the intensity at one frequency" caption="Spread of spectra drawn from the posterior as relative difference to the best fit, with one and two standard deviation bands, and the distribution of the predicted intensity at one frequency with its one standard deviation interval shaded." %}

For the mixed dataset, each chain stays in the mode where it started and never crosses the gap between them. Two of the three chains sample the colder
mode and one the warmer mode, so the combined samples weight the modes by where the chains began rather than by their probability. Like optimizers,
simple samplers need a sensible start, several independent chains, and a critical look at the result.

{% include figure.html src="projects/numerical-optimization/multimodal" alt="Gradient descent paths and Markov chain samples for the bimodal posterior" caption="The mixed dataset with gradient descent paths from three starting points on the χ² landscape, and the samples of three Metropolis chains that each stay in one mode." %}

### Advanced Samplers

Affine invariant ensemble samplers move many walkers along lines between randomly paired walkers. They handle correlated parameters well with few
settings and work without gradients in low dimensions. A supporting [notebook](https://github.com/fritzali/notes/blob/main/MASS/Numerical/fitting.ipynb)
fits a straight line step by step, from least squares with uncertainties in one direction to posteriors sampled with such a sampler that add
correlated uncertainties in both directions, intrinsic scatter, and a mixture model for outliers. Langevin samplers add the gradient of the log posterior as a drift toward higher probability to
a small Gaussian noise and correct the bias with a Metropolis-Hastings decision. Hamiltonian samplers treat the target as a potential energy, add a
random momentum, and integrate the motion over many steps before a Metropolis decision corrects the integration error. These long directed jumps
drastically reduce the autocorrelation and keep acceptance rates high even in many dimensions.

Sampling is expensive and should not replace a working optimizer or explore the whole parameter space. Simpler tools often suffice. Inversion sampling
transforms uniform random numbers into the desired distribution, rejection sampling accepts or rejects proposals based on the density, and importance
sampling weights samples from a simple distribution to match the target. Another supporting
[notebook](https://github.com/fritzali/notes/blob/main/MASS/Numerical/sampling.ipynb) draws stellar masses from the Salpeter initial mass function by
inversion and normally distributed numbers with the Box-Muller method and by rejection.

### Exercise

In the hands on notebook, students fit the temperature of a blackbody to a spectrum resembling that of a star and find about 5600 K with gradient
descent, line search, and Metropolis sampling. A second dataset of five points with large uncertainties has a long flat tail and a local minimum next
to the global one. There, both optimizers and samplers can be led astray depending on where they start.

[^1]: M. Linhoff, W. Rhode, *Statistical Methods of Data Analysis*, Dortmund, 2023
[^2]: A. Casey, lecture notes [Data Analysis and Machine Learning](https://andycasey.github.io/teaching/phs5000/) from 2022
[^3]: B. Frederickson, blog post [Interactive Tutorial on Numerical Optimization](https://www.benfrederickson.com/numerical-optimization/) from 2016
[^4]: M. Juvela, *Comparison of Modified Black-Body Fits for the Estimation of Dust Optical Depths in Interstellar Clouds*, Astronomy & Astrophysics, 2023
[^5]: L. Armijo, *Minimization of Functions Having Lipschitz Continuous First Partial Derivatives*, Pacific Journal of Mathematics, 1966
