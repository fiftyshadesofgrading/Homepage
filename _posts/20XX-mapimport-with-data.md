---
published: false
date: XXXX-XX-XX
title: "MAPIMPORT: bringing in shapefiles with their data attached"
description: "Civil 3D can import GIS data and keep the attribute table. It's not the full Map 3D experience, but it gets you further than most people think."
kicker: "Civil 3D quickie"
tags: [civil-3d, map-3d, gis, shapefile, quickie]
---

<!-- TK notes:
- Quickie format: problem in one line, steps, the gotcha, sample data
- Sample data: a small public shapefile (parcels or hydrants) with a useful attribute table
- Screenshots: Import dialog, Data column, Properties palette showing object data
- Cover coordinate system / Input Coordinates column
- Link forward to the Map 3D theming post and back to the KML post
-->

TK one-line problem: someone sends a shapefile and you need the linework *and* the table.

## The import

TK: MAPIMPORT, pick the file, the dialog columns (Layer, Input Coordinates, Data, Points).

## The part people skip: the Data column

TK: "Create object data" (or link to a database). Without it you get dumb linework.

## Coordinate systems

TK: set the input coordinate system so it lands in the right place; drawing needs one assigned.

## Where the data ends up

TK: object data in the Properties palette; what you can do with it in plain Civil 3D, and where it runs out.

## Gotchas

- TK: points come in as points/blocks?
- TK: long field names / truncation
- TK: closed polylines vs. polygons
