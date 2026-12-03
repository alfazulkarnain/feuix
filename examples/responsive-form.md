# Example: responsive form

**Request:** "Use feuix to build a responsive form with proper UX patterns." (shipping address)

**Tier:** component. **Modules:** interaction-patterns, layout-responsive, accessibility.

**Decisions:** one column, 32rem max; city and postcode side by side only when room; autocomplete tokens; native validation first, enhanced with inline messages.

```html
<form class="form" action="/address" method="post">
  <label>Full name <input name="name" autocomplete="name" required></label>
  <label>Street address <input name="street" autocomplete="street-address" required></label>
  <div class="row">
    <label>City <input name="city" autocomplete="address-level2" required></label>
    <label>Postal code <input name="zip" autocomplete="postal-code" required></label>
  </div>
  <label>Delivery notes <span class="hint">(optional)</span> <textarea name="notes" rows="3"></textarea></label>
  <button type="submit">Save address</button>
</form>
```

```css
.form { display: grid; gap: var(--space-6); max-width: 32rem; }
.form label { display: grid; gap: var(--space-1); font-weight: 600; }
.hint { font-weight: 400; color: var(--text-muted); }
.form input, .form textarea { font: inherit; font-weight: 400; width: 100%; box-sizing: border-box; padding: var(--space-2) var(--space-3); border: 1px solid var(--border-control); border-radius: var(--radius-md); }
.row { display: grid; gap: var(--space-4); grid-template-columns: repeat(auto-fit, minmax(min(12rem, 100%), 1fr)); }
.form :focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
.form button { justify-self: start; min-height: 2.75rem; padding: 0 var(--space-6); background: var(--action); color: var(--action-text); border: 0; border-radius: var(--radius-md); font-weight: 600; }
```

**Tailwind variant** of one field:

```html
<label class="grid gap-1 font-semibold">City
  <input name="city" autocomplete="address-level2" required class="w-full rounded-md border border-gray-500 px-3 py-2 font-normal">
</label>
```

**To add with the project's stack:** inline error text with `aria-invalid` and `aria-describedby`; pending state; server validation; success confirmation.

**Self-review:** keyboard native; reflows to one column; error and pending states depend on the submit layer and are not built here.
