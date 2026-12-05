---
published: true
date: 2026-12-07
title: "Cut and fill labels that say C and F, with Civil 3D expressions"
description: "A volume surface already knows the cut and fill depth everywhere. Expressions turn −2.35 into C 2.35 and make the label pick its own color."
kicker: "Label styles"
tags: [civil-3d, labels, expressions, surfaces]
---

Every grading plan eventually needs to answer the question "how deep is the cut here?" Civil 3D can answer it everywhere on the site, live, but its out-of-the-box answer is nothing more than an spot elevation label like `-2.35`, which can easily get lost in the plans. To make the earthwork readable at a glance I want cut in one color and fill in another, like **C 2.35** in red and **F 1.10** in green. Coupled with a surface analysis style, the earthwork plan can really pop! (aka, communicate engineering design intent in a compelling manner). 

Expressions get you there without a single line of code.

## Step 1: let a volume surface do the subtraction

Make a TIN volume surface with existing ground as the base and finished grade as the comparison (*Create Surface → TIN volume surface*). Its "elevation" at any point is **comparison minus base**, so:

| Volume surface value | Meaning |
|---|---|
| positive | fill (finished grade is above existing) |
| negative | cut (finished grade is below existing) |
| zero | no change |

A spot elevation label placed on that surface already reports cut/fill depth. The rest is cosmetics, but it's the cosmetics that give the plan clarity. To shade the cut and fill areas underneath, give the volume surface an elevation analysis style with ranges set by interval from a datum of zero.

## Step 2: know what expressions can and can't do

Expressions live in the Settings tab under each label type, e.g. *Surface → Label Styles → Spot Elevation → Expressions*. They're small formulas built from the label's own properties (`{Surface Elevation}` here) plus math functions like `ABS`, `ROUND`, `MIN`, `MAX` and `IF`.

Three rules shape everything that follows:

1. **An expression returns a number, never text.** It can't output "C" or "F".
2. **That number can be shown in the label's contents,** like any other property.
3. **That number can also drive numeric style settings,** such as text height or rotation.

So you can't write one component that switches its prefix. Instead I write two components, one for cut and one for fill, and let an expression hide whichever one doesn't apply.

## Step 3: the expressions

Create three expressions under the Spot Elevation label styles:

```
Depth       ABS({Surface Elevation})
CutHeight   IF({Surface Elevation}<0, 0.08/12, 0.0004/12)
FillHeight  IF({Surface Elevation}>0, 0.08/12, 0.0004/12)
```

`Depth` drops the sign. The two height expressions return a real text height when they apply and a microscopic one when they don't, so only one of the two components is ever visible. Set *Format result as* to **Double**.

**Why not zero?** Civil 3D won't take a text height of zero. Its smallest allowed height is 0.0004" (plotted), so that's the "off" value: `0.0004/12` in a feet drawing. I believe that the error message is suppressed when applying 0 as a text height from an expression. Type a zero into the height and you get this:

![Civil 3D validation error: Text Height value 0.0000" out of range, enter a value greater than or equal to 0.0004" and less than or equal to 393.7008"](/assets/posts/cut-fill-labels-with-expressions/text-height-validation.png)

![Civil 3D Edit Expression dialog with IF({Surface Elevation}>0,0.08/12,0.0004/12) and the result formatted as Double](/assets/posts/cut-fill-labels-with-expressions/fill-height-expression.png)
*The fill height expression: 0.08" text when the surface is above zero, the minimum 0.0004" when it isn't.*

> **Mind the units.** When an expression drives text height, the number is read in drawing units, not plotted inches, hence `0.08/12` for 0.08" text in a feet drawing. In a meters drawing, 2.5 mm text is `2.5/1000`. Check it at your plot scale before you roll it into a template.

## Step 4: two components, two colors

In the label style composer:

| Component | Contents | Text height | Color |
|---|---|---|---|
| `Cut` | `C` + `<[Depth]>` (precision 0.01) | expression `CutHeight` | red |
| `Fill` | `F` + `<[Depth]>` (precision 0.01) | expression `FillHeight` | green |

Stack them in the same spot (same anchor, same attachment). Only one is ever big enough to see, so the label looks like it changes its own prefix *and* color. That's the payoff of the two-component trick: color can't be driven by an expression, but it rides along for free.

## Step 5: blanket the site

*Annotate → Add Labels → Surface → Spot Elevations on Grid* on the volume surface gives you a cut/fill grid the field crew can actually read. Pair it with a cut/fill elevation-banding style on the same surface and you've got a heat map underneath the numbers.

![A cut/fill grid on a volume surface: negative depths in red over red-shaded cut areas, positive depths in green over green-shaded fill](/assets/posts/cut-fill-labels-with-expressions/cut-fill-grid.png)
*The finished grid: C in red, F in green, with an elevation analysis style shading the cut and fill underneath.*

## Gotchas

- **Zero is (almost) nothing.** With `<0` on the cut side and `>0` on the fill side, a spot that's exactly zero gets two microscopic labels and no visible one. That's usually what I want. If you'd rather it say `F 0.00`, use `>=0` on the fill side.
- **Rebuilds.** The volume surface rebuilds when either surface changes, and the labels follow. Turn rebuild off on the volume surface if the drawing gets sluggish, and remember to turn it back on.
- **Points can't play.** A point label can show a surface elevation through a reference text component, but expressions can't read reference properties, so this trick is surface-label only.
- **Hidden text still exists.** The zero-height text is still in the label, so it'll snap and select. It's never been a real problem for me, but it's a hack, and I'd rather say so.
- **Scale the label sizes.** Plug `{Surface Elevation}` back into the height expression and the label grows with the depth, so big cuts and fills shout louder than small ones. For example, `IF({Surface Elevation}<0, (0.08 + 0.02*ABS({Surface Elevation}))/12, 0.0004/12)`. Put a `MIN()` around it so a deep cut doesn't take over the sheet. A neat visualization trick.

## Try it

Two surfaces, one volume surface, three expressions and a two-component label style. Build it once in your template and every grading plan after that gets a cut/fill grid for free.
