---
name: feuix-interaction-patterns
description: UX patterns for forms, dialogs, drawers, menus, navigation, destructive actions and feedback states. Use when building or fixing anything the user interacts with.
---

# Interaction patterns

## Forms
- Ask only for what is needed. One column; side by side only for tightly related short fields (city and postcode).
- Visible label above each field. Placeholder is an example, not a label. Hint text before the user needs it.
- Field width hints at expected input.
- Mark whichever is rarer, required or optional.
- Correct `type`, `inputmode`, `autocomplete`, `name`. Allow paste and password managers. Accept forgiving formats and normalize.
- Validate on blur or submit, not on first keystroke; once a field is in error, revalidate as they type.
- Error: next to the field, says how to fix, linked with `aria-describedby`, `aria-invalid="true"`. On failed submit focus the first invalid field (long forms: also a summary).
- Keep submit enabled; while sending show pending and block double submission. Never lose entered data on failure.
- Server validates too; client validation is convenience.
- Long flows: sections or steps with progress, back without data loss.

## Choosing the surface
| Need | Surface |
|---|---|
| Decide or confirm before continuing | modal dialog |
| Side task keeping page context, filters, details | drawer / sheet |
| Small non-blocking options near a trigger | popover |
| List of commands | menu |
| Choose a value | native `select`, or combobox if long and searchable |
| Large or linkable content | its own page |

Dialogs: titled, close button, Escape closes, focus moves in and returns, background inert, no stacking. Warn before discarding typed input on backdrop click. Prefer native `<dialog>` with `showModal()` or the project's component.

## Navigation
Show where the user is (`aria-current="page"`). Few top-level items, named in users' words. Back button must work; filters and tabs worth sharing live in the URL. On small screens: bottom bar for a few destinations or a labelled menu button.

## Destructive actions
1. Prefer undo over confirmation.
2. If irreversible, confirm: name the object and consequence; buttons "Delete project" / "Cancel", never "Yes" / "No".
3. Severe cases: type the name to confirm.
4. Initial focus on the safe choice.

## Feedback
- Respond to every action. Under about 1s: pending state on the control. Longer: skeleton or progress. Very long: background with notification.
- Optimistic updates only when failure is rare and reversible; roll back visibly.
- Toasts for low-stakes confirmations; errors that need action stay on screen.

Full state guidance: [states and feedback](references/states-and-feedback.md).

## Microcopy
Verb plus object on buttons. Errors say what happened and what to do, without blame or codes alone. Same word for the same thing everywhere. Keep the project's tone and i18n mechanism.
