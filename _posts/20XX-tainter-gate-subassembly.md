---
published: false
date: XXXX-XX-XX
title: "One subassembly, a whole gated structure: piers that repeat by station"
description: "A Subassembly Composer subassembly that draws a levee, then switches to gate bays with an ogee crest and repeating piers, all driven by the station."
kicker: "Subassembly Composer"
tags: [civil-3d, subassembly-composer, corridors, hydraulic-structures]
---

<!-- TK notes:
- Baseline runs along the levee/dam axis; the section is the flow direction
- Pier logic: mod(Baseline.Station - start, bayWidth + pierWidth) < pierWidth → draw pier
- Gate bays: ogee crest shape X^1.85 = 2·Hd^0.85·Y (vertical upstream face), pick a design head
- Corridor region switch: levee prism region → gated structure region
- Gotcha: corridor lofting between sections makes wedges; need sections at both pier faces
- Production version: SA puts coded marker points at pier centers, Dynamo places solids/families there
- Deliverables: .pkt, sample DWG, short video/GIF of the region switch
-->

TK intro: corridors are supposed to draw roads. This one draws a gated structure through a levee.

## The idea

TK: one subassembly, two modes. Most of the alignment is levee prism; one region switches to gate bays and piers.

## Repeating piers from the station

TK: the modulo trick, parameters (start station, bay width, pier width, pier count).

## The ogee crest, in math

TK: the standard crest equation, how it becomes a loop of points in Subassembly Composer.

## The corridor gotcha: lofting

TK: why piers turn into wedges, and how sections at each pier face fix it (frequency, region breaks).

## The production version

TK: marker points + Dynamo.

## Download

TK: .pkt and sample DWG.
