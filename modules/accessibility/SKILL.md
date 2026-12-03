---
name: feuix-accessibility
description: Accessibility for web and app interfaces - semantics, keyboard, focus, ARIA, contrast and motion, aligned with WCAG 2.2 AA. Use when building interactive UI or checking accessibility.
---

# Accessibility

## Quick checklist (always applies)
- [ ] Native elements: `button` for actions, `a href` for navigation, real inputs, headings, lists, tables.
- [ ] Everything works with keyboard alone, in a sensible order.
- [ ] Focus is visible (`:focus-visible`); never `outline: none` without a replacement.
- [ ] Every control has an accessible name; icon-only buttons have `aria-label`.
- [ ] Inputs have associated labels; errors are linked and announced.
- [ ] Text contrast 4.5:1 (3:1 large); meaningful non-text 3:1.
- [ ] Information never by color alone.
- [ ] Images have `alt` (empty if decorative).
- [ ] Page has `lang`, a title and one `main`.
- [ ] Targets at least 24 by 24 CSS px.

## Semantics
Pick the element for meaning, style for looks. Headings form an outline without skipping for style. One `main`; label repeated landmarks. Add a skip link when there is long navigation. Data tables use `th scope` and a caption or label.

## Keyboard
Tab moves between controls; arrows move within composite widgets (menu, tabs, radio group, grid); Enter and Space activate; Escape closes overlays. No positive `tabindex`. `tabindex="-1"` for programmatic focus. No keyboard traps.

## Focus management
- Dialog: focus in on open, contained, returned to trigger on close.
- Removed item: move focus to a neighbour or the list heading.
- Client-side route change: update title and move focus to the new heading or main.
- Focus must not be hidden behind sticky elements.

## ARIA
No ARIA is better than wrong ARIA. Use it for state native HTML cannot express (`aria-expanded`, `aria-current`, `aria-invalid`, `aria-busy`, live regions). A role promises keyboard behaviour you then must provide. Widget recipes: [ARIA patterns](references/aria-patterns.md).

## Perception
- Zoom to 200% and reflow at 320px width without loss.
- Honour `prefers-reduced-motion`; nothing flashes more than three times a second; moving content can be paused.
- Check forced-colors mode when styling custom controls.

## Input and cognition (WCAG 2.2)
Dragging has a click alternative; do not make users re-enter information already given in the same process; authentication allows paste and password managers; help is in a consistent place.

## Native platforms
Same intent with platform APIs: labels, roles, dynamic text size, screen reader order.

## Verifying
Automated tools (axe, Lighthouse) find only part of the problems. Also tab through the flow and, where possible, use a screen reader. State which of these you actually did; never claim compliance you did not test.
