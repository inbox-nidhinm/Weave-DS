<!-- Made by tools/build.py from divider.json. Change that, not this. -->

# Divider

A line that parts one group from the next, where space alone does not.

![Options](options.png)

## When to use it

- Between the sections of a panel, from edge to edge.
- Between groups of controls in a row, standing up.
- Between two panels side by side, or one above the other.
- Under the header and above the foot of a [Card](../card/README.md) or a [Dialog](../dialog/README.md), which have it built in.

## When to use something else

- Try space first. Use a line only where space alone does not part the groups.
- In a [Menu](../menu/README.md), use the Menu divider, which is 8 in at the sides and brings its own space.
- Between the tools of a toolbar, use the [Toolbar divider](../floating-toolbar/README.md), which holds this one.
- The outline of a card or a field is its own line, not dividers put together.

## Anatomy

Twice the size, between two groups of rows.

![Anatomy](anatomy.png)

- Line: 0.5 (line/hairline) in `border/hairline`, in both directions. Never thicker.
- Length: as wide as what it parts, or as tall as the row or the panels it stands between.
- Space, shaded: not part of the divider. What holds it gives the space, here 8, the same on both sides.

What is inside what:

```text
Divider
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Direction | Horizontal, Vertical | Horizontal | Horizontal lies between things one above the other. Vertical stands between things side by side. |

## How it looks and behaves

- Between the sections of a panel: edge to edge, with 8 (space/8) above and below. In a card, 16 (space/16).
- Between controls: as tall as the controls, with 8 (space/8) on each side.
- Between panels: edge to edge, with no space.
- It is never first, never last and never beside another divider.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer over the line | Nothing. The line is not a thing to press. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer over a line between two panels side by side that can be resized | The pointer changes within 3 of the line on either side, so it is easy to catch. The line looks the same. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| The same, one panel above the other | The pointer changes within 3 of the line above and below. | ![resize-vertical](../../cursors/resize-vertical.svg)<br>resize-vertical |
| A drag there | The panels on either side grow and shrink with the pointer, and stop at their smallest and largest sizes. The size is kept for next time. The pointer stays the one for its direction. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| What it parts changes size | The line follows, so edge to edge stays edge to edge. It is 0.5 at every size. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The group on one side is hidden | The line goes with it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Tab and the arrow keys | Pass over it. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In place

What holds the line gives the space, the same on both sides.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Divider

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Direction Horizontal | fill |
|  | Direction Vertical | `line/hairline` |
| Height | Direction Horizontal | `line/hairline` |
|  | Direction Vertical | fill |
| Fill |  | `border/hairline` |
