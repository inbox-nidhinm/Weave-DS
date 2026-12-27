<!-- Made by tools/build.py from popover.json. Change that, not this. -->

# Popover

A button that opens a card beside it, with more to see or set about one thing.

![Options](options.png)

## When to use it

- For a few settings that belong to one control, such as a grid’s columns and gutter.
- For a short form that needs no page of its own, such as sharing with one person.
- For details to read about the thing at hand, while the page stays in view.

## When to use something else

- To name a control, use a [Tooltip](../tooltip/README.md).
- For a list of things to do or choose, use a [Menu](../menu/README.md).
- For a question that has to be answered first, or a longer task, use a [Dialog](../dialog/README.md).
- For settings used all the time, keep them in view in a panel.

## Anatomy

Twice the size.

![Anatomy](anatomy.png)

- Button: opens it, and keeps its hover look while it is open. Any kind and size of [Button](../button/README.md) will do.
- Popover: 4 (space/4) from the button and level with its start. No arrow.
- Frame: 12 round, `surface/elevated`, solid, with a 0.5 `border/hairline` line and the `shadow/floating` shadow.
- Header: 36 high, the title in Title S, 12 in. A [Divider](../divider/README.md) under it, edge to edge.
- Close, shaded: 6 above, below and at the end, so its 6 round corners follow the 12 round popover.
- Body: 12 on every side. What it holds stands 10 apart.
- Footer: small buttons at the end, 8 apart, the main one last. Off unless it is asked for.

What is inside what:

```text
Popover with button
├─ Button
└─ Popover
   ├─ Popover Header
   │  ├─ Title
   │  └─ Close
   ├─ Divider
   ├─ Popover Body
   │  └─ Content
   │     ├─ Columns
   │     └─ Gutter
   └─ Popover Footer
      ├─ Cancel
      └─ Main
```

## Options

### Popover with button

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Open | No, Yes | No | Whether the popover shows. A click on the button changes it. |
| Side | Below, Above | Below | Where the popover stands. Above is for when there is no room below. |
| Align | Start, End | Start | Which end of the button it is level with. End is for a button near the right edge. |

### Popover

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Content | Anything |  | What the body holds: form fields, switches, checkboxes, words or a picture, one under the other, each as wide as the body. |
| Title | Any words | Grid | What it is about. |
| Has header | On, off | On | Shows the title and the line under it. |
| Has close | On, off | On | Shows the cross at the header’s end. |
| Has footer | On, off | Off | Shows the buttons at the foot, for changes that are taken together. |
| Has cancel | On, off | On | Shows Cancel before the main button. Only with a footer. |
| Size | S, M | S | 232 wide for settings, 320 for a short form or a list of choices. |

## How it looks and behaves

- The page stays in view and in use: it is not dimmed.
- S is 232 wide (width/popover-s), for settings. M is 320 (width/popover-m), for a short form or a list of choices.
- Its height follows what is inside, up to the window’s less 8 (space/8) at each end. Then the body scrolls.
- It stands 4 (space/4) from its control, below it and level with its start. With no room there it goes above, or level with the control’s end. It stays 8 (space/8) inside the window.
- It lies over everything, moves nothing round it, and is never cut off by what its control is in.
- A change takes effect at once, unless there is a footer, whose main button takes them all.
- The header can be left out for one plain thing that needs no name.
- Something else can open it too, such as an icon or a field: use the popover on its own, with the same room and the same rules.
- Only one is open at a time.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| A click on its control | It fades in over `duration/base` (180 milliseconds) with `easing/out`, 4 below the control and level with its start. The control keeps its hover look, and the keyboard goes to the first thing inside. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The pointer rests on its control | Nothing opens. If the control has no name beside it, its Tooltip shows as usual, and goes when the popover opens. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| No room there | It goes above the control, or level with its end, and always stays 8 inside the window. From a panel down the side of the window, it stands beside the panel, level with the control. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| More than the window can show | The body scrolls. The header and the footer stay where they are. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Its control is in something that scrolls | The popover lies over all of it, is never cut off by it, and moves with its control. It goes once the control is out of sight. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A change inside | It takes effect at once, and the popover stays. With a footer, nothing changes until the main button is pressed, which also closes it; Cancel, or closing it any other way, drops the changes. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A menu opened from inside | It lies over the popover. A click elsewhere or Escape closes only the menu. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on the cross, or its control again | It fades out over `duration/base` with `easing/in`, and the keyboard goes back to its control. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click anywhere else | The popover goes, and the click also does what it landed on, so a click on another control that has a popover goes straight to that one. Only one is open at a time. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Tab and Shift Tab | Go from one thing to the next inside, round from the last to the first. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Return | In a field, takes the value and leaves the field; the popover stays. Anywhere else, presses the main button if there is a footer. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape | The popover goes, and the keyboard goes back to its control. In a field, the first Escape puts the value back and leaves the field, and the next one closes. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In place

4 from its control, which keeps its hover look while the popover is open.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. A popover’s height is set by what it holds.

### Popover with button

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug, around the button alone |
| Height |  | hug, around the button alone |
| Clips |  | no |

#### Button

A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Secondary dark |
| Its Size |  | M |
| Its Shape |  | Pill |
| Its State | Open No | Default |
|  | Open Yes | Hover |
| Width |  | hug |
| Height |  | `size/button-m` |

#### Popover

Shown when Open Yes. A Popover.

|  | When | Value |
| --- | --- | --- |
| Placed | Side Below, Align Start | `space/4` below the button, their starts level |
|  | Side Below, Align End | `space/4` below the button, their ends level |
|  | Side Above, Align Start | `space/4` above the button, their starts level |
|  | Side Above, Align End | `space/4` above the button, their ends level |
| Comes and goes |  | fades over `duration/base`, in with `easing/out` and out with `easing/in` |

### Popover

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Size S | `width/popover-s` |
|  | Size M | `width/popover-m` |
| Height |  | hug |
| Most height |  | the window’s, less `space/8` at each end |
| Layout |  | column |
| Align |  | start, start |
| Fill |  | `surface/elevated` |
| Line |  | `border/hairline` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius |  | `radius/panel` |
| Clips |  | yes |
| Shadow |  | `shadow/floating` |

#### Popover Header

Turned on by *Has header*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding |  | `space/6`, `space/6`, `space/6`, `space/12` |
| Align |  | start, centre |

#### Popover Header > Title row

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `size/button-xs` |
| Layout |  | row |
| Align |  | start, centre |

#### Popover Header > Title row > Title

Its words are *Title*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/title/s` |
| Colour |  | `ink/primary` |
| Too long |  | cut short with three dots |

#### Popover Header > Close

Turned on by *Has close*. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Ghost |
| Its Size |  | XS |
| Its Shape |  | Rounded |
| Its State |  | Default |
| Icon |  | close |
| Width |  | hug |
| Height |  | `size/button-xs` |

#### Divider

Turned on by *Has header*. A [Divider](../divider/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Direction |  | Horizontal |
| Width |  | fill |
| Height |  | `line/hairline` |

#### Popover Body

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Padding |  | `space/12` |
| Align |  | start, start |
| Clips |  | yes |

#### Popover Body > Content

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap |  | `space/10` |
| Align |  | start, start |

#### Popover Footer

Turned on by *Has footer*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding |  | `space/4`, `space/12`, `space/12`, `space/12` |
| Align |  | end, centre |

#### Popover Footer > Cancel

Turned on by *Has cancel*. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Secondary dark |
| Its Size |  | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-s` |

#### Popover Footer > Main

A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Primary dark |
| Its Size |  | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-s` |
