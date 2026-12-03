# ARIA patterns

Prefer the project's accessible component library. These are the contracts to verify.

## Dialog
```html
<dialog id="del" aria-labelledby="del-t">
  <h2 id="del-t">Delete project "Atlas"?</h2>
  <p>This cannot be undone.</p>
  <form method="dialog">
    <button value="cancel" autofocus>Cancel</button>
    <button value="delete">Delete project</button>
  </form>
</dialog>
```
Open with `showModal()`: gives inert background and Escape. Read `returnValue` on `close`; check the trigger regains focus.

## Disclosure (nav menus, accordions)
`button aria-expanded="false" aria-controls="id"` toggling content. Use this for site navigation; do not use `role="menu"` for links.

## Menu (application commands)
Trigger `aria-haspopup="menu"` and `aria-expanded`; container `role="menu"`, items `role="menuitem"`. Open focuses first item; Up/Down move, Home/End jump, Escape closes and returns focus, Tab closes.

## Tabs
`role="tablist"` with `role="tab"` (`aria-selected`, `aria-controls`) and `role="tabpanel"` (`aria-labelledby`). Only the selected tab is in tab order; Left/Right move.

## Combobox
Input `role="combobox"` with `aria-expanded`, `aria-controls`, `aria-activedescendant`; popup `role="listbox"` with `role="option"`. Focus stays in input; Up/Down change the active option, Enter selects, Escape closes. Announce result count. Hand-rolling is error-prone: use a library.

## Field errors
```html
<label for="email">Email</label>
<input id="email" type="email" autocomplete="email" aria-invalid="true" aria-describedby="email-err">
<p id="email-err">Enter an email like name@example.com</p>
```

## Live regions
`<div role="status"></div>` present at load, then set its text. `role="alert"` only for urgent messages.

## Visually hidden
```css
.sr-only { position: absolute; width: 1px; height: 1px; margin: -1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
```

## Reduced motion
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```
