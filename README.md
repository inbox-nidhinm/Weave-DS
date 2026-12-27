# Weave Design System

The colours, type, sizes and components for desktop software: calm, warm and dense enough to work in all day, in light and in dark.

![A dialog over a page, in light and in dark](components/dialog/dialog-in-place.png)

## What is here

| Folder | What it holds |
| --- | --- |
| [`components/`](components/README.md) | One folder for each component: what it is for, its options, how it behaves, every value, and pictures |
| [`dependencies/`](dependencies/README.md) | Which components are built from which, as a picture and as links: what a change reaches |
| [`tokens/`](tokens/README.md) | Every colour, size, letter size, shadow and timing, by name |
| [`icons/`](icons/README.md) | The icons, as SVG |
| [`cursors/`](cursors/README.md) | The pointers, as SVG, with where each one presses |
| [`fonts/`](fonts/README.md) | The faces, with their licences |
| [`tools/`](tools/build.py) | The one script that checks everything and writes the pages |

The version is in [`VERSION`](VERSION), and [what changed in each](CHANGELOG.md) is beside it.

## How to use it

**To read it**, start with [the components](components/README.md). Every page stands alone, and its pictures are beside it.

**To build with it on the web**, copy `tokens/` and `fonts/` side by side and add `tokens/tokens.css` to the page. Then use the names:

```css
.button {
  height: var(--size-button-m);
  border-radius: var(--radius-pill);
  background: var(--fill-primary);
  color: var(--ink-primary-inverse);
  font: var(--text-label-m-strong);
}
```

It follows the device’s light or dark. To hold one, set `data-theme="light"` or `data-theme="dark"` on the page or on any part of it.

**To build with it anywhere else**, read the `.tokens.json` files, which follow the Design Tokens Community Group’s format, and the `.json` file beside each component, which holds the same values as its page.

## The rules

- Every colour has a value for light and one for dark. A part is not done until it is right in both.
- No part writes a bare colour: it names a token. Sizes, gaps and corners do the same, but for a few small ones given as plain numbers.
- Colour means something: olive is what is chosen or matters most, red is what cannot be undone or has failed. Everything else is grey.
- One Primary button in a view.
- Ordinary lines are half a point, never one. The one-point line is for focus and errors.
- A solid part that sits close to an edge has the same room on each side it hugs, and its corners there follow the edge’s: the outer corner less the room between. When the edge only shows on hover, the corners ease to it.
- The keyboard’s place always shows, as a ring or a line in `border/focus`.
- A part says what it is with an icon, one or two letters or a word. Anything longer goes in a tooltip.
- Nothing explains itself in small print on the screen. States are shown.

## Changing it

The JSON files are the source, and the pages are made from them:

```bash
python3 tools/build.py
```

It needs Python 3 and nothing else. It writes the pages and `tokens.css`, and stops with a list if anything is out of step: a token that does not exist, a picture that is missing, an option with two values.

Every commit raises `VERSION` by one and adds an entry to `CHANGELOG.md`.

## Licences

The two faces are under the SIL Open Font License, and the icons, from Hugeicons, under the MIT licence. Each licence is in the folder it covers.
