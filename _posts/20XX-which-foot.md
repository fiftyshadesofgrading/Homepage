---
published: false
date: XXXX-XX-XX
title: "The US survey foot retired in 2023. Your templates didn't get the memo."
description: "Two feet, two parts per million, and a datum change coming right behind them. Where the US survey foot actually stands, what SPCS2022 changes, and the questions I'd answer before it bites a project."
kicker: "Coordinates and datums"
tags: [surveying, coordinate-systems, spcs2022, civil-3d, microstation, openroads, standards]
---

The US survey foot has been officially obsolete since January 1, 2023. I still open files in it every month. Templates, seed files, survey control reports, consultant deliverables: it's everywhere, and plenty of people I've worked with still treat it as the normal foot.

They're not as wrong as you'd think. The retirement is real, but it came with a big asterisk, and the change that actually kills it hasn't landed yet. Here's where things stand.

## Two feet walk into a drawing

There are two definitions of the foot in play:

| Name | Definition | In meters |
|---|---|---|
| Foot (formerly "international foot") | Exactly 0.3048 m | 0.3048 |
| US survey foot | Exactly 1200/3937 m | 0.30480061 |

The survey foot is longer by 2 parts per million. That's nothing on a distance: about [0.01 ft per mile](https://amerisurv.com/2023/02/09/the-deprecation-of-the-us-survey-foot/). Nobody's curb is moving.

Coordinates are a different story. State plane values are huge because of the false origin, and 2 ppm of a huge number is a real number:

| Coordinate value (ft) | Difference between the two feet |
|---|---|
| 100,000 | 0.2 ft |
| 500,000 | 1.0 ft |
| 1,000,000 | 2.0 ft |
| 2,000,000 | 4.0 ft |

So a file read in the wrong foot keeps every distance and area correct and quietly slides the whole project a foot or four. That's the dangerous kind of wrong: everything looks right until it meets survey control, a GIS layer or a machine-control model.

## How we got here

The timeline is longer than most people remember:

- **October 2019:** NIST and NOAA's National Geodetic Survey (NGS) proposed retiring the US survey foot.
- **October 2020:** the [final notice](https://www.federalregister.gov/documents/2020/10/05/2020-21902/deprecation-of-the-united-states-us-survey-foot) set the date. From January 1, 2023, the foot is 0.3048 m exactly, [for all applications](https://www.nist.gov/pml/us-surveyfoot).
- **January 1, 2023:** done. NIST now says the survey foot is obsolete and only for historical and legacy applications.

Here's the asterisk. When NGS proposed this, 40 states had specified the US survey foot for the current state plane system (SPCS 83), 28 of them in statute. A federal notice doesn't rewrite state law. So NGS's own policy says it [will keep supporting the US survey foot for legacy uses](https://geodesy.noaa.gov/INFO/Policy/files/SPCS2022-Policy.pdf), meaning SPCS 83 in states that adopted it.

In other words, the survey foot is retired for anything new and still alive for the coordinate system nearly everyone is still using. A couple of states, Kentucky and Washington, switched their statutes to the international foot early. Most are waiting for the real change.

## The real change: SPCS2022 and new datums

The survey foot dies for good with the modernized National Spatial Reference System (NSRS). It's a lot more than a units fix:

- **New horizontal frames.** NAD 83 is replaced by four plate-fixed frames, NATRF2022 for North America. NAD 83 is off the Earth's center by about 2.2 m, and fixing that [moves coordinates by roughly 0.5 to 4 m](https://geodesy.noaa.gov/web/science_edu/presentations_archive/files/NSRS_SCPLS_20240521.pdf), depending on where you are.
- **New heights.** NAVD 88 is replaced by NAPGD2022, built on a gravity-based geoid. NAVD 88 is [biased by about half a meter and tilted about a meter coast to coast](https://www.gpsworld.com/?p=50090), so elevations change too.
- **New state plane.** SPCS2022 has [953 zones](https://www.esri.com/arcgis-blog/products/arcgis-pro/data-management/prepare-your-data-for-the-nsrs-2022), up from 125, designed for low distortion at ground level. Coordinates are published in meters, and if you want feet, it's the international foot. The [US survey foot won't be supported at all](https://geodesy.noaa.gov/INFO/Policy/files/SPCS2022-Policy.pdf).

Where it stands as I write this: all the beta products are out on the [NGS beta site](https://beta.ngs.noaa.gov/), open for public testing until at least March 2027, and the official switch is expected sometime in 2027. The original plan was 2022, hence the name. Datums are hard.

## The trap

The foot change and the datum change arrive together. One is a 2 ppm problem and the other is a multi-meter problem, and they'll be riding in the same files.

For a while every shop will have three kinds of projects in flight: legacy SPCS 83 in survey feet, SPCS 83 in international feet, and SPCS2022 in international feet or meters. Files will get referenced across those lines. Somebody will "fix" a shift by moving the drawing. Somebody will apply a scale factor twice.

None of that is exotic. It's the same coordinate hygiene problem we already have, with more ways to get it slightly wrong.

## What I check in a file today

**Civil 3D / AutoCAD**

- **Drawing units and zone** in Drawing Settings, Units and Zone. Read the zone description, not just the code.
- **`INSUNITS`**: 2 is feet, 21 is US survey feet. It's a quick tell for what the template author intended.
- **Templates:** if the DWT doesn't say which foot, every drawing made from it inherits the guess.

**MicroStation / OpenRoads**

- **Working units** in Design File Settings. US Survey Feet and Feet are separate choices.
- **The geographic coordinate system**, which carries its own unit. Working units and the GCS should agree.
- **Seed files:** fix the seed, not a thousand files made from it.

**Either platform**

- **Query a control point** from the survey report and compare. That's the only test that proves anything.
- **Overlay something geolocated**, like aerial imagery or a GIS layer. A uniform foot-or-two offset that grows with coordinate size smells like the wrong foot.
- **Ground or grid?** A small scale difference is usually a combined scale factor, not a units problem. Know which one you're looking at before you fix anything.

## Write it down before you need it

This belongs in the project execution plan and in the template, not in someone's head. For every project I'd want a short block that answers:

| Question | Example answer |
|---|---|
| Horizontal datum and realization | NAD 83(2011) |
| Projection and zone | SPCS 83, East zone |
| Linear unit | US survey foot |
| Vertical datum and geoid | NAVD 88, GEOID18 |
| Grid or ground? | Grid. If ground, state the combined scale factor and its origin |
| Source of truth | Survey control report, with date |
| Change plan | Stay on SPCS 83 for the life of the project, or convert at a named milestone |

That last row is new. Long projects that start before the switch and finish after it need a decision up front: stay on the old system to the end, or convert at a defined point. Making that call deliberately is cheap. Discovering it during staking isn't.

The survey foot isn't dead yet. It's just retired and still coming into the office, like a lot of us will be. Label it, check it, and plan the move.
