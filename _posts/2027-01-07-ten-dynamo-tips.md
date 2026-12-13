---
published: false
date: 2027-01-07
title: "Ten things I wish I knew about Dynamo"
description: "Dynamo space vs. model space, lacing, run modes, the Player, and why a drawing is secretly a block. The stuff I wish someone had told me on day one."
kicker: "Nuts and bolts"
tags: [civil-3d, dynamo, automation, visual-programming]
---

<!-- TK notes:
- Screenshot ideas: lacing right-click menu, Run mode dropdown, Dynamo Player with one graph's inputs, the Document.Current > ModelSpace > Object.ByGeometry chain
- Original note "The IDE / ENU is now stakes, test" folded into #4; adjust if it meant something else
-->

Dynamo has shipped inside Civil 3D since 2020, and I still meet people who opened it once, dragged a few nodes around, and closed it again. Fair enough. It's a different way of thinking about a drawing. Here's what I wish someone had told me before I built my first graph.

## 1. Dynamo has its own space

Geometry in Dynamo lives in **Dynamo's world**, not in your drawing. A `Point.ByCoordinates` node makes a point in Dynamo's memory. Nothing shows up in model space until you push it there with something like `Object.ByGeometry`.

That's a feature. Build and check the geometry in Dynamo first (points, curves, surfaces), and only write it to the drawing once it looks right. You'll make a lot fewer messes in model space.

## 2. Lacing is the whole game

When a node gets two lists, **lacing** decides how they pair up. Right-click a node to set it:

| Lacing | Two lists of 3 and 5 items | Result |
|---|---|---|
| Shortest | pairs items until the short list runs out | 3 results |
| Longest | pairs items, reusing the last one of the short list | 5 results |
| Cross product | every item with every item | 15 results |
| Auto (default) | Dynamo decides; with mismatched lists, acts like shortest | usually 3 results |

Most "why did I get one point instead of fifty?" questions are lacing questions. When a graph surprises you, check the lacing before anything else.

**Lacing, explained with SQL.** Learning SQL joins is what finally made lacing click for me. **Cross product is a `CROSS JOIN`**: every row of one table with every row of the other, no matching at all. That's why it shows up constantly in AEC work. Grids are cross products: every X with every Y, every level with every grid line, every station with every offset.

**Shortest and longest have no real SQL equivalent**, and that's exactly why they're confusing. SQL pairs rows by a key you write down (`ON pipe.structure_id = structure.id`), so row order never matters. Shortest and longest pair items purely by **position in the list**: item 3 goes with item 3 because they're both third, not because anything says they belong together. If the lists line up, great. If they don't, shortest silently drops items and longest silently repeats the last one, and both give you results that look plausible.

So my rule: use cross product when the lists are independent, and when items really belong together, keep them together (as a list of lists, or as one object with properties) instead of trusting two lists to stay in step. And **Auto** (the default) is the sneakiest of the lot: with lists of different lengths it behaves like shortest, and it switches to other behavior when list depths differ. Set lacing on purpose.

## 3. Start small

Don't open Dynamo with "automate the whole project." Start with something you can check by eye: place one point, read one alignment's length, list the layers. Then grow it a node at a time. A graph that runs on one object will run on a thousand. A graph that's never run on one won't.

## 4. Automatic run mode is live, so respect it

In **Automatic** mode, every change re-runs the graph immediately. That's lovely when you're making a few points. It's less lovely when each run rebuilds a corridor or touches every object in a big drawing.

Switch to **Manual** (bottom left of the window) while you're building anything heavy, and hit Run when you're ready. Test in a scratch copy of the drawing until the graph behaves.

## 5. Ship graphs with the Player

You don't have to hand someone the Dynamo editor. **Dynamo Player** runs a saved graph from a simple list, and any input node you've marked **Is Input** shows up as a field to fill in. Mark outputs with **Is Output** and the results show up too.

That's the difference between "a graph I built" and "a tool the team uses."

## 6. The Civil 3D nodes keep growing

Every release adds Civil 3D nodes: corridors, feature lines, pipe networks, property sets and more. A graph that needed a workaround two years ago might be a single node now. Skim the release notes for Dynamo each spring.

## 7. Packages fill the gaps

The package manager is where the community lives. For Civil 3D, **Camber** and **Civil3DToolkit** add hundreds of nodes the box doesn't have yet. Keep them updated along with Dynamo, and note which packages a graph needs, or the person running it will get a canvas full of red nodes.

## 8. A drawing is a pile of blocks

Most graphs that touch the drawing start the same way:

```
Document.Current  →  Document.ModelSpace  →  Object.ByGeometry (block input)
```

Why does creating an object need a *block*? Because in a DWG, **model space is a block**. Technically it's a block table record, the same structure that holds your block definitions. Paper space layouts are blocks too. Once that clicks, a lot of AutoCAD's quirks start to make sense.

## 9. Dynamo isn't really "an Autodesk thing"

Dynamo started as an independent, open-source visual programming project for Revit, and it's still open source on GitHub. Autodesk backed it and built it into Revit, Civil 3D and others, and there's a standalone **Dynamo Sandbox** that runs with no host app at all.

That's why it can feel a little different from the rest of the product, and why the community around it is so strong.

## 10. Pick an odd project

The best way to learn Dynamo is to build something nobody asked for. Pull data from a web API and place it in a drawing. Generate a fun pattern of points. Label every structure with something silly. Odd projects have no deadline, so you'll actually explore, and every trick you learn comes back to the real work.

What do you wish you'd known? I'd love to hear it!
