---
downloads:
  - file: ../exports/exp-02-speed-of-light.pdf
    title: Download experiment PDF
    static: true
title: The Speed of Light
short_title: 2. The Speed of Light
label: exp-speed-of-light
numbering:
  enumerator: "2.%s"
---

# Experiment 2 — The Speed of Light

[Objectives](#goals-02) · [Pre-lab](#review-02-pre-lab) · [Procedure](#review-02-procedure) · [Analysis](#review-02-analysis) · [Post-lab questions](#review-02-post-lab) · [Timing a round trip](#worked-02) · [Before you move on](#check-02)

```{tip} Notebook prompt
:class: qp-chapter

Draw the two signal paths. Label which parts of the measured delay are common to both configurations.
```

:::{admonition} At a glance
:class: seealso

**Accompanies** Chapter 2, *Special Relativity*
**Apparatus** Pulsed laser diode or fast LED, two photodiodes, ≥100 MHz oscilloscope, folded optical path
**You will measure** the speed of light in air by time of flight, targeting $\sim1$–$3\%$ if the timing is stable
**Report** Short
:::

(goals-02)=
## Objectives

By the end of this experiment you should be able to:

- Measure a nanosecond time interval with an oscilloscope, and state what
  limits the measurement.
- Extract a propagation speed from the *slope* of delay versus distance, and
  explain why this is better than dividing a single delay into a single
  distance.
- Distinguish the instrumental delays that cancel in a slope from those that
  do not.
- Explain what it means for $c$ to be a defined constant, and what is
  therefore actually being measured here.

## Textbook connection

Read §2.1–2.3. Einstein's second postulate makes $c$ the same in every
inertial frame; since 1983 the metre has been *defined* so that
$c = 299\,792\,458\ \text{m/s}$ exactly. You are therefore not measuring a
constant of nature this afternoon — you are calibrating your meter stick
against your oscilloscope. That is a slightly deflating way to put it, and it
is worth being clear-eyed about, because it is exactly the kind of
definitional shift that Chapter 2 argues relativity forced on physics. The
[BIPM definition of the metre](https://www.bipm.org/en/si-base-units/metre)
fixes the value of $c$ **in vacuum**. This experiment measures pulse travel
through air; its group speed differs from vacuum $c$ by roughly three parts
in ten thousand, smaller than the target uncertainty here. State this
approximation when comparing your result with the defined value.

## Theory

### Time of flight

Light emitted at time $t_0$ and detected after traveling a distance $L$
arrives at

$$
t = t_0 + \frac{L}{c} + \tau,
$$ (eq-sol-tof)

where $\tau$ represents fixed delays in a single detection channel. In the
actual two-channel measurement, the common source turn-on time cancels;
$\tau$ represents the difference between the reference and signal path
lengths, detector and amplifier delays, and cable delays. It may be
comparable to the flight time you are trying to measure and is best measured
as the intercept rather than assumed from component labels.

The way out is not to measure $\tau$ but to *eliminate* it. Take the delay
$\Delta t$ at two or more path lengths $L$. Since $\tau$ does not depend on
$L$,

$$
\Delta t(L) = \frac{L}{c} + \tau
\qquad\Longrightarrow\qquad
\frac{d(\Delta t)}{dL} = \frac{1}{c}.
$$ (eq-sol-slope)

Fit a straight line to $\Delta t$ against $L$; the inverse slope estimates
the light speed in air and the intercept estimates $\tau$. This cancellation
works only if the reference path and the channel delays stay fixed as $L$
changes.

This is a general and important technique: **when an unknown offset
contaminates a measurement, vary the quantity of interest and fit a slope.**
It reappears in Experiments 6, 8, and 13.

```{figure} ../images/exp02-slope-fit-concept.svg
:label: fig:exp02-slope-fit
:alt: A plot of delay against path length: the data fall on a straight line whose slope is 1/c and whose y-intercept is the fixed instrumental delay tau, which is unknown but drops out of the slope.

The slope-fit trick. $\tau$ shifts every point up by the same fixed amount, so it changes the intercept but not the slope — the fit recovers $c$ without ever needing to know $\tau$.
```

### What limits you

An oscilloscope of analog bandwidth $B$ has a 10–90% rise time of about

$$
t_r \approx \frac{0.35}{B},
$$ (eq-sol-risetime)

so a $100\ \text{MHz}$ instrument smears every edge over roughly
$3.5\ \text{ns}$ — about a meter of light travel. This does *not* mean you
cannot do better than a meter. A smeared edge can still be *located* to a
fraction of its rise time, because averaging many acquisitions beats down the
noise on the edge and the scope interpolates between samples. In practice,
with enough signal, sampling, and a stable trigger, locating an edge to a
fraction of a nanosecond may be possible. Measure that timing scatter on your
actual setup. Across a $10\ \text{m}$ path change, $0.4\ \text{ns}$ is about
1.2% of the $33\ \text{ns}$ flight-time change.

The other contributors are: the sampling interval (use the fastest time base
that still shows both edges), trigger jitter (trigger on the *reference*
channel, which is bright and fast), and — the one students usually forget —
the unequal electrical lengths of the two BNC cables. Signal travels in
typical RG-58 at about $0.66c$, so a $30\ \text{cm}$ cable mismatch changes
the channel offset by about $1.5\ \text{ns}$. If the cables remain fixed
throughout the path-length series, that offset changes the *intercept*, not
the fitted speed. Measure the cables and swap them once as a control; a
path-dependent change in electronics or detector response would affect the
slope.

(review-02-pre-lab)=
## Pre-lab

:::{exercise}
:label: q-sol-01

How long does light take to travel $1.00\ \text{m}$? $10.0\ \text{m}$? Express
both in nanoseconds. If your scope's fastest useful time base is
$5\ \text{ns/div}$ with ten divisions across the screen, what is the longest
path difference you can display on one screen without scrolling?
:::

:::{exercise}
:label: q-sol-02

Using [](#eq-sol-risetime), find the rise time of a $100\ \text{MHz}$ scope and
rise time, the total is approximately
$t_r = \sqrt{t_{r,1}^2 + t_{r,2}^2}$ for Gaussian-like responses. Given a
photodiode with $t_r = 2\ \text{ns}$ and a $100\ \text{MHz}$ scope, what total
rise time do you expect to see on the screen?
:::

:::{exercise}
:label: q-sol-03

You will fit $\Delta t = L/c + \tau$ over path lengths from $2\ \text{m}$ to
$12\ \text{m}$. If each $\Delta t$ carries an uncertainty of $0.4\ \text{ns}$
and each $L$ an uncertainty of $5\ \text{mm}$, estimate the relative
uncertainty you expect in the fitted $c$. (A rough estimate is enough: compare
the timing uncertainty to the total spread in $\Delta t$ across your range.)
:::

:::{exercise}
:label: q-sol-04

Since 1983 the speed of light has been fixed by definition. Explain in two or
three sentences what quantity your measurement is therefore actually
determining, and why the experiment is still worth doing.
:::

## Apparatus

- Fast pulsed source: a laser diode module driven by a $\sim1\ \text{MHz}$
  square wave with a fast edge, or a red/IR LED driven hard by a MOSFET
  gate-driver. Check source current and edge-speed requirements; a
  microcontroller GPIO may not drive the source adequately by itself.
- Function generator or microcontroller producing the drive pulse
- Two photodiodes with fast amplifiers (target bandwidth at least 200 MHz;
  a 12 MHz PDA36A2 would broaden the edge substantially and make the target
  timing precision harder to reach)
- Oscilloscope, $\ge 100\ \text{MHz}$, with averaging
- Two front-surface mirrors on adjustable mounts, to fold the path
- Tape measure ($\pm 2\ \text{mm}$) and a target card
- Two BNC cables of *measured*, ideally equal, length

:::{danger}
If the source is a laser diode rather than an LED, confirm its class and
follow the site's laser procedure. Route the folded beam below eye level,
mark the path, keep the room clear, and terminate it on a beam stop. See
[](#lab-safety).
:::

```{figure} ../images/exp02-time-of-flight-schematic.svg
:label: fig:exp02-tof
:alt: A pulsed source is split at a beamsplitter into a short reference path to one photodiode and a folded path via two mirrors to a second photodiode, both feeding a fast oscilloscope.

The time-of-flight bench. A fast pulse is split into a fixed reference path and a folded path of measured length $L$; the inverse slope of delay versus $L$ estimates the propagation speed while fixed channel delays enter the intercept.
```

(review-02-procedure)=
## Procedure

### Before you route the beam

- Trace the short reference path and folded signal path in
  [](#fig:exp02-tof), then sketch the actual room layout with a label for every
  straight segment. Your measured $L$ will be the sum of those segments, not
  the source-to-detector displacement.
- Place the beam below eye level, mark the occupied floor area, and install a
  block immediately behind the signal detector. Switch the source off while a
  mirror or detector is being moved.
- Measure and label the two BNC cables before connecting them. Record detector
  model, amplifier gain, bandwidth limit, probe attenuation, and scope sample
  rate; a saved waveform without these settings is not reproducible.
- Prepare a table with path length, uncertainty, delay, delay scatter, signal
  amplitude, averaging count, and file name. Reserve rows for at least eight
  lengths plus the cable-swap control.
- Save one unaveraged waveform and one averaged waveform at the shortest path.
  These establish the raw noise level and show exactly what the averaging did.

### Part A — Setting up the two channels

1. Mount the source. Split a small fraction of its output onto the
   **reference** photodiode a few centimeters away — a glass slide at $45°$ is
   enough. This channel defines $t_0$ and removes any drift in the source's
   turn-on time.
2. Send the main beam across the room, fold it with the two mirrors, and bring
   it back onto the **signal** photodiode. Start with the shortest workable
   path, about $2\ \text{m}$ total.
3. Trigger the scope on the reference channel. Set both channels to the same
   vertical scale and DC coupling.
4. Turn on averaging (128 acquisitions is a starting point) and compare the
   timing scatter. Averaging reduces random noise; it does not restore edge
   speed lost to limited detector or oscilloscope bandwidth.

**[ ] Checkpoint 1.** Show the instructor two clean,
averaged edges with a stable trigger. If the signal edge is noisy, the beam is
possibly off-center; check beam centering, source stability, and electronic
noise before changing the amplifier gain.

### Part B — The delay measurement

5. Define your timing criterion *before* taking data and use it unchanged for
   every measurement. The 50%-amplitude crossing of the rising edge is a good
   choice; the peak is a bad one, because the two pulses have different shapes.
   Most scopes will do this automatically with a delay or "phase" measurement
   between channels.
6. Record $\Delta t$ and its scatter over several acquisitions.
7. Measure the total optical path $L$ from the source, via both mirrors, to
   the signal detector. Measure it with a tape, along the beam, and record the
   uncertainty. Do not forget the short leg from the beamsplitter to the
   reference detector — it enters $\tau$, so it must not change between runs.
8. Move one mirror to lengthen the path by roughly $1\ \text{m}$, realign onto
   the detector, and repeat. **Collect at least eight path lengths spanning as
   large a range as the room allows.**

:::{warning}
Every time you move a mirror you must re-center the beam on the detector. A
beam that lands on the edge of the photodiode may produce a smaller or
different-shaped pulse whose 50% crossing shifts — a systematic error that
can grow with path length. Re-peak the signal
amplitude after every move.
:::

### Part C — Controls

9. **Swap the two BNC cables** and repeat one measurement. If cable delay is
   the only change, the measured delay shifts by twice the original cable
   offset. This checks the intercept contribution; a fixed offset cancels
   from the fitted slope. Restore the original cabling for the series.
10. **Block the main beam** and confirm that the pulse correlated with the
    reference disappears from the signal channel. A remaining correlated
    pulse suggests electrical crosstalk; find and remove it before fitting.
    Background and detector noise need not disappear completely.
11. If time allows, repeat one path length with the averaging turned off, to
    see what averaging bought you.

(review-02-analysis)=
## Analysis

Fit $\Delta t = L/c + \tau$ with both parameters free.

```python
import numpy as np
from scipy.optimize import curve_fit

L   = np.array([...])          # total optical path, meters
sL  = np.array([...])          # uncertainty, meters
dt  = np.array([...])          # measured delay, seconds
sdt = np.array([...])          # uncertainty, seconds

model = lambda L, inv_c, tau: inv_c * L + tau
p0    = [1 / 3e8, 0.0]
popt, pcov = curve_fit(model, L, dt, p0=p0, sigma=sdt, absolute_sigma=True)

inv_c, tau = popt
s_inv_c    = np.sqrt(pcov[0, 0])
c, sc      = 1 / inv_c, s_inv_c / inv_c**2      # note the 1/x propagation
print(f"c   = {c:.4g} +/- {sc:.2g} m/s")
print(f"tau = {tau*1e9:.2f} ns")

resid = (dt - model(L, *popt)) / sdt
print(f"chi2/nu = {np.sum(resid**2) / (len(L) - 2):.2f}")
```

Note the propagation in the calculation of `sc`: the fit parameter is $1/c$,
so $\sigma_c = \sigma_{1/c}/(1/c)^2$. Fitting $1/c$ rather than $c$ keeps the
model linear; the covariance matrix still depends on a suitable uncertainty
model and stable channel delays.

Because $L$ also carries uncertainty, check whether it matters: the effective
uncertainty on $\Delta t$ from a position error is $\sigma_L/c$. For
$\sigma_L = 5\ \text{mm}$ this is $17\ \text{ps}$, far below your timing
uncertainty — so position error is negligible here, and you should say so
rather than silently ignoring it.

Plot the residuals. A curved pattern suggests an effect that changes with path
length, such as detector illumination, pulse shape, or a changing electronic
delay. Investigate before interpreting the fitted speed.

(review-02-post-lab)=
## Post-lab questions

:::{exercise}
:label: q-sol-05

Quote your $c$ with its uncertainty and compare it with the defined value in
units of $\sigma$. If your result disagrees, is the disagreement in the slope
or would it also show up as a bad $\chi^2_\nu$? What does each case imply?
:::

:::{exercise}
:label: q-sol-06

Your fitted $\tau$ combines the reference-path offset and unequal channel
delays. Estimate the cable and optical-path contributions, then identify
which detector and amplifier delays you have not calibrated. Is the intercept
plausible? Why would a photodiode's *rise time* alone not determine its delay?
:::

:::{exercise}
:label: q-sol-07

Suppose you had made a single measurement at $L = 12\ \text{m}$ and computed
$c = L/\Delta t$, ignoring $\tau$. Using your fitted $\tau$, how far off would
that answer have been, and in which direction? This is the point of the whole
slope method — state it in one sentence.
:::

:::{exercise}
:label: q-sol-08

Rømer inferred a finite light-travel time in 1676 from the changing timing of
Io's eclipses as Earth moved toward and away from Jupiter. Explain why both
reliable eclipse timing and the changing Earth–Jupiter distance are needed to
infer a speed. Which quantity is harder to control in this laboratory setup?
See [NASA's account of Rømer's method](https://pwg.gsfc.nasa.gov/stargaze/Sun4Adop1.htm).
:::

:::{exercise}
:label: q-sol-09

Special relativity asserts that you would obtain the same $c$ if the source
were moving toward you at $0.5c$. Nothing in this experiment tests that.
Describe, qualitatively, an experiment that does — and note what kind of
source you would need.
:::

## Going further

- **Propagation speed in coaxial cable.** Send the same pulse down a long
  spool of RG-58 and measure the delay per meter. You should get
  $v \approx 0.66c$, and $v = c/\sqrt{\varepsilon_r}$ then gives you the
  dielectric constant of polyethylene. Same apparatus, one extra cable, ten
  minutes.
- **Speed of light in a medium.** Put a $1\ \text{m}$ tube of water in the
  beam path and measure the extra delay. Expect $n = 1.33$, so a
  $1.1\ \text{ns}$ shift — right at the edge of what you can resolve, which
  makes it a good exercise in whether you believe your own error bars.
- **Rømer's method, from your desk.** Public ephemerides give the eclipse
  times of Io over a year. Fitting the residual against Earth–Jupiter distance
  reproduces the 1676 measurement in an afternoon of Python and no apparatus
  at all.

(worked-02)=
## Timing a round trip

**Quick reference** — For an out-and-back path to a reflector at distance $d$, the path length is $2d$.

```{admonition} Worked example
**Problem** — A simulated echo returns after 40 ns from a reflector 6.0 m away. What speed does this imply if instrumental delay is negligible?

**Strategy** — Draw the outgoing and return legs before dividing distance by time.

**Solution** — The path is 12 m. Dividing by $40\times10^{-9}$ s gives $3.0\times10^8$ m/s.

**Check** — At this speed the outward trip takes 20 ns, half the measured interval.
```

```{warning} Common mistake
A fixed electronics delay can bias every reading. Repeated timings alone cannot reveal it.
```

**Explore further** — See [the sampling distribution of a mean](https://quadriviumpress.com/beginningStatistics/ch-06-sampling-distributions/) in *Beginning Statistics*.

(check-02)=
## Before you move on

Mark the two endpoints of the light path and check which distance enters your timing calculation.

Next · [Experiment 3 — Relativistic Electrons from Beta Decay](exp-03-relativistic-beta-electrons.md)
