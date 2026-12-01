---
published: false
date: XXXX-XX-XX
title: "LandXML: what's actually in the file (and what never makes the trip)"
description: "LandXML is the lingua franca for surfaces, alignments and points. It's also a lossy format. Here's what survives and what doesn't."
kicker: "Civil 3D data exchange"
tags: [civil-3d, landxml, data-exchange, interoperability]
---

<!-- TK notes:
- Open a real export in a text editor and walk the structure (screenshot or trimmed snippet)
- Build a "survives / doesn't" table by round-tripping a sample: surface, alignment, profile, points, parcels, pipe network, corridor
- Note LandXML 1.2 is old (schema basically frozen); mention version settings in LandXML Settings
- Use cases: machine control, other design software, review tools, archiving
- Possible companion: tiny script that summarizes a LandXML file
-->

TK intro: everyone exports LandXML. Few people open one.

## What's inside

TK: it's just XML. Units, CoordinateSystem, Surfaces, Alignments, CgPoints, Parcels, PipeNetworks. Short annotated snippet.

## What survives the trip

| Object | What comes across | What doesn't |
|---|---|---|
| Surface | TK | TK |
| Alignment | TK | TK |
| Profile | TK | TK |
| Points | TK | TK |
| Parcels | TK | TK |
| Pipe network | TK | TK |
| Corridor | TK | TK |

## The settings that bite

TK: LandXML Settings (export precision, angle/station formats, surface faces vs. points, import options).

## Limitations

- TK: styles, labels and rules don't travel; it's data, not design intent
- TK: corridors and assemblies
- TK: schema age, vendor dialects

## When I reach for it (and when I don't)

TK.
