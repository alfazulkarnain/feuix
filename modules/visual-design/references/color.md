# Color

## Format
Think in hue, saturation, lightness. `hsl()` is readable and universal; `oklch()` has perceptually even lightness where the project's browser targets allow it. HSL is not HSB (design tools often show HSB).

## What a UI needs
- **Neutrals**, 8-10 shades. Most of the interface. Start from a very dark gray, not pure black.
- **Primary** (one, maybe two), 5-9 shades: actions, active navigation, selection.
- **Accents / semantic**: danger, warning, success, info, each with several shades, used sparingly.
- **Categorical** colors if charts, tags or calendars need them.

Five-swatch generators are not enough to build an interface.

## Building shades
Define them up front; do not generate with `lighten()`/`darken()` ad hoc.
1. Base (500): a shade that works as a button background.
2. Edges: darkest (900) for text, lightest (100) for tinted backgrounds. Test them together in an alert.
3. Fill 700 and 300, then 800, 600, 400, 200.
4. Adjust by eye in real components; add new shades rarely.

Grays: pick darkest text and lightest background, then fill between.

## Keeping shades alive
- In HSL, raise saturation as lightness moves away from 50%, or light and dark shades look washed out.
- Hues differ in perceived brightness. To lighten without washing out, rotate toward 60, 180 or 300 degrees; to darken, toward 0, 120 or 240. Stay within 20-30 degrees. Yellows darkened toward orange stay rich instead of turning brown.

## Gray temperature
Tint neutrals slightly blue for cool, yellow/orange for warm. Keep the tint consistent across all shades, raising saturation at the ends.

## Contrast
- Text below 24px (or below about 18.66px bold): at least 4.5:1. Larger: 3:1.
- Interface boundaries, icons and focus indicators that carry meaning: 3:1.
- If white on color needs a color so dark that it shouts, flip it: dark colored text on a light tint.
- Secondary text on a dark colored panel: rotate toward a brighter hue (cyan, magenta, yellow) instead of drifting to white.
- Measure; do not judge by eye.

## On colored backgrounds
Never gray or semi-transparent white. Pick a color with the background's hue and tune saturation and lightness.

## Not color alone
Pair state with icon, text, shape or position. In charts, vary lightness as well as hue, and label directly.
