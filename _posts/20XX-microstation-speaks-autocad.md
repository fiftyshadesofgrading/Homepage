---
published: false
date: XXXX-XX-XX
title: "Type DWG CIRCLE in MicroStation. Seriously."
description: "MicroStation will run AutoCAD commands if you put DWG in front of them. A MicroStation user's tour of where the two platforms quietly share code, and where the seams still show."
kicker: "Interoperability"
tags: [microstation, openroads, autocad, civil-3d, dwg, dgn, interoperability]
---

<!-- TK notes:
- Audience: experienced MicroStation/OpenRoads users who keep getting DWG deliverables. Not a beginner intro, not a "which is better" post. Skip explaining key-ins, levels, workspaces, etc.
- Hook: the Bentley help page for the DWG prefix ("enter DWG, then the AutoCAD command", e.g. DWG CIRCLE). Link it. Confirm which version first documented it.
- Sources: Bentley help "Supported AutoCAD Commands" (GUID-E68D82D1...), "Using a Command Prefix", Bentley wiki TechNotes on PGP files and the DGN prefix fix. Still to test: which aliases fail, and anything version-specific.
- History: July 8, 2008 joint announcement: RealDWG one way, the DGN Toolkit the other, plus reciprocal API support. The Open Design Alliance angle.
- Civil seams: Civil 3D objects in OpenRoads via the Autodesk object enabler (locked AEC objects, copyable to DGN); LandXML both ways; IFC; iTwin connectors reading DWG/RVT
- No company/client/agency names beyond the software vendors. Keep it nerdy, not partisan.
- Screenshot or GIF: DWG CIRCLE running in MicroStation
-->

If you've used MicroStation for years, you already know the key-in field is where the real power lives. What I didn't know until recently is that it speaks AutoCAD. Put `DWG` in front of an AutoCAD command and MicroStation runs it: `DWG CIRCLE` places a circle the AutoCAD way.

TK: my reaction, and why it isn't as strange as it sounds.

## How the DWG prefix works

There are three ways in:

- **`DWG` + the command:** `DWG CIRCLE`, `DWG MOVE`, `DWG CLAYER <name>`.
- **The command prefix:** a backslash by default, so `\CIRCLE`. It's set by `MS_DWG_COMMANDPREFIX`, and the help even suggests a space as a handy prefix. Don't pick anything that collides with a real key-in (`AC` would grab `ACTIVE ANGLE`).
- **Prefix + PGP alias:** `\C` reads your `acad.pgp` (set by `MS_DWG_PGPFILE`). This has been around since V8.1.

Things a MicroStation regular will notice:

- These are *similar*, not identical. Each `DWG` command maps to a native tool (`DWG CIRCLE` → `PLACE CIRCLE ICON`, `DWG CLAYER` → `ACTIVE LEVEL`).
- Options don't show in the key-in window. They live in Tool Settings like always.
- The backslash prefix only works in DWG files by default. To use it in a DGN, add `dwgsettings.ma` to `MS_DGNAPPS`.
- Not every AutoCAD alias works. TK: test a handful and list the misses.

TK: screenshot or GIF of `DWG CIRCLE` and `\C` side by side.

## The round-trip gotchas Bentley documents itself

Bentley's AutoCAD-to-MicroStation help page is written for AutoCAD users learning MicroStation, but read it backwards and it's a list of what breaks when DGN and DWG trade places:

| Thing | DGN side | What happens in DWG |
|---|---|---|
| Line weight | Pixels | Needs the Line Weight Scale on Save As DWG/DXF Options, or weights shift |
| Line codes 1–7 | Scaled to the screen, not drawing units | Needs a Line Code Scale on export to become real linetypes |
| Levels | Named *and* numbered | Name only in DWG workmode |
| Viewport freeze | Not a thing | Only available in DWG workmode |
| Models | Unlimited design, drawing and sheet models | One model space plus layouts |
| System variables in fields | No DGN equivalent | Values are gone if a DWG gets saved as DGN |
| Units | Working Units in Design File Settings | On open, Design Center Units is the reliable choice |
| New file | DWG seed makes a DWG, DGN seed makes a DGN | Save As ignores the seed and copies the source file |
| Fit View vs. Zoom Extents | Fits visible geometry only | Includes layers that are off, so the two disagree |

TK: which of these I've actually been bitten by, with a war story or two (no names).

## Why MicroStation can do this at all

TK: the 2008 deal. RealDWG went to Bentley, the DGN Toolkit went to Autodesk, and both agreed to support each other's APIs. File-format peace, sales-floor war.

## Where the seams are today

| Path | What works | Where it breaks |
|---|---|---|
| DWG in MicroStation | TK | TK |
| Civil 3D objects in OpenRoads (object enabler) | TK | TK: locked AEC objects |
| LandXML (alignments, surfaces) | TK | TK |
| IFC | TK | TK |
| iTwin connectors (DWG, RVT) | TK | TK |

## What this means for mixed-platform projects

TK: practical advice for a MicroStation-first team receiving or delivering Civil 3D work: which format for which object, what to ask for up front, what never survives.

## The frenemy takeaway

TK: they share code at the file-format level and fight at the sales level. Knowing where the seams are is the useful skill.
