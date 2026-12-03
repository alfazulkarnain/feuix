---
name: feuix-visual-design
description: Visual hierarchy, spacing, typography, color, depth and finishing decisions for user interfaces. Use when a UI needs to be designed or looks flat, cluttered, bland or generic.
---

# Visual design

Rules for making design decisions deliberately. Scale values themselves live in [design-system](../design-system/SKILL.md); use the project's scales if it has them.

## Process

- **Start with a feature, not the shell.** Design the thing the user came to do (the search form, the invoice list). Navigation and chrome are easier to decide once a few features exist.
- **Structure before style.** Get hierarchy working in grayscale (size, weight, space, contrast), then add color. Color added to a weak hierarchy hides the weakness.
- **Smallest useful version.** Do not draw affordances for features that will not be built.
- **Decide by elimination.** Pick a likely value from the scale, compare it with the one below and above, keep the winner.

## Personality

Choose once and apply everywhere:

| Lever | Serious / formal | Neutral | Friendly / playful |
|---|---|---|---|
| Typeface | serif or tight sans | plain sans, system stack | rounded sans |
| Primary color | navy, deep green, gold accents | blue | pink, orange, violet |
| Radius | none | small | large |
| Copy | formal, precise | plain | casual, warm |

Never mix square and rounded corners. If the user has no preference, look at what their audience already uses and choose neutral.

## Hierarchy

The single biggest quality lever. First rank the content: primary, secondary, tertiary. Then:

1. **Use weight and color before size.** Size alone produces huge titles and tiny meta text. Typically two weights (400/500 for body, 600/700 for emphasis; avoid under 400 in UI) and three text colors (strong, muted, subtle). All three must still pass contrast.
2. **Emphasize by de-emphasizing.** If the active item does not stand out, soften the inactive ones. If a sidebar competes with content, remove its background.
3. **Labels are a last resort** when presenting data. Format identifies emails, prices, phone numbers; context identifies a job title under a name; wording absorbs the label ("12 left in stock"). When a label is needed, make it smaller or muted. Exception: spec-sheet pages where users scan for the label.
4. **Visual level is not heading level.** Choose `h1`-`h6` for document structure and style them for the job; section titles often behave like small labels.
5. **Balance weight and contrast.** Heavy things (solid icons) next to text get a softer color. Thin faint things (a pale 1px border) get thicker, not darker.
6. **Actions form a pyramid.** Primary: solid, high contrast, one per view. Secondary: outline or soft fill. Tertiary: link style.
7. **Destructive is not automatically big and red.** Where it is not the main action, keep it quiet, then confirm in a dialog where the destructive button is primary and red.

Test: blur or squint at the view. The thing that survives should be the thing that matters most.

## Space and grouping

- Start with too much space and remove it. Dense layouts are valid when chosen on purpose (see data-dense-ui).
- More space around a group than inside it: label to field is tighter than field to next label; space above a heading is larger than below.
- Prefer space, then background difference, then shadow, then border to separate things.

Detail: [spacing](references/spacing.md).

## Read when needed

| Topic | Reference |
|---|---|
| Type scale, fonts, line length and height, alignment, letter spacing | [typography](references/typography.md) |
| Building palettes, shades, grays, contrast | [color](references/color.md) |
| Grouping, sizing, density | [spacing](references/spacing.md) |
| Light, shadows, elevation, layering | [depth](references/depth.md) |
| Photos, icons, user uploads, empty states, polish | [images and finishing](references/images-finishing.md) |

Final check against [anti-patterns](../../references/anti-patterns.md).
