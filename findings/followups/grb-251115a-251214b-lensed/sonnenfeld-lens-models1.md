---
# Follow-up template for an existing Skydex finding.
# Save as: findings/followups/<parent-id>/<slug>.md
# Never edit someone else's parent finding; add a follow-up instead.

parent: grb-251115a-251214b-lensed                 # Required: existing findings/<parent>.md slug
id: sonnenfeld-lens-models1                  # Required: unique lowercase slug under this parent
title: Exploring mass models for the lens
kind: follow-up                             # Required: follow-up | correction (use 'correction' if refuting or correcting a claim)
author: Alessandro Sonnenfeld (@astrosonnen)     # Required: name and GitHub handle (used for edit ownership)
date: 2026-12-13                            # Required: UTC date of follow-up
summary: Checked if the time delay and magnification ratio make sense, given the observed image positions relative to the lens. They do.

reproduce:
   command: python3 findings/followups/grb-251115a-251214b-lensed/code/sonnenfeld-lens-models1/fit_powerlaw.py
   files:
     - path: findings/followups/grb-251115a-251214b-lensed/code/sonnenfeld-lens-models1/fit_powerlaw.py
       label: Fits an axisymmetric power-law lens, makes a plot.
   #data_inputs: "Distance between Images 1 and 2 and the lens."

# Strongly encouraged when you have imaging/figures: sky cutout(s) and/or figure rendered as the left-hand thumbnail on the follow-up card (tap to open full-size modal; same schema as main finding `images:`)
# Save local images under findings/followups/<parent-id>/assets/<slug>/ (WebP/JPEG/PNG/SVG, <= 150 KB each)
images:
   figure: findings/followups/grb-251115a-251214b-lensed/assets/sonnenfeld-lens-models1/circular_powerlaw.png
   figure_caption: "Circular power-law lens. Predicted magnification ratio and time delay as a function of the density slope, for a few values of the distance of image 1 from the lens."

# Optional: set to true later if you need to retract your own follow-up
# withdrawn: true
---

## Findings

I checked whether the time delay and magnification ratio are reasonable, given the observed image positions. I fitted a circularly symmetric power-law profile to the two image positions, relative to the lens centre. As the position of Image 1 is quite uncertain, I explored a few possible values.

# Time delay

- The time delay has the correct sign: Image 1 arrives first. This is a consequence of its distance from the lens being larger than that of Image 2 (for a circular lens, at least). 
- The amplitude of the delay depends, first of all, on the source redshift (larger delay for lower redshift). For zs=1.5, the predicted time delay is comparable to the observed one, provided that Image 1 is sufficiently far from the lens.
- At fixed image position, the delay increases with the density slope: a lens with a steeper density profile produces a longer delay. This could be interesting for future lensed GRBs: if we can get a precise localisation of the afterglows and the source redshift, we can use the time delay to measure the density profile of the lens (easier than the Hubble constant).

# Magnification ratio

- The predicted magnification ratio is in all cases more modest than the one reported based on the gamma emission. But this is not a big deal, because it could be due to microlensing.

# Caveats

This is a very simple model. The next step should be to drop the circular symmetry assumption.

