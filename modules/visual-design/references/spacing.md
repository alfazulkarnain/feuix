# Spacing and sizing

## System
Use a non-linear scale in which neighbouring steps differ by at least about 25% (values in [design-system](../../design-system/SKILL.md)). "Multiples of 4" alone does not help choose between 120 and 125. Small steps matter more at the small end.

## Choosing
1. Start generous, step down until right.
2. Judge in the context of the whole view, not the single element.
3. Guide: inside a control (4-12), between related items (8-16), between groups (24-32), between sections (48 and up). Take the nearest project token.

## Grouping
Space around a group must exceed space within it. Check the usual failures: form label/field pairs, headings in prose, list items whose gap equals their line height, horizontal toolbars and checkbox rows.

Implementation: let the parent own spacing with `gap`; avoid outer margins on reusable components.

## Size independently
Do not tie everything to the font size. A large button gets disproportionately more padding; a small one gets tighter. Headings shrink faster than body text on small screens. A headline defined as `2.5em` will be wrong at some width.

## Density
Dense is right when users compare many items (trading, admin, logs). Make it a decision: reduce padding by one scale step consistently, keep targets at least 24 by 24 CSS px, and keep group spacing larger than item spacing.
