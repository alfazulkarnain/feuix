# Example: SaaS dashboard

**Request:** "Use feuix to build a modern SaaS dashboard."

**Tier:** page. **Modules:** data-dense-ui, visual-design, layout-responsive, interaction-patterns (design-system if no tokens exist).

**First move:** "modern SaaS dashboard" does not say what is measured. Read the code for data models. If there are none, ask one question (what decision should this screen support?) or state an assumption and label all numbers as sample data.

**Assumption here:** subscription billing; the user wants to spot revenue problems.

**Decisions**
- Order: failed payments needing action, then MRR, active customers, churn, then recent invoices.
- One primary action: "Create invoice".
- Stats separated by space, not four heavy cards. Value large, label muted.
- Churn up is bad: wording and arrow carry it, color supports.

**Core markup** (tokens from design-system templates)

```html
<main class="dash">
  <header class="bar"><h1>Billing · last 30 days (sample data)</h1><a class="btn" href="/invoices/new">Create invoice</a></header>
  <dl class="stats">
    <div><dt>Monthly recurring revenue</dt><dd>$48,200</dd><dd class="delta">▲ 4.1% vs previous 30 days</dd></div>
    <div><dt>Churn</dt><dd>2.8%</dd><dd class="delta bad">▲ 0.6 pt, worse</dd></div>
  </dl>
  <div class="scroll" role="region" aria-labelledby="inv" tabindex="0">
    <table>
      <caption id="inv">Recent invoices</caption>
      <thead><tr><th scope="col">Customer</th><th scope="col">Status</th><th scope="col" class="num">Amount</th></tr></thead>
      <tbody><tr><td>Northwind<br><small>INV-1042</small></td><td>Payment failed</td><td class="num">$1,200.00</td></tr></tbody>
    </table>
  </div>
</main>
```

```css
.dash { max-width: 72rem; margin: auto; padding: var(--space-4); display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-8); color: var(--text); }
.bar { display: flex; flex-wrap: wrap; gap: var(--space-4); justify-content: space-between; align-items: center; }
.bar h1 { font-size: var(--text-xl); margin: 0; }
.btn { background: var(--action); color: var(--action-text); padding: var(--space-2) var(--space-4); border-radius: var(--radius-md); text-decoration: none; font-weight: 600; }
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(14rem, 100%), 1fr)); gap: var(--space-6); }
.stats dt, .delta, small { color: var(--text-muted); font-size: var(--text-sm); }
.stats dd { margin: 0; }
.stats dt + dd { font-size: var(--text-3xl); font-weight: 700; }
.bad { color: var(--danger); }
.scroll { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
caption, th, td { text-align: start; padding: var(--space-3); }
tr { border-bottom: 1px solid var(--border); }
.num { text-align: end; font-variant-numeric: tabular-nums; }
```

**Still to build:** loading skeleton, empty and error states per panel, filters in the URL.

**Self-review:** one primary action; table scrolls instead of the page; sample data labelled; not yet rendered or screen-reader tested.
