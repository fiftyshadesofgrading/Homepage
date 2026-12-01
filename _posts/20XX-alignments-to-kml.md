---
published: false
date: XXXX-XX-XX
title: "Alignments to KML: why yours ended up flat (or in the ocean)"
description: "Getting a Civil 3D alignment into Google Earth takes two things most templates don't give you: a coordinate system and a style that isn't flattened."
kicker: "Civil 3D quickie"
tags: [civil-3d, alignments, kml, gis, quickie]
---

<!-- TK notes:
- Quickie format: problem in one line, steps, the gotcha, sample DWG
- Confirm the exact export path/command used, and which versions it works in
- Screenshot: Display tab with the flatten setting, before/after in Google Earth
- Sample download: small style DWG with an "Export – 3D" alignment style
- Possible follow-up: HackingCivil3D command that swaps styles, exports and swaps back
-->

TK one-line problem: you export an alignment to KML and get nothing, a flat line, or a line off the coast of Africa.

## Step 0: the drawing needs a coordinate system

TK: KML is always WGS84 longitude/latitude. No assigned coordinate system, no transform. Where to check it (MAPCSASSIGN / Drawing Settings).

## The gotcha: flattened styles

TK: the alignment style has to be displayed in 3D, not flattened to elevation. Plenty of templates flatten every alignment style by default, and the export quietly breaks.

TK: ten-second check: where the setting lives in the style's Display tab.

## The fix

TK: make a dedicated "Export – 3D" style, drag it in from a small style DWG (no need to touch a locked template), switch, export, switch back.

## Steps

1. TK
2. TK
3. TK

## Download

TK: sample DWG + export style.
