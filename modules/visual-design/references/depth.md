# Depth

## One light source, from above
- **Raised**: top edge slightly lighter (inset highlight picked by hand from the surface hue, not translucent white), small tight shadow below.
- **Inset** (inputs, wells): small inner shadow at the top, slightly lighter bottom edge.
- Stop early; photorealism is noise.

## Elevation
Decide where the element sits on the z-axis, then take that shadow. Five levels are enough (values in [design-system](../../design-system/SKILL.md)):

| Level | Use |
|---|---|
| 1 | buttons, inputs |
| 2 | cards |
| 3 | dropdowns, popovers |
| 4 | sticky panels, drawers |
| 5 | modals |

## Two-part shadows
One large soft shadow with vertical offset (direct light) plus one tight darker one (blocked ambient light). The tight one fades as elevation rises.

## Shadows as feedback
Raise an item while dragging; lower or remove the shadow while a button is pressed.

## Flat depth
Lighter than the background reads raised, darker reads inset. A short solid offset shadow with no blur also works.

## Layers
Overlap across a background boundary, or make an element taller than its parent. Give overlapping images a ring in the background color so they do not clash.

## Dark themes
Shadows barely show: express elevation with progressively lighter surfaces.

In forced-colors mode shadows disappear; keep a transparent border on floating surfaces so edges survive.
