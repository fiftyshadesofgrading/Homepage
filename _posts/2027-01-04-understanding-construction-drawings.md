---
published: false
date: 2027-01-04
title: "How to read a set of construction drawings"
description: "New to AEC? A plan set is a book with its own grammar. How it's organized, what the views mean, and how to follow a callout from one sheet to another."
kicker: "Nuts and bolts"
tags: [civil-3d, autocad, plans, architecture, engineering]
---

<!-- TK notes:
- Audience: new hires, interns, career changers, people from adjacent fields. Keep it friendly, no jargon without a definition
- Screenshots needed (my own sample set, no client work): cover sheet with sheet index, title block (labeled), a plan view, a profile, a section, a detail sheet, a legend, a callout bubble and its target detail
- Possible download: a small fake plan set PDF made from my demo template
- Decide: civil-focused with a nod to architecture/MEP, or equal weight to all
-->

TK intro: the first plan set I ever had to review, and why it felt like reading a book in a language I half knew.

A set of construction drawings isn't a pile of pictures. It's a book: it has a table of contents, chapters by discipline, a glossary, and cross-references on almost every page. Once you know the structure, you can find anything.

## Parts of a plan set

Sets usually follow the same order, from the big picture down to the details. Each discipline gets a letter, which shows up in the sheet number:

| Discipline | Letter | What's in it |
|---|---|---|
| General | G | Cover sheet, sheet index, general notes, abbreviations, legend |
| Survey / existing conditions | V | What's there today: topo, utilities, boundaries |
| Civil | C | Demolition, site layout, grading and drainage, utilities, erosion control |
| Landscape | L | Planting, hardscape, irrigation |
| Structural | S | Foundations, framing, structural details |
| Architectural | A | Floor plans, elevations, sections, schedules |
| Mechanical / plumbing / electrical | M / P / E | Systems, equipment, risers |

A sheet number like **C-301** reads as: Civil, sheet type 3, sheet 1. TK: explain the sheet type digit as I use it, and note that every office numbers a little differently.

TK screenshot: a sheet index.

### The title block

TK screenshot: a labeled title block.

Every sheet has one, and it answers the basic questions before you look at the drawing:

- **Project and sheet title:** what you're looking at.
- **Sheet number:** where it sits in the set.
- **Revisions:** what changed, and when. Always check you're on the latest.
- **Seal and signatures:** who's professionally responsible.
- **Scale and north arrow:** often in the title block or right next to the view.

### General notes and the legend

Read these first. The legend tells you what every line, hatch and symbol means *in this set*. The general notes hold the rules that apply everywhere, so they don't get repeated on every sheet.

## Types of views

The same project gets drawn from several directions:

- **Plan:** looking straight down. Most civil sheets are plans: layout, grading, utilities.
- **Profile:** a long cut along a line, like a road centerline or a pipe run, with the horizontal stretched less than the vertical so slopes are readable. TK screenshot.
- **Section:** a slice across something, like a road cross section or a wall. TK screenshot.
- **Elevation:** looking straight at the side of something, like a building face.
- **Detail:** a zoomed-in drawing of one piece, like a catch basin or a curb, usually on its own detail sheets.
- **Schedule:** a table instead of a drawing: doors, structures, pipes, plantings.

> **Scale matters.** A plan at 1" = 40' and a detail at 1" = 1' are both "to scale," just very different ones. Never measure a drawing marked NTS (not to scale).

## Symbology

TK screenshot: a legend.

- **Linetypes:** existing features are usually lighter or dashed, proposed work heavier and solid. Utilities get their own patterns and labels (SS, W, G, E).
- **Hatches:** fill patterns for materials and areas, like pavement, concrete or areas to demolish.
- **Abbreviations:** INV (invert), TC/BC (top/bottom of curb), FFE (finished floor elevation), EX (existing). The abbreviation list is in the general sheets.
- **Spot elevations and contours:** how a civil plan shows the shape of the ground. TK: link my cut/fill labels post.

## Following a callout

This is the skill that makes a set click. A **callout bubble** points from one view to another:

TK screenshot: a section marker on a plan, and the section it points to.

A bubble reading **3 / C-501** means: detail 3, on sheet C-501. Flip to that sheet, find detail 3, and you'll see the same bubble labeling it, often with a note pointing back to where it was cut. Section markers work the same way, with an arrow showing which way you're looking.

## How I actually review a set

TK: my order of operations. Draft:

1. Cover sheet and sheet index: what's here, and is anything missing?
2. General notes and legend.
3. Existing conditions, so I know what's there before I look at changes.
4. The main plan sheets for my discipline.
5. Follow callouts into details and sections as questions come up.
6. Check revisions and the latest dates before I mark anything up.

TK closing: the set is the contract. If it isn't on the drawings, it doesn't get built.
