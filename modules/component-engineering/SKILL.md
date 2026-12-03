---
name: feuix-component-engineering
description: Component architecture, props and variants, composition, state placement and maintainability, in any UI framework. Use when creating or refactoring components.
---

# Component engineering

Follow the codebase's conventions for files, naming, styling and tests before anything below.

## Create a component when
- it repeats with the same meaning, or
- it owns its own behaviour or state, or
- naming it makes the parent readable.

Not for a single use of a styled `div`. Wait for the second or third real use before generalizing. Search for an existing one first, including in the installed library.

## Layers
1. **Primitives**: button, input, dialog. No business knowledge.
2. **Composites**: search field, data table.
3. **Feature components**: know the domain and data.

Lower layers never import higher ones. Data fetching stays in the feature layer or the framework's data mechanism.

## Props
- Enumerate variants: `variant="primary" | "secondary" | "ghost" | "danger"`, `size="sm" | "md" | "lg"`. Several booleans (`primary large red`) allow impossible combinations.
- Pass through native attributes (`type`, `name`, `aria-*`, handlers) and forward the ref where the framework needs it.
- Name events by intent (`onSelect`), booleans positively (`open`, `disabled`).
- Defaults give the common case with no configuration. Buttons default to `type="button"` inside forms unless they submit.
- Allow a class or style hook for layout; keep internals closed.

## Composition over configuration
When a prop list starts describing content (`title`, `titleIcon`, `footerLeftText`), accept children or slots instead. Compound parts (`Tabs`, `Tab`, `TabPanel`) share state without prop drilling.

## State
| State | Where |
|---|---|
| hover, focus | CSS |
| open, draft input | local |
| shared by siblings | nearest common parent |
| shareable or restorable (filters, tab, page) | URL |
| server data | the project's data layer, not copied into local state |
| app-wide (session, theme) | context or store already in use |

- Derive instead of storing; do not sync two copies.
- Offer controlled and uncontrolled forms only when callers need both.
- Model async status as one value (`idle | pending | success | error`), not separate booleans.

## Accessibility and states are part of the component
Native element first. Each interactive component defines default, hover, focus-visible, active, disabled and, where relevant, pending, invalid and selected. Complex widgets (combobox, menu, dialog): use the project's accessible library; see [ARIA patterns](../accessibility/references/aria-patterns.md) before hand-rolling.

## Content resilience
Zero, one and very many items; very long or missing text; missing image. Use stable keys, not array index, for reorderable lists.

## Sizes
Size variants are tuned, not scaled: see [spacing](../visual-design/references/spacing.md).

## Example (framework-neutral)

```html
<button class="btn" data-variant="primary" data-size="md" type="submit">Create invoice</button>
```

```css
.btn { border: 2px solid transparent; border-radius: var(--radius-md); font: inherit; font-weight: 600; cursor: pointer; }
.btn[data-size="sm"] { padding: var(--space-1) var(--space-3); font-size: var(--text-sm); }
.btn[data-size="md"] { padding: var(--space-2) var(--space-4); }
.btn[data-variant="primary"] { background: var(--action); color: var(--action-text); }
.btn[data-variant="secondary"] { background: transparent; border-color: var(--border-control); color: var(--text); }
.btn:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
.btn:disabled { opacity: .55; cursor: not-allowed; }
```

## Done when
Used by a real caller, states covered, tests follow project practice, no unused props.
