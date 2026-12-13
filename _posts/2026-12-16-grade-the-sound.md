---
published: false
date: 2026-12-16
title: "Grade the sound: I turned a LandXML surface into a synth"
description: "A playhead sweeps across a TIN surface and plays every index contour it crosses. Higher ground, higher notes. Load your own LandXML and listen to your grading plan."
kicker: "Just for fun"
tags: [landxml, surfaces, contours, webgl, web-audio, just-for-fun]
---

<!-- TK notes:
- Demo lives at https://benetelrae.com (link it freely). Demo menu has a synthetic grading plan plus three trimmed Civil 3D sample surfaces
- Screen recording or GIF: playhead sweeping the demo site, rings popping on index contours
- Screenshots: Spectrum, Survey and Mono styles on the same surface
- Offer the synthetic demo site (pad, 2% lot, swale, 3:1 pond) as a download?
- Ask readers to send in weird surfaces
-->

TK intro: every grading plan already has a rhythm. Index contours every fifth line, a 2% lot that barely changes pitch, a pond with 3:1 slopes that sounds like a drum fill. I wanted to hear it.

## How it plays

TK: a playhead sweeps left to right across the surface. Every index contour it crosses is a note, higher ground is a higher pitch, and every regular contour it crosses is a hi-hat, so steep ground gets busy. Flat pads go quiet.

## Getting a TIN out of LandXML

TK: it's just `<Pnts>` and `<Faces>` inside `<Definition surfType="TIN">`. Point order is northing, easting, elevation (watch that one). Skip invisible faces (`i="1"`). Short trimmed snippet.

## From triangles to contours in the browser

TK: rasterize the TIN to a height grid, put it in a float texture, and let a fragment shader draw the contours. Contour interval is in real units (1 ft, 2 ft, 0.5 m), and index lines snap to real elevations at 5x the interval, same as a plan sheet.

## Grading it live

TK: raise and cut brushes on top of the surface. Fill the pond and the bass line disappears.

## Try it with your own surface

TK: head to [benetelrae.com](https://benetelrae.com), export a surface to LandXML from Civil 3D (or anything else), drop it in, and see what your site sounds like. Nothing uploads anywhere; it all runs in the browser.
