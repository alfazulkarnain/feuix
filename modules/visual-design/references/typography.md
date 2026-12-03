# Typography

## Scale
Use a hand-picked scale (values in [design-system](../../design-system/SKILL.md)), not a pure ratio: ratios give fractional pixels and too few sizes for UI. Define sizes in `rem` or `px`. Avoid `em` for font sizes, because nesting produces values outside the scale. A screen usually needs 3-5 sizes.

## Choosing a face
- Safe default: neutral sans or the system stack (`system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`).
- Prefer families with five or more weights.
- For UI text avoid condensed or small x-height faces; headline faces do not work small.
- Use the project's fonts if it has them.

## Line length
45-75 characters for paragraphs: `max-width: 65ch` is a good default. Keep it even when images or tables in the same column are wider.

## Line height
Inversely proportional to size, proportional to line length.

| Text | line-height |
|---|---|
| Large display (36px and up) | 1.0-1.2 |
| Headings | 1.2-1.35 |
| Body, narrow column | 1.5 |
| Body, wide column | up to 1.75-2 |

Use unitless values.

## Alignment
- Left-align (start-align) by default. Center only short, standalone blocks of two or three lines; if one is longer, shorten the copy.
- Right-align (end-align) numbers in tables and use `font-variant-numeric: tabular-nums`.
- Mixed sizes on one line align by baseline (`align-items: baseline`), not center.
- Justified text needs `hyphens: auto`; left-aligned is usually better.
- Use logical properties so right-to-left languages work.

## Letter spacing
Leave it alone, except: tighten large headlines set in a text face (about -0.01 to -0.025em); widen all-caps labels (about 0.05em).

## Links
In prose, links must be visibly links (underline; color alone is not enough). In link-heavy UI, use weight or a darker color, and for ancillary links underline on hover and focus.
