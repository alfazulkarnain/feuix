# feuix

A frontend UI/UX engineering skill for Claude. One entry point; knowledge loads only when needed. Framework-agnostic.

## Use

```text
/feuix build a SaaS billing dashboard
Use feuix to improve the visual hierarchy of this page.
Use feuix to review the UI/UX quality of this component.
Use feuix to build a responsive form with proper UX patterns.
```

You never need to name a module.

## How it works

`SKILL.md` sizes the task (tweak, component, page, review), reads the project's existing design system and components (which take priority), routes to modules, and enforces a short list of non-negotiables.

```text
SKILL.md                 router
modules/
  visual-design/         hierarchy, spacing, type, color, depth, images
  design-system/         scales, tokens, theming (only home of scale values)
  layout-responsive/     layout, breakpoints, mobile-first
  component-engineering/ API, composition, state
  interaction-patterns/  forms, overlays, navigation, feedback states
  accessibility/         WCAG 2.2 AA practice, ARIA patterns
  data-dense-ui/         dashboards, tables, charts, filters
  ui-review/             review passes and report format
references/anti-patterns.md
examples/                five worked scenarios
scripts/validate.py      structure check
```

Only `feuix` is registered as a skill. Module `SKILL.md` files are read by the router as files; their frontmatter lets one be copied out as a standalone skill, after fixing its relative links to sibling modules.

## Install

**All your projects** (Claude Code):

```bash
./install.sh
```

**One project** (commit it to share with a team):

```bash
./install.sh /path/to/project/.claude/skills/feuix
```

`-y` overwrites an existing feuix install without asking. Start a new Claude Code session, then type `/feuix`.

**Manual:** copy `SKILL.md`, `modules/`, `references/`, `examples/`, `scripts/` into a folder named `feuix` under a skills directory.

**claude.ai:** zip that `feuix` folder and upload it in the skills settings.

```bash
./install.sh /tmp/feuix-pkg/feuix && (cd /tmp/feuix-pkg && zip -r feuix.zip feuix)
```

## Maintain

- One topic, one owner. Link instead of copying.
- New module: add `modules/<name>/SKILL.md` with `name: feuix-<name>` and a description, then a row in the router table.
- Keep each `SKILL.md` short; push detail into `references/`.
- Run `python3 scripts/validate.py` (and `--selftest`) before committing. It checks frontmatter, links and orphans.
- Reinstall after editing.

## Sources

Visual design principles draw on *Refactoring UI* by Adam Wathan and Steve Schoger, restated in our own words and extended with WCAG 2.2, responsive and component practice. The book is not included; read it for the illustrated explanations.
