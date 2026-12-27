<!-- Made by tools/build.py from floating-toolbar.json. Change that, not this. -->

# Floating toolbar

The tools for the thing under it, always at hand over a canvas or a picture.

![Options](options.png)

## When to use it

- Over a canvas, a page or a picture, for the tools that work on it.
- For a handful of tools, one of them always in hand.

## When to use something else

- For actions on a window or a panel, use a [Docked toolbar](../docked-toolbar/README.md).
- To choose one of a few settings, use a [Segmented button](../segmented-button/README.md).
- For what can be done with one thing, use a [Menu](../menu/README.md) on a right-click.

## Anatomy

Twice the size.

![Anatomy](anatomy.png)

- Frame: 12 round, `surface/elevated`, solid, with a 0.5 `border/hairline` line and the `shadow/floating` shadow. As wide as its tools.
- Padding, shaded: 4 on every side, so the 8 round tools follow the 12 round bar.
- Tools: size M, 2 apart. The one in hand is Chosen.
- Rectangle: a tool with a menu. The menu holds its kind; the bar shows the last one used.
- Divider, between two kinds of tool: a Toolbar divider, 16 high with 4 on either side.

What is inside what:

```text
Floating toolbar
└─ Tools
   ├─ Select
   ├─ Frame
   ├─ Rectangle
   ├─ Pen
   ├─ Text
   └─ Comment
```

## Options

### Floating toolbar

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Tools | Anything |  | Its [tools](../tool/README.md), size M, one of them Chosen, with a Toolbar divider between two kinds. |

## How it looks and behaves

- It stands in the middle of the foot of what it works on, 8 (space/8) from the edge, and never moves or hides while the tools are in use.
- One highlight lies under the tools and slides to the one the pointer is on. The grey of the chosen tool is a second one, and slides to the next tool chosen. Both take `duration/glide` with `easing/glide`.
- So the tools in it draw no ground of their own for Hover and Chosen: the two that slide are that ground. Where both are on one tool, they lie one over the other.
- Tools come first, then switches after a Toolbar divider. A divider is never first, last or doubled.
- Its menus open upward, 4 (space/4) above the bar.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer comes onto the bar | The highlight fades in behind the tool under it, over `duration/glide`. It does not slide in from anywhere. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| On to the next tool | One highlight slides from tool to tool, over `duration/glide` (280 milliseconds) with `easing/glide`. It slides onto a menu arrow too, and narrows to fit it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer leaves the bar | The highlight waits `delay/linger` (60 milliseconds), then fades where it was. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Another tool is chosen | The grey slides from the old tool to the new one the same way, whether by a click or by a key. The pointer over the canvas becomes that tool’s. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on a menu arrow | The menu opens upward, 4 above the bar, its words starting over the tool. The last one picked stays in the bar. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Something is drawn or placed | Select is in hand again. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape | An open menu closes. With none open, Select is in hand again. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Between the tools | The bar takes the click, and nothing under it does. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Moving

One highlight goes from tool to tool, and so does the grey of the one chosen.

![Moving](moving.png)

### In place

Over what the tools work on, in the middle of its foot, 8 from the edge.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Floating toolbar

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Padding |  | `space/4` |
| Align |  | start, start |
| Fill |  | `surface/elevated` |
| Line |  | `border/hairline` |
| Line width |  | `line/hairline` |
| Line sits |  | inside |
| Radius |  | `radius/menu` |
| Shadow |  | `shadow/floating` |

#### Highlight

|  | When | Value |
| --- | --- | --- |
| Placed |  | under the tool or the menu arrow the pointer is on, as wide and as high |
| Fill |  | `fill/highlight` |
| Radius |  | `radius/button-m` |
| Moves |  | `duration/glide`, with `easing/glide` |

#### Chosen

|  | When | Value |
| --- | --- | --- |
| Placed |  | under the chosen tool’s square, as wide and as high |
| Fill |  | `fill/highlight` |
| Radius |  | `radius/button-m` |
| Moves |  | `duration/glide`, with `easing/glide` |

#### Tools

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/2` |
| Align |  | start, centre |

### Toolbar divider

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | `size/icon` |
| Layout |  | row |
| Padding |  | 0, `space/4` |
| Align |  | start, start |

#### Line

A [Divider](../divider/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Direction |  | Vertical |
| Width |  | `line/hairline` |
| Height |  | fill |
