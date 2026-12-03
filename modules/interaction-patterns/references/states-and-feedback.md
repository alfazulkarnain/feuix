# States and feedback

Design these for every data-dependent region.

| State | Show | Avoid |
|---|---|---|
| Loading (first) | skeleton matching final layout; delay about 200ms to avoid flashes | full-page spinner, layout jump |
| Refreshing | keep old content, subtle indicator | blanking the view |
| Empty, first use | what this is, why empty, one primary action | bare "No data" |
| Empty, filtered | "No results for ..." with clear-filters action | the first-use message |
| Error | what failed, retry, keep user input; scoped to the region | raw stack or code only, silent failure |
| Partial | what loaded, plus notice for what did not | failing the whole page |
| Success | confirm and show the result; next step | modal for routine saves |
| No permission | say so and how to get access | hiding with no explanation when the user expects it |
| Offline | indicate, queue or block with reason | endless spinner |

## Example

```html
<section aria-labelledby="inv-title" aria-busy="false">
  <h2 id="inv-title">Invoices</h2>

  <!-- empty, first use -->
  <div class="empty">
    <p><strong>No invoices yet</strong></p>
    <p>Invoices you send will appear here with their payment status.</p>
    <button type="button">Create invoice</button>
  </div>

  <!-- error: render instead of the list -->
  <div role="alert" hidden>
    <p>We could not load your invoices. Check your connection.</p>
    <button type="button">Try again</button>
  </div>
</section>
```

The buttons need real handlers.

## Announcing changes
Status messages go in a live region that already exists in the DOM (`role="status"`); urgent errors use `role="alert"`. Toasts must not be the only record, and auto-dismiss must not remove anything the user needs to act on.

## Race conditions
Ignore or cancel stale responses (search as you type), debounce about 300ms, and keep the spinner tied to the latest request.
