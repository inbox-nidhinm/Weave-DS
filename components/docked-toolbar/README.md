<!-- Made by tools/build.py from docked-toolbar.json. Change that, not this. -->

# Docked toolbar

A row of actions along the edge of a window or a panel, as wide as what it belongs to.

![Options](options.png)

## When to use it

- Along the top of a window or a panel, for its title and what can be done with the whole of it.
- Along the foot, for what works on what is above it, such as playing and zooming.

## When to use something else

- For tools that work on a canvas, one of them always in hand, use a [Floating toolbar](../floating-toolbar/README.md).
- For the one or two things that finish a task, use [Buttons](../button/README.md) at the foot of a [Dialog](../dialog/README.md).

## Anatomy

One and a half times the size.

![Anatomy](anatomy.png)

- Frame: 44 high and as wide as its window or panel. `surface/sunken`, square, no shadow.
- Line: 0.5 `border/hairline`, on the side that faces what the bar belongs to.
- Padding, shaded: 8 on every side, so a lit tool at the end is as far from the edge as from the top.
- Start and End: tools of size S, 2 apart. The two share the width equally, 8 from the Middle.
- Middle: a title or the main controls, always in the middle of the bar.

What is inside what:

```text
Docked toolbar
├─ Start
│  ├─ Sidebar
│  ├─ Undo
│  └─ Redo
├─ Middle
│  └─ Title
└─ End
   ├─ Zoom out
   ├─ Zoom in
   └─ More
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Edge | Top, Bottom | Top | Which edge it is along. Top has its line under it, Bottom has it above. |
| Start | Anything |  | [Tools](../tool/README.md), size S. What belongs to the window comes first. |
| Middle | Anything |  | A title, the main controls, or nothing. |
| End | Anything |  | Tools, with More last when some do not fit, or one small button after a divider. |

## How it looks and behaves

- It is part of what it belongs to: edge to edge, with no corners and no shadow of its own.
- Any of its three places can be empty. The Middle stays in the middle all the same.
- A title is one line, in `text/label/l-medium` and `ink/primary`.
- The End can finish with one small [Button](../button/README.md), after a [Toolbar divider](../floating-toolbar/README.md).
- Its tools do something or are switches. None is ever Chosen, so nothing slides from one to the next: each lights up on its own.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer comes onto a tool | That tool lights up, and goes out as the pointer leaves. Nothing slides here: these are separate actions, not a choice of one. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on a tool | It is done at once, on what the bar belongs to. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The window gets narrower | The space round the Middle goes first. Then tools go into More, those nearest the Middle first. The Middle goes last of all. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The window gets wider | The tools come back in the same order, each to its own place. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on More | A menu opens 4 below it, level with its end, with the tools that did not fit, by name and key. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| What is under it scrolls | The bar stays where it is. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In place

Part of what it belongs to: edge to edge, with no corners and no shadow of its own.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. It is always as wide as its window or panel: 640 is only the width it is drawn at.

### Docked toolbar

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 640 |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding |  | `space/8` |
| Align |  | start, centre |
| Fill |  | `surface/sunken` |
| Line |  | `border/hairline` |
| Line width | Edge Top | 0, 0, `line/hairline`, 0 |
|  | Edge Bottom | `line/hairline`, 0, 0, 0 |
| Line sits |  | inside |

#### Start

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/2` |
| Align |  | start, centre |

#### Middle

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/2` |
| Align |  | centre, centre |

#### End

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/2` |
| Align |  | end, centre |
