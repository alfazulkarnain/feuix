---
name: feuix-design-system
description: Design tokens, scales, palettes, theming and dark mode for user interfaces. Use to adopt a project's existing design system or to establish one where none exists.
---

# Design system

Constrain choices once so they are not remade per element. This module is the only place feuix defines scale values.

## First: is there one already?

Look for: theme or tailwind config, token files (`tokens.*`, `theme.*`), CSS custom properties, Sass variables, a component library dependency and its theme override, a shared `ui/` folder.

- **Exists**: list the scales it defines and use them. Do not add parallel values. A missing token is added in its naming style, with the user's agreement if it changes shared config.
- **Partial or inconsistent**: follow the dominant pattern in new code; report the drift; do not refactor unasked.
- **None**: for a tweak, match neighbouring values. For a page or more, establish the defaults below, as few as the work needs.

## Default scales

Spacing and sizing (px): 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 640, 768

Font size (px, write as rem): 12, 14, 16, 18, 20, 24, 30, 36, 48, 60, 72

Font weight: 400 (body), 500, 600, 700

Line height: 1, 1.25, 1.5, 1.75

Radius (px): one personality, e.g. 4 / 6 / 8 plus full for pills; or all 0

Border width (px): 1, 2, 4

Elevation: 5 levels, see templates

Breakpoints: let content decide; common starting points 640, 768, 1024, 1280

Motion (ms): 100 (press), 200 (most), 300 (large surfaces)

Color: neutrals 8-10 shades, primary and each semantic color 9 shades (100-900). How to pick them: [color](../visual-design/references/color.md).

## Two token layers

1. **Primitive**: `blue-600`, `gray-100`, `space-4`. Raw values, no meaning.
2. **Semantic**: `surface`, `text`, `text-muted`, `border`, `action`, `action-text`, `danger`. Components use only these.

Add component tokens only when one component must diverge from semantics.

Ready-to-adapt code: [token templates](references/token-templates.md).

## Theming and dark mode

- A theme remaps semantic tokens; components do not change.
- Dark is not inverted light: very dark tinted gray rather than black, off-white text, less saturated accents, lighter surfaces for elevation. Check contrast again for every pair.
- Respect `prefers-color-scheme`, allow an explicit override, set `color-scheme`, and avoid a flash of the wrong theme on load.
- Only add dark mode if asked or already present.

## Consistency rules

- One component per job: one button, one input, one dialog.
- Variants are named by role (`primary`, `danger`), not appearance (`blue`).
- Same size names across controls so an input and a button of size `md` have equal height.
- Never introduce a value the second time without asking whether it should be a token.
