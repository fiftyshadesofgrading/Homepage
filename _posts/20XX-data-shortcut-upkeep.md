---
published: false
date: XXXX-XX-XX
title: "Data shortcut upkeep: keeping DREFs alive when folders move"
description: "Data shortcuts are great until someone renames a folder. How to set them up so they survive, and how to repair them when they don't."
kicker: "Civil 3D project setup"
tags: [civil-3d, data-shortcuts, project-management, quickie]
---

<!-- TK notes:
- Cover: working folder, project folder, _Shortcuts XML files, the reference in the host drawing
- Repair paths: Data Shortcuts Editor (standalone), Repair Broken References, Set Working Folder
- Relative vs. absolute paths, mapped drives vs. UNC
- Promote vs. keep referenced; synchronize warnings
- What not to do: copying projects in Windows Explorer and hoping
- Screenshot: Prospector broken-reference icons
-->

TK intro: the project moved servers, and now every drawing has a little yellow triangle.

## How data shortcuts actually work

TK: source drawing → shortcut XML in _Shortcuts → reference in the host drawing. Three links in the chain.

## Setting up so they survive

TK: working folder, mapped drive vs. UNC, keep the project structure intact, one shortcut source per object.

## Repairing them

TK: Data Shortcuts Editor, Repair Broken References, editing the XML as a last resort.

## Routine upkeep

- TK: synchronize when Prospector tells you to
- TK: clean out stale shortcuts
- TK: archiving a project without breaking it

## Things I don't do anymore

TK.
