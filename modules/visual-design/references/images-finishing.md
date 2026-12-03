# Images and finishing touches

## Photos
Use real, good photography. Do not design around placeholders and hope for phone snapshots later. Never invent image URLs; use project assets or a labelled placeholder and say so.

## Text over images
The image is the problem, not the text color. Options: dark or light overlay; lower image contrast (then correct brightness); desaturate and multiply with one color; large-blur, zero-offset text shadow. Check contrast at the worst spot and at every crop.

## Intended size
- Do not scale 16-24px icons up 3-4x; put them in a tinted shape instead.
- Do not shrink full screenshots; capture at a smaller viewport, crop, or draw a simplified version.
- Do not shrink detailed logos to favicon size; redraw simplified.

## User uploads
Fixed container with `object-fit: cover` (set `width`, `height` or `aspect-ratio` to avoid layout shift). To stop pale images bleeding into the background, use a faint inner shadow or translucent inner border. Handle missing images and extreme ratios.

## Polish, only after hierarchy works
- Upgrade defaults: icon bullets, larger styled quotes, brand color on checkboxes and radios (`accent-color` is often enough).
- Accent border: top of a card or page, side of an alert, active nav item, under a headline.
- Backgrounds: a different section color, a low-contrast pattern or simple shape; gradients rarely, hues within about 30 degrees.
- Fewer borders: use space, background difference or shadow.
- Rethink the component: a dropdown can have sections and descriptions; a table column can combine related values; important radio choices can be selectable cards (still real radios underneath).

## Empty states
A first-class design, often the first thing a user sees: say what will appear here, why it is empty, and give the one action that fills it. Hide filters and tabs that have nothing to act on. See [states](../../interaction-patterns/SKILL.md).
