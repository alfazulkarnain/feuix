# Example: component review

**Request:** "Use feuix to review the UI/UX quality of this component."

**Tier:** review. **Modules:** ui-review, then accessibility and interaction-patterns for the failures.

**Component**

```html
<div class="card" style="border:1px solid #ccc; box-shadow:0 4px 20px #0003">
  <input placeholder="Email">
  <div class="btn" onclick="subscribe()" style="background:linear-gradient(90deg,#7c3aed,#2563eb)">Submit</div>
  <span style="color:#aaa">We never spam.</span>
</div>
```

**Report**

**Verdict:** keyboard users cannot subscribe; fix before shipping.
**Checked:** static code only.

| # | Severity | Where | Problem and impact | Fix |
|---|---|---|---|---|
| 1 | Blocker | `div.btn` | Not focusable or operable by keyboard | `<button type="submit">` inside a `<form>` |
| 2 | Major | input | Placeholder only; no accessible visible label, no `type`/`autocomplete` | `<label>` plus `type="email" autocomplete="email" required` |
| 3 | Major | hint text | `#aaa` on white is about 2.3:1 | muted token at 4.5:1 or better |
| 4 | Major | behaviour | No pending, success or error feedback in this markup | add states; keep input on failure |
| 5 | Minor | card | Border and heavy shadow both | keep one, or neither |
| 6 | Polish | button | Decorative gradient, generic "Submit" | solid action color, "Subscribe" |

**Keep:** one field, one action; reassurance text is useful.

No code changed: fixes are applied on request.
