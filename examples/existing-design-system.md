# Example: working inside an existing design system

**Request:** "Use feuix to add a team members page."

**Context found** (hypothetical project): a component library already installed; theme file defining colors and an 8px-based spacing unit; shared `DataTable`, `EmptyState`, `PageHeader`.

**Tier:** page. **Modules:** data-dense-ui, interaction-patterns. design-system only to map what exists.

**Decisions**
- Compose `PageHeader` + `DataTable` + `EmptyState`. No new table or button.
- Spacing through the theme unit, not feuix's default scale.
- Primary action "Invite member" in the header slot, as sibling pages do.
- Name and email combined in one column using the table's cell renderer.
- Remove member: the project's confirm dialog.

**Found a gap:** theme muted text is 3.2:1. Reported to the user with a proposed token value; not changed globally without approval.

**Not done:** no new dependency, no theme or config edits, no restyling of neighbouring pages.
