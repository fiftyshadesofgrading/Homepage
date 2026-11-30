---
published: true
date: 2026-12-11
title: "Your DWG is fat: a diet plan"
description: "Registered applications, scale lists, orphaned linetype data and other junk that makes a 200 KB drawing weigh 40 MB, and how to get rid of it."
kicker: "AutoCAD nuts and bolts"
tags: [autocad, civil-3d, cleanup, purge]
---

Every office has one: the drawing that takes a minute to open, freezes when you copy and paste from it, and weighs 40 MB while holding about six lines and a north arrow. The geometry isn't the problem. The junk riding along with it is, and most of that junk came from other drawings.

## The symptoms

- A slow open, with the progress bar sitting still for no obvious reason.
- Copy and paste between drawings that takes seconds instead of milliseconds.
- A file size that makes no sense for what's in it.
- Annotation scale lists a mile long, full of names ending in `_XREF`.

## Registered applications (regapps)

Every add-on that touches a drawing can leave a registered application name behind. They're tiny, but they get copied along with anything you paste or insert, so they multiply from drawing to drawing until some files carry tens of thousands of them.

To count them, paste this at the command line:

```lisp
(setq n 0 r (tblnext "APPID" T)) (while r (setq n (1+ n) r (tblnext "APPID"))) n
```

To clear the unused ones: `-PURGE` → `R` (Regapps) → `*` → `N` (don't verify each one). Count again afterwards. I've watched that number drop from five figures to a couple dozen.

## Scale lists

Attach an xref and its annotation scales can come along with it, renamed with an `_XREF` suffix. Nest a few xrefs and you get entries like `1:20_XREF_XREF`, hundreds of them, in every scale dropdown.

Fix: `-SCALELISTEDIT` → `R` (Reset) → `Y` → `E` (Exit). That puts the list back to the defaults. If your office uses a custom scale list, reset first, then add your scales back (or save them in your template so a reset brings them back).

## Orphaned linetype data

Drawings that have been anywhere near a MicroStation file (a DGN import, or a DWG that started life as one) can carry orphaned DGN linetype data. It can't be seen and it isn't used, and it's notorious for bloating files.

`PURGE` has an option for it: tick **Orphaned data** in the dialog, or at the command line `-PURGE` → `O`. If you work with DOT or federal files that came out of MicroStation, this is often the one that matters most.

One Civil 3D catch: `PURGE` only cleans up AutoCAD's named objects and doesn't touch Civil 3D styles. For those, use `PURGESTYLES` (Manage tab → Purge), and run it more than once, since child styles have to go before their parents can. Use with extreme caution: it will happily strip styles your template was counting on.

## Excessive references

External references and data references should be used throughout a project with care. How you overlay or attach XREFs, and make sure each model has access to the information it needs, matters a lot. Avoid bogging a file down with references: be selective, and use data references where possible. Gravity Pipe and Pressure Pipe networks in particular can gum up a file, especially when they come in through a reference.

Raster and PDF underlays can be another pain point for users, causing files to feel heavy, laggy and awkward to pan or zoom. One fix for imagery is to downsample the image to reduce its overall size. Also consider converting TIFFs to PNG format. For PDF underlays, it may save overhead to use `PDFIMPORT` to bring the vector PDF geometry into the AutoCAD environment, and then detach the reference. 

## The suspects

- **Unused blocks, anonymous blocks, layers, styles and linetypes:** `-PURGE` → `A` (All) → `*` → `N`. Run it two or three times, because purging one thing can free up something it was holding (a block that used a layer that used a linetype).
- **Exploded Blocks or Dimensions:** these entities are meant to be grouped together and greatly increase the efficiency of a drawing. Avoid exploding blocks.
- **Block Basepoints & Dynamic Blocks:** blocks with an extremely distant basepoint may behave like a giant object, something to avoid. Blocks using visibility states or block tables should be mindful of the geometry and logic found within.
- **AEC Proxy Objects:** AutoCAD Architecture & Civil 3D users, as well as MEP consultants should be intimately familiar with the `EXPORTTOAUTOCAD` and use it where required. Proxy Objects put an undue strain on file opening and usability. 
- **Unused Layer Filters:** if you have hundreds or a thousand layer filters, this can increase file size and have an impact on any references.
- **Civil 3D Surfaces & Corridors:** in Civil 3D the surface and corridor features both deliver oodles of data and graphics. These have a massive impact on the performance of a file. Consider reducing the number of triangles/points used in the surface and adjust the corridor frequency until the desired resolution is found.
- **Automatic Rebuilds:** it may be tempting to leave both corridors and surfaces to 'Rebuild Automatically...' so that you never have to worry about those features staying up to date. You will learn quickly that those features can bring your machine to a stop, even for the smallest of edits. I recommend leaving this turned off and monitoring the Prospector for any out of date items. 
- **Errors:** `AUDIT` → `Y` fixes what it finds. If a drawing won't open cleanly, `RECOVER` is the heavier version.
- **Excessive Viewports:** floating viewports on layouts do add a level of overhead to a drawing. A drawing with (god forbid) hundreds of viewports will grind to a halt.
- **OLE-linked Excel:** users have noticed that linked tables can add to the amount of time required to open a file by a huge amount. Be deliberate when pulling in data references such as this.
- **Constraint Nodes:** a drawing loaded with geometric and dimensional constraints can be slow to open. If nobody needs them, `DELCONSTRAINT` strips them out.
- **3D Solid history:** solids that remember every operation that built them. The **Orphaned data** purge above clears it, and `SOLIDHIST` set to 0 stops new solids from recording it.
- **Hatch Density:** dense patterns over big areas are expensive to draw. `HPMAXLINES` caps how many lines a single hatch can generate.


## The last resort
`-WBLOCK` the whole drawing (`*`) out to a new file. Only what's actually used gets written. Open the new file and check it carefully before you throw away the old one.

Civil 3D is where this gets debatable. I heard it straight from the horse's mouth at Autodesk that WBLOCK can rewrite an entire Civil 3D project drawing database, and I've used it that way. Not everyone agrees, though. Some state DOT Civil 3D standards say to WBLOCK plain AutoCAD objects only, never Civil 3D objects, because it can leave corrupted elements behind. Others allow it with ground rules: don't set an insertion point (it shifts your coordinates), and drag your layouts into the new drawing with DesignCenter. If you're delivering to a DOT, check what their standard says before you hand them a WBLOCKed file.

## One script for all of it

A script file (`.scr`) is just keystrokes, one per line. Here's mine:

```
-PURGE R * N
-PURGE O
-SCALELISTEDIT R Y E
-PURGE A * N
-PURGE A * N
-PURGE A * N
AUDIT Y
QSAVE
```

Run it with `SCRIPT` on one drawing. Prompts move around between versions, so walk through each line by hand once in your version before trusting the script. To run the same script on a whole folder of drawings without opening any of them, see my [accoreconsole post](/blog/2026/12/02/accoreconsole/).
