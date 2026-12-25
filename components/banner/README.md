<!-- Made by tools/build.py from banner.json. Change that, not this. -->

# Banner

A message that stays in place until it is dealt with, about the page, the panel or the work in it. Pointing at it shows a round button that closes it.

![Options](options.png)

## When to use it

- For something that stays true until someone acts on it: a failed sync, a plan about to end, a new way of doing something.

## When to use something else

- For a question that has to be answered before going on, use a [Dialog](../dialog/README.md).
- For a passing note that leaves by itself, a banner is too much. Weave has no part for that yet.

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Title | Any words | Title | The first line. |
| Message | Any words | A short message about what happened and what to do next. | What happened and what to do next. |
| Has title | On, off | On | Shows the title. |
| Has outline | On, off | Off | Adds a 0.5 line in border/control. |
| Placement | Inline, Page | Inline | Inline sits inside content, 12 round. Page runs across the top of a window or panel, square, with a line below. |
| Actions | None, Action | None | No button, or one main action under the words. |
| State | Rest, Hover | Rest | Hover shows the round close button. |

## How it looks and behaves

- The ground is `fill/banner-neutral`, solid, so nothing behind the banner shows through. There is one colour and no icon, so the words have to say what kind of message it is.
- Its one button, when it has one, is the main action: a Primary dark small button, 12 under the words. Closing is never one of the buttons in the row.
- Hover: a round close button, 24 across, shows. On an inline banner its centre is on the banner’s top left corner, a quarter of it inside. On a page banner that corner is the window’s own, so the button is inside at the right, 20 from the edge.
- The close button never shows at rest.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer over the banner | The round close button shows at the top left, its centre on the banner’s corner: a quarter of it inside the banner, the rest out. It shows only on hover, never at rest. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer leaves the banner | The close button goes. The part of the button outside the banner counts as the banner, so moving onto it keeps the button there. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Click on the close button | Dismisses the banner. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Two-finger swipe left | Dismisses a banner on the left part of the screen, off the left edge. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Two-finger swipe right | Dismisses a banner on the right part of the screen, off the right edge. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Page banner | Its corner is the window’s own, so the close button shows inside at the right, 20 from the edge. It runs the whole width, so a swipe either way dismisses it. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: no action, then an action.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 480 and 960 are only the sizes it is drawn at.

### Banner

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Placement Inline | 480 |
|  | Placement Page | 960 |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/12` |
| Padding |  | `space/14`, `space/20` |
| Align |  | start, start |
| Fill |  | `fill/banner-neutral` |
| Radius | Placement Inline | `radius/card` |
|  | Placement Page | none |
| Line | Placement Inline | none |
|  | Placement Page | `border/hairline` |
| Line width | Placement Inline | none |
|  | Placement Page | 0, 0, `line/hairline`, 0 |
| Line sits | Placement Inline | none |
|  | Placement Page | inside |

#### Words

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap |  | `space/2` |
| Align |  | start, start |

#### Words > Title

Turned on by *Has title*. Its words are *Title*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/body/m-strong` |
| Colour |  | `ink/primary` |

#### Words > Message

Its words are *Message*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/body/m` |
| Colour |  | `ink/secondary-strong` |

#### Words > Actions

Shown when Actions Action.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Padding |  | `space/12`, 0, 0, 0 |
| Align |  | start, start |

#### Outline

Turned on by *Has outline*.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left 0, right 0, top 0, bottom 0 |
| Line |  | `border/control` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius | Placement Inline | `radius/card` |
|  | Placement Page | none |

#### Words > Actions > Primary

Shown when Actions Action. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Primary dark |
| Its Size |  | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-s` |

#### Close

Shown when State Hover. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Has label |  | off |
| Its Has start icon |  | on |
| Its Start icon |  | close |
| Its Kind |  | Outline |
| Its Size |  | XS |
| Its Shape |  | Pill |
| Its State |  | Default |
| Placed | Placement Inline | left -12, top -12 |
|  | Placement Page | right 20, centred down |
| Width |  | `size/button-xs` |
| Height |  | `size/button-xs` |
| Fill |  | `surface/elevated` |
| Shadow |  | `shadow/card` |
