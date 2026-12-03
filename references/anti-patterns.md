# Anti-patterns

What makes a UI look generated or unfinished. Each: how to spot it, why it hurts, what to do instead.

## Decoration

| Spot | Why it hurts | Instead |
|---|---|---|
| Purple-to-blue (or any multi-hue) gradient on hero, buttons, headline text | Signals "no decision made"; competes with content; breaks contrast | Flat brand color. If a gradient is justified, one per view, hues within about 30 degrees |
| Glow, blur, glassmorphism by default | Low contrast, costly to render, no information | Solid surfaces; elevation only for things that float |
| Card around everything, cards inside cards | Boxes stop grouping when all is boxed; wastes width | Group with space and headings; card only for a self-contained, repeatable or clickable object |
| Border and shadow and tinted background on the same element | Three separators doing one job | Pick one |
| Emoji as feature icons or bullets | Inconsistent across platforms, reads as placeholder | The project's icon set, or no icon |
| Icon in a pastel circle above every heading | Template look | Icons only where they speed recognition |

## Hierarchy and type

| Spot | Why it hurts | Instead |
|---|---|---|
| Many bold, large or colored things at once | Nothing is primary | Rank content; de-emphasize the rest |
| Only size separates levels | Giant titles, unreadably small meta text | Weight and color first |
| `Label: value` list for everything | Flat, spreadsheet feel | Let format and context label; combine ("3 bedrooms"); mute labels |
| Gray text on a colored background | Muddy, looks disabled | Same hue as background, adjusted lightness and saturation, contrast checked |
| Long paragraphs centered | Ragged starting edge, slow reading | Left-align past two or three lines |
| Paragraphs spanning a wide screen | Eye loses the line | 45-75 characters |

## Layout and spacing

| Spot | Why it hurts | Instead |
|---|---|---|
| Values like 13px, 17px, 22px | Visible inconsistency | Scale values only |
| Same gap inside a group and between groups | Reader cannot tell what belongs together | More space around a group than within it |
| Everything centered in one column of equal sections | Generic landing page | Let content decide alignment and asymmetry |
| Three identical feature columns by reflex | Template look, forces filler text | As many items as there are real things, in a form that fits them |
| Stretched to full width because space exists | Long scan distances | `max-width` per content |
| Desktop-only: fixed widths, hover-only actions, tables overflowing the page | Broken on phones and touch | Design narrow first; scroll the table, not the page |

## Color

| Spot | Why it hurts | Instead |
|---|---|---|
| Several saturated colors with no meaning | Color stops signalling | Neutrals for most, primary for action, semantic colors for state |
| Red and green as the only difference | Invisible to many users | Add icon, text or shape |
| Every button solid primary | No priority | One primary; the rest outline, soft or link style |

## Behaviour

| Spot | Why it hurts | Instead |
|---|---|---|
| Buttons or links that do nothing | Destroys trust | Wire it or remove it |
| Only the happy path | Blank or broken screens in real use | Loading, empty, error, long and zero content |
| Spinner for the whole page on every action | Layout jumps, lost context | Local pending state or skeleton shaped like the content |
| Placeholder as the only label | Disappears while typing; fails accessibility | Visible label |
| Disabled submit with no explanation | User cannot find out what is wrong | Let them submit and show errors |
| `div` with a click handler | No keyboard or screen reader support | `button` or `a` |
| Animation on everything | Slows work, can cause discomfort | Motion that explains a change; honour reduced motion |

## Content

| Spot | Instead |
|---|---|
| "Unlock the power of...", "Seamless", "Supercharge" | Say what it does |
| Invented stats, logos, testimonials | Leave out or mark clearly as sample data |
| "Submit", "OK", "Click here" | Name the action: "Create invoice" |
