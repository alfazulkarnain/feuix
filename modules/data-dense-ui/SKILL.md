---
name: feuix-data-dense-ui
description: Dashboards, data tables, charts, KPI cards, filtering, search and information-heavy screens. Use for analytics, admin and monitoring interfaces.
---

# Data-dense UI

## Start from questions
List what the user must decide or notice here. Each element answers one of them; otherwise remove it. Order: needs attention, current status, trend, detail. Do not invent metrics the data does not provide.

## Density
Compact on purpose: tighter steps consistently, still more space between groups than within. Use alignment and headings before boxes. Progressive disclosure for detail (row expand, drawer, detail page).

## KPI cards
- The value is largest; label small and muted; change with sign, arrow or word, and the comparison period.
- "Good" is not always "up": color by meaning (churn down is good), never color only.
- Include unit; format by locale; abbreviate large numbers with the exact value available.
- Distinguish zero, no data and error.
- Three to six; more belongs in a table. They need not each be a heavy card.

## Tables
- Text start-aligned, numbers end-aligned with `tabular-nums`, headers aligned with their column.
- Combine related fields into one column with primary and muted secondary line when they need not sort separately.
- Few borders: row dividers or space.
- Sticky header; sort state shown and in `aria-sort`; pagination or virtualization for large sets, sorted and filtered server-side when data is.
- Row actions visible or in a menu, not hover-only. Bulk selection shows count and actions.
- Small screens: scroll inside a labelled focusable container with a sticky first column, or switch to a list showing key fields.
- Loading skeleton rows; empty and filtered-empty differ.

## Filters and search
Show active filters as removable chips with "clear all"; show result count; keep state in the URL; apply instantly if cheap, else an Apply button; debounce search and ignore stale responses.

## Charts
| Question | Form |
|---|---|
| change over time | line; bars for discrete periods |
| compare categories | sorted bar, horizontal for long names |
| part of whole | stacked bar; pie only with 2-3 parts |
| distribution | histogram, box plot |
| relationship | scatter |
| one number | stat, not a chart |

- Bars start at zero. Label axes and units; direct labels over legends.
- Distinguish series by lightness and marker or dash as well as hue; few series.
- Remove gridlines and effects that do not help; no 3D.
- Provide a text summary or data table, and tooltips reachable by keyboard and touch.
- Use the project's chart library. If a dedicated data-visualization skill is available, use it for chart styling.

## Information architecture
Group by user task, not database table. Page header states scope (date range, filters) and holds the one primary action. Show data freshness. Let each panel load and fail independently.

Related: [states](../interaction-patterns/references/states-and-feedback.md), [hierarchy](../visual-design/SKILL.md).
