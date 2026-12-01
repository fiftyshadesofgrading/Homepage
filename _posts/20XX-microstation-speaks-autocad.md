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
- Verify before writing: which AutoCAD commands are supported, how options/prompts behave, whether it needs a DWG file open or works in a DGN too, and anything that's missing.
- History: July 8, 2008 joint announcement: RealDWG one way, the DGN Toolkit the other, plus reciprocal API support. The Open Design Alliance angle.
- Civil seams: Civil 3D objects in OpenRoads via the Autodesk object enabler (locked AEC objects, copyable to DGN); LandXML both ways; IFC; iTwin connectors reading DWG/RVT
- No company/client/agency names beyond the software vendors. Keep it nerdy, not partisan.
- Screenshot or GIF: DWG CIRCLE running in MicroStation
-->

If you've used MicroStation for years, you already know the key-in field is where the real power lives. What I didn't know until recently is that it speaks AutoCAD. Put `DWG` in front of an AutoCAD command and MicroStation runs it: `DWG CIRCLE` places a circle the AutoCAD way.

TK: my reaction, and why it isn't as strange as it sounds.

## How the DWG prefix works

TK: the syntax, which commands are supported, how prompts and options behave, any setup needed. Screenshot.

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
