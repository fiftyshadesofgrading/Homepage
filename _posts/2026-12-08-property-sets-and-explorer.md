---
published: true
date: 2026-12-08
title: "Property Sets: when even more data is required"
description: "Civil 3D objects know their geometry, not who owns them. Property sets put asset data on the object, and Project Explorer gets it back out."
kicker: "Civil 3D data"
tags: [civil-3d, data, property-sets, project-explorer]
---

A Civil 3D structure knows its rim elevation, its sump depth and which pipes connect to it. It has no idea who owns it, what year it went in, or what the owner's asset ID is going to be. Somebody always asks for that stuff, usually at the end of the project, usually in a spreadsheet. Property sets are where it belongs instead: right on the object, in the model, where it can't drift away from the geometry.

## Where did Property Set Definitions come from?

Property sets aren't a Civil 3D invention. They came over from the architecture side, Architectural Desktop and then AutoCAD Architecture, where they're the engine behind door and window schedules. There, property set definitions feed schedule tables, drive "smart" tags, and can even override how objects display.

Civil 3D is built on the same AEC foundation, so it inherited the whole system: same Style Manager, same commands. Anyone who learned property sets in AutoCAD Architecture will feel right at home. Anyone who only ever used Civil 3D has probably scrolled right past the **Extended Data** tab on the Properties palette and never clicked it. And I feel for the poor user who thinks the `STYLEMANAGER` command will help define feature styles (it doesn't).

Some vocabulary first:

- A **property set definition** is the template: a named group of properties and the object types they apply to.
- A **property set** is that template attached to an actual object, holding that object's values.
- **Manual properties** are typed in by a person, and the value is saved with the object.
- **Automatic properties** come from the object itself, like a 3D solid's volume.
- **Formula properties** calculate a value from other properties. One catch: they're written in VBScript and reach into Civil 3D objects through the COM API, which is tied to a specific Civil 3D version. A formula that works this year may need editing after an upgrade, so keep formulas simple and write down what they do.

## How they're used in Civil 3D

**Define one.** Go to **Manage tab → Property Set Data panel → Define Property Sets**. That opens the Style Manager. Right-click **Property Set Definitions → New**, then:

1. On the **Applies To** tab, pick the object types. Be stingy here. Autodesk recommends narrowing the list to keep performance up. The list is long, so type in the filter box at the top instead of scrolling.
2. On the **Definition** tab, add your properties.

Here's mine, a **Structure Data** definition for storm structures. It applies to one object type: Structure.

![Style Manager, Applies To tab: the Structure Data property set definition filtered to "Structure" with only the Structure box checked](/assets/posts/property-sets-and-explorer/applies-to.png)

It has four manual properties: Owner and Material as text, Year_Install as an integer with a default of 2000, and Asset_ID as text with a default of `XXX-XXXX-XXXXX`. That default is a format hint, so whoever fills it in can see what an ID is supposed to look like.

![Style Manager, Definition tab: Owner, Material, Year_Install and Asset_ID properties with their types and defaults](/assets/posts/property-sets-and-explorer/definition.png)

Keep property names free of spaces (hence `Year_Install`). The description column is what people read, so put the friendly name there.

For fields people tend to type five different ways ("RCP", "R.C.P.", "Reinforced Concrete"), use a **List Definition** and give the manual property a pick list. Your future self, filtering a spreadsheet, will thank you.

Build your definitions once and save them in your template, the same as your styles. To move them between open drawings, copy and paste them in the Style Manager tree.

**Attach it.** Select the objects, open the Properties palette, go to the **Extended Data** tab and click **Add Property Sets**. If the button is greyed out, either no definition applies to what you selected or it's already attached. To skip the clicking, set `AECPSDAUTOATTACH` to on. Civil 3D then attaches matching definitions to new objects as they're created, and to existing objects whenever you create or change a definition. It's saved per drawing and off in the stock templates, so turn it on in yours.

It works on a whole selection too. I selected all 51 structures in the drawing and attached Structure Data to every one of them in a single click.

![Properties palette, Extended Data tab on a structure: the Structure Data property set with Asset_ID 123-4567-10101, Material Precast Concrete, Owner Aquaman, Year_Install 2017](/assets/posts/property-sets-and-explorer/extended-data.png)

Yes, the owner is Aquaman. It's a storm structure. He has jurisdiction.

**Label with it.** The Text Component Editor in the label composer has a Property Sets tab, so a pipe label can show "Owner: City" straight from the property set. The data and the annotation can't disagree, because they're the same data.

**Send it downstream.** Property set data travels with your objects when you export to IFC or Navisworks. That's the difference between a coordination model and a coordination model the owner can actually use.

## What can you do with Property Set Data

Getting data into the model is the easy part. Getting it back out, reviewed and in someone else's hands, is where it pays off.

**Project Explorer (one drawing).** Run `ProjectExplorer` or find it on the Add-ins tab. Since 2023.2, Project Explorer reads property sets on alignments, profiles, corridors and more. You can filter by property name or value, edit values in place, and send them out in reports, AutoCAD tables or Excel. The trick is **Object Sets**: save a selection once and you can export it again after every design change without rebuilding the report.

![Project Explorer on a storm network: the Structures tab listing 51 structures, and the Network Part Property Sets pane below showing Structure Data for the selected structure with Asset_ID, Material, Owner and Year_Install](/assets/posts/property-sets-and-explorer/project-explorer.png)

Pick a structure in the list and its property sets show up in the pane underneath, values and all. That's where you edit them, too, without hunting for the object in the drawing.

**Standardized Data Tool (many drawings).** A real project isn't one drawing. The Standardized Data Tool for Civil 3D pulls property set data from many drawings into one Excel file, and it can push your edits from that Excel file back into the drawings. It's free for licensed Civil 3D users and installs through Autodesk Access. This is the one for "send the asset spreadsheet to the client, let them fill in the blanks, and push their answers back in the model." One caveat: its last update listed on Autodesk's version history is from April 2024, so check that it supports your Civil 3D version before you build a workflow around it.

**Code and Dynamo.** If you're scripting, the .NET API for property data lives in `AecPropDataMgd.dll` in the `ACA` folder of the install. It's a sixth reference on top of the usual five Civil 3D assemblies. Dynamo for Civil 3D can read and write property sets too, which is often the faster route for a one-off mapping job.

## Closing thoughts on data in the model

For years, deliverables were plan sheets, and anything that didn't fit on a sheet lived in a spreadsheet next to the drawings. That's how you end up with an asset list that says 42 structures when the model has 44. Owners want the data now, not just the drawings, and the only way to keep the two in step is to store the data on the objects.

Property sets aren't glamorous. The dialogs are straight out of 2005, and the formula editor wants VBScript. But they're already in Civil 3D, already part of your template if you put them there, and already in every IFC and Navisworks export. Start with one definition on one object type that someone actually asks about, and fill it in as you design rather than at the end. The spreadsheet at the end of the job becomes an export instead of a week of typing.
