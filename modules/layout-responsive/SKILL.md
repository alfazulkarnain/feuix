---
name: feuix-layout-responsive
description: Page layout, grid and flexbox, responsive and mobile-first behaviour. Use when arranging a page or fixing overflow, breakpoints and small-screen problems.
---

# Layout and responsive

## Width follows content
- Give each region the width it needs, not the width available. A form at 400-600px stays that wide on a 1440px screen.
- Use `max-width` and let it shrink only when the viewport forces it. Percentage column spans can make a card wider on a tablet than on a desktop.
- Not everything must match the full-width navigation.
- If a narrow layout feels unbalanced on a wide screen, add a second column (supporting text, summary) instead of stretching.

## Grids are a tool, not a rule
- Fixed-width sidebar, flexible content: `grid-template-columns: 16rem minmax(0, 1fr)`.
- Use percentages only for things that should scale.

## Choosing the mechanism
| Need | Use |
|---|---|
| One row or column, content-sized items, wrapping | flex |
| Rows and columns that align, page regions | grid |
| Card gallery with no breakpoints | `repeat(auto-fill, minmax(min(16rem, 100%), 1fr))` |
| Component that adapts to its slot | container queries |
| Page-level rearrangement | media queries |

Use `gap` for spacing. Add `min-width: 0` (or `minmax(0, 1fr)`) so long content cannot blow out a flex or grid child.

## Mobile first
1. Design at 360px: one column, priority order, primary action reachable.
2. Widen until it looks wrong; add a breakpoint there (in `rem` or the project's names).
3. Check 320px (reflow requirement), 768, 1024, 1440.

Decide per region what happens when narrow: stack, collapse behind a labelled toggle, horizontally scroll inside its own container, or change form (table to list). Do not delete information or actions that mobile users need.

## Sizing across screens
Large things shrink faster than small ones: a 48px desktop headline may be 28px on a phone while body stays 16px. Set them per breakpoint or with bounded `clamp()` that includes a `rem` term so zoom still works.

## Robustness
- Semantic landmarks: `header`, `nav`, `main`, `aside`, `footer`.
- DOM order equals reading order; do not reorder visually with `order` in ways that break focus order.
- No fixed heights on text containers; use `min-height`.
- Full-height: prefer `100dvh` over `100vh` on mobile; respect safe-area insets on fixed bars.
- Test long words, long translations (+30-40%), 200% zoom: `overflow-wrap: anywhere` for user content.
- Images: `max-width: 100%; height: auto`, with intrinsic dimensions.
- Touch: 44px targets are comfortable (24px is the minimum); nothing hover-only. Inputs at 16px or more avoid iOS zoom.
- Sticky headers must not cover the focused element (`scroll-padding-top`).

```css
.page { display: grid; gap: var(--space-6); padding: var(--space-4); }
@media (min-width: 64rem) {
  .page { grid-template-columns: 16rem minmax(0, 1fr); padding: var(--space-8); }
}
```

Spacing decisions: [spacing](../visual-design/references/spacing.md).
