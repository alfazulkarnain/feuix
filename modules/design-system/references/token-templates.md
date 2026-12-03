# Token templates

Starting points. Replace hues to match the brand, then re-check contrast.

## CSS custom properties

```css
:root {
  color-scheme: light;

  --gray-50: #f9fafb;  --gray-100: #f3f4f6; --gray-200: #e5e7eb;
  --gray-300: #d1d5db; --gray-400: #9ca3af; --gray-500: #6b7280;
  --gray-600: #4b5563; --gray-700: #374151; --gray-800: #1f2937; --gray-900: #111827;

  --blue-100: #dbeafe; --blue-200: #bfdbfe; --blue-300: #93c5fd;
  --blue-400: #60a5fa; --blue-500: #3b82f6; --blue-600: #2563eb;
  --blue-700: #1d4ed8; --blue-800: #1e40af; --blue-900: #1e3a8a;

  --red-100: #fee2e2;   --red-700: #b91c1c;
  --green-100: #dcfce7; --green-800: #166534;
  --amber-100: #fef3c7; --amber-800: #92400e;
  /* fill the remaining shades of each semantic hue as components need them */

  --surface: #ffffff;
  --surface-sunken: var(--gray-50);
  --text: var(--gray-900);
  --text-muted: var(--gray-600);
  --text-subtle: var(--gray-500);
  --border: var(--gray-200);          /* decorative separators */
  --border-control: var(--gray-500);  /* input outlines need 3:1 */
  --action: var(--blue-600);
  --action-hover: var(--blue-700);
  --action-text: #ffffff;
  --focus: var(--blue-600);
  --danger: var(--red-700);

  --space-1: .25rem; --space-2: .5rem; --space-3: .75rem; --space-4: 1rem;
  --space-6: 1.5rem; --space-8: 2rem;  --space-12: 3rem;  --space-16: 4rem;

  --text-xs: .75rem; --text-sm: .875rem; --text-base: 1rem; --text-lg: 1.125rem;
  --text-xl: 1.25rem; --text-2xl: 1.5rem; --text-3xl: 1.875rem; --text-4xl: 2.25rem;

  --radius-sm: 4px; --radius-md: 6px; --radius-lg: 8px;

  --shadow-1: 0 1px 3px rgb(0 0 0 / .12), 0 1px 2px rgb(0 0 0 / .20);
  --shadow-2: 0 3px 6px rgb(0 0 0 / .12), 0 2px 4px rgb(0 0 0 / .10);
  --shadow-3: 0 10px 20px rgb(0 0 0 / .12), 0 3px 6px rgb(0 0 0 / .08);
  --shadow-4: 0 15px 25px rgb(0 0 0 / .12), 0 5px 10px rgb(0 0 0 / .05);
  --shadow-5: 0 20px 40px rgb(0 0 0 / .16);
}

[data-theme="dark"] {
  color-scheme: dark;
  --surface: var(--gray-800);
  --surface-sunken: var(--gray-900);
  --text: var(--gray-50);
  --text-muted: var(--gray-300);
  --text-subtle: var(--gray-400);
  --border: var(--gray-700);
  --border-control: var(--gray-400);
  --action: var(--blue-300);
  --action-hover: var(--blue-200);
  --action-text: var(--gray-900);
  --focus: var(--blue-300);
  --danger: #fca5a5;
}
```

To follow the OS setting as well, repeat the dark block under `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { ... } }`.

## Tailwind

Check the installed major version first. Tailwind already ships spacing, type and shadow scales: use them, and only add the semantic colors.

v4 (CSS):

```css
@theme inline {
  --color-surface: var(--surface);
  --color-text: var(--text);
  --color-muted: var(--text-muted);
  --color-action: var(--action);
}
```

v3 (`tailwind.config.js`):

```js
module.exports = {
  theme: { extend: { colors: {
    surface: 'var(--surface)',
    muted: 'var(--text-muted)',
    action: { DEFAULT: 'var(--action)', text: 'var(--action-text)' },
  } } },
};
```

## Platform-neutral JSON

For native apps or a token build step:

```json
{
  "color": {
    "blue": { "600": { "$type": "color", "$value": "#2563eb" } },
    "action": { "$type": "color", "$value": "{color.blue.600}" }
  },
  "space": { "4": { "$type": "dimension", "$value": "16px" } }
}
```

Newer drafts of the token format use structured color and dimension values; match what the project's tooling expects.
