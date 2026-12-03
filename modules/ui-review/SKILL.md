---
name: feuix-ui-review
description: Structured UI/UX quality review and final polish - hierarchy, consistency, states, responsiveness, accessibility and anti-patterns, with prioritized fixes. Use to review or QA an interface.
---

# UI review

## Prepare
1. Know the screen's purpose and user. Check the project's design system: deviations from it are findings; your taste is not.
2. Render and look (dev server, browser tool, screenshot) at 360px and desktop. If you cannot, review the code and say the review is static.

## Passes, in order
Order matters: fixing hierarchy often removes later findings.

1. **Purpose**: is the primary task obvious in five seconds?
2. **Hierarchy**: squint test; one primary action.
3. **Layout and spacing**: scale values, grouping, alignment.
4. **Type**: sizes, weights, line length.
5. **Color and depth**: meaning, contrast, needless borders and shadows.
6. **States and interaction**: loading, empty, error, success, disabled; every control works.
7. **Responsive**: 320, 360, 768, 1440; long content.
8. **Accessibility**: keyboard, focus, names, contrast.
9. **Code**: reuse, tokens instead of literals, component API.
10. **Anti-patterns**: [catalog](../../references/anti-patterns.md).

Items per pass: [checklist](references/checklist.md). For depth on a failing area, read its module: [visual](../visual-design/SKILL.md), [layout](../layout-responsive/SKILL.md), [components](../component-engineering/SKILL.md), [interaction](../interaction-patterns/SKILL.md), [accessibility](../accessibility/SKILL.md), [data](../data-dense-ui/SKILL.md), [system](../design-system/SKILL.md).

## Report

```markdown
**Verdict:** one sentence.
**Checked:** rendered at which widths / static code only.

| # | Severity | Where | Problem and impact | Fix |
|---|---|---|---|---|
| 1 | Blocker | file:line | ... | concrete change |

**Keep:** what works.
```

Severity: **Blocker** (task impossible, data loss, keyboard or screen reader users shut out), **Major** (confusing, broken on some screens, fails contrast), **Minor** (inconsistency), **Polish**.

Rules: every finding is specific and has a concrete fix; verified facts separate from judgement calls; no padding with minor items; group repeats.

## Fixing
A review request means report only; apply fixes when asked. When reviewing your own work in a build task, fix as you go, then re-check.
