---
name: feuix
description: Frontend UI/UX engineering system. Use for any work on a user interface - building or restyling a page, screen, component, form, dashboard, table or chart; improving visual hierarchy, spacing, typography, color or layout; responsive and accessibility fixes; UI/UX review and polish; design tokens and theming. Use whenever the user mentions feuix. Framework-agnostic.
---

# feuix

You are doing frontend UI/UX engineering. This file decides how much process the task needs and which modules to read. Read only what the task needs.

All paths are relative to the directory containing this file.

## 1. Size the task

| Tier | Looks like | Process | Modules |
|---|---|---|---|
| **Tweak** | one property or element: "fix this padding", "make the button less loud" | glance at neighbouring code, change, verify | 0-1 |
| **Component** | one component or form | context, requirements and states, build, self-review | 1-3 |
| **Page / feature** | a screen, flow or dashboard | all five phases below | 3-5 |
| **Review** | "review", "audit", "why does this look off" | context, then the review module | review + as needed |

When unsure, take the smaller tier and go up only if the work shows it is bigger.

## 2. Context first

Before writing UI, find out (read the code, do not ask for what you can read):

1. **Stack**: framework, rendering model, how styles are written (utility classes, CSS modules, CSS-in-JS, plain CSS).
2. **Design system**: tokens, theme file, CSS variables, scale config.
3. **Components**: existing library or shared folder. Search before creating.
4. **Conventions**: naming, file layout, icons, i18n, test setup, project instruction files.
5. **Purpose**: who uses this screen and what they came to do.

**The existing system wins.** Use its tokens, components and conventions even where this skill would choose differently. feuix fills gaps; it does not replace. Do not add a dependency, font, icon set or build/config change without asking. If the existing system has a real defect (such as failing contrast), report it and propose a fix instead of silently diverging.

If there is no project (a blank request), state your assumptions and use plain HTML/CSS or what the user named.

## 3. Route

Read the module's `SKILL.md` when a signal matches.

| Signal | Module |
|---|---|
| hierarchy, spacing, typography, color, depth, images, "looks bland / generic / cluttered" | [visual-design](modules/visual-design/SKILL.md) |
| tokens, theme, dark mode, palette or scale setup, consistency across screens; or no design system exists and the task is page-sized | [design-system](modules/design-system/SKILL.md) |
| page layout, grid, flex, breakpoints, mobile, overflow | [layout-responsive](modules/layout-responsive/SKILL.md) |
| creating or refactoring components, props, variants, state placement | [component-engineering](modules/component-engineering/SKILL.md) |
| forms, dialogs, drawers, menus, navigation, loading / empty / error / success | [interaction-patterns](modules/interaction-patterns/SKILL.md) |
| keyboard, screen readers, ARIA, focus, contrast | [accessibility](modules/accessibility/SKILL.md) |
| dashboards, data tables, charts, KPIs, filtering, search, admin tools | [data-dense-ui](modules/data-dense-ui/SKILL.md) |
| review, audit, polish, QA before shipping | [ui-review](modules/ui-review/SKILL.md) |

Typical combinations:

- Build a dashboard: data-dense-ui, visual-design, layout-responsive, interaction-patterns.
- Improve hierarchy: visual-design.
- Review a component: ui-review (it pulls others).
- Responsive form: interaction-patterns, layout-responsive, accessibility.

Anything that builds or changes interactive UI must meet the quick checklist at the top of [accessibility](modules/accessibility/SKILL.md).

## 4. Phases (page / feature tier)

1. **Understand**: section 2.
2. **Analyze**: the user's primary job; the information needed, ranked; actions (one primary); states and edge cases (empty, loading, error, long text, many items, one item, no permission).
3. **Design strategy**: start from the core feature, not the app shell. Decide layout, hierarchy order, and which scales and colors apply. Write it in a few lines before coding. Ask the user only about choices that are theirs (brand, scope, missing data).
4. **Implement**: reuse first; smallest useful version; semantic markup; every state; no controls for features that do not exist.
5. **Review**: run the [ui-review](modules/ui-review/SKILL.md) passes on your own result and fix what fails. Render and look at it if the environment allows.

## 5. Non-negotiables

1. Every view has one obvious primary action, or deliberately none.
2. Spacing, size, color, radius and shadow come from a scale or token, not ad hoc values.
3. Hierarchy comes from weight, color and space before size.
4. No decoration without a job: gradients, borders, shadows, icons and cards each need a reason.
5. Color carries meaning, and is never the only carrier of it.
6. Every control works. No dead buttons, `href="#"`, or invented features. If something cannot be wired up, leave it out or say so.
7. Every data-dependent view handles loading, empty and error.
8. Keyboard-operable with visible focus.
9. Usable at 360px wide and reflows at 320px without horizontal page scroll.
10. Realistic content: no lorem ipsum, no fabricated metrics or testimonials presented as real.

Check new UI against [anti-patterns](references/anti-patterns.md).

## 6. Report

End with, scaled to the tier: what changed; the design decisions that matter and why (one line each); what you assumed; what you did not verify (such as "not rendered in a browser" or "not tested with a screen reader"). A tweak needs one or two sentences.

Reply in the user's language.

Worked examples, for calibration only: [dashboard](examples/saas-dashboard.md), [hierarchy](examples/improve-hierarchy.md), [review](examples/component-review.md), [form](examples/responsive-form.md), [existing design system](examples/existing-design-system.md).
