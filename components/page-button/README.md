<!-- Made by tools/build.py from page-button.json. Change that, not this. -->

# Page button

One page’s number in a pagination.

![Options](options.png)

## When to use it

- In a [Pagination](../pagination/README.md), one for each page that shows.

## When to use something else

- To choose a view of the same thing, use a [Segmented button](../segmented-button/README.md).
- For anything else that is pressed, use a [Button](../button/README.md).

## Anatomy

Four times the size.

![Anatomy](anatomy.png)

- Frame: 32 high (S is 28), 8 round, and at least as wide as it is high. Current is `fill/highlight-strong`.
- Padding, shaded: 6 (space/6) at each side. It only counts once a number is too long for the square, when the button grows with it.
- Number: Label M in `ink/secondary`, in the middle. On the current page, Medium in `ink/primary`.

What is inside what:

```text
Page button
└─ Number
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Number | Any words | 1 | Which page it is. |
| Size | M, S | M | 32 or 28 high, the same as the pagination it is in. |
| State | Rest, Hover, Pressed, Current, Focus | Rest | What is happening to it now. Current is the page that is showing. |

## How it looks and behaves

- Current is the page that is showing. There is one at a time.
- Current is grey, not olive: `fill/highlight-strong`, with the number in `ink/primary` and the medium weight.
- Hover: `fill/highlight`, with the number in `ink/primary`. It lights where it stands, and nothing slides from one number to the next.
- Pressed: the hover look at `opacity/pressed`.
- Focus: a 1 point ring in `border/focus`, standing 2 outside.
- One and two digits always fit the square. A longer number can make it wider.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer comes onto a number | It lights where it stands, over `duration/quick` with `easing/out`, and goes back the same way. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on a number | It becomes the current page at once, before the page has come, so the press is never in doubt. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on the current page | Nothing. It does not light under the pointer either. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Return or Space | The same as a click on the number that has the focus ring. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Rest, Hover, Pressed, Current, Focus.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Page button

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Least width | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Layout |  | row |
| Padding |  | 0, `space/6` |
| Align |  | centre, centre |
| Fill | State Rest or Focus | none |
|  | State Hover or Pressed | `fill/highlight` |
|  | State Current | `fill/highlight-strong` |
| Radius | Size M | `radius/button-m` |
|  | Size S | `radius/button-s` |
| Opacity | State not Pressed | full |
|  | State Pressed | `opacity/pressed` |

#### Number

Its words are *Number*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | State not Current | `text/label/m` |
|  | State Current | `text/label/m-medium` |
| Colour | State Rest or Focus | `ink/secondary` |
|  | State Hover, Pressed or Current | `ink/primary` |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3 |
| Line |  | `border/focus` |
| Line width |  | `line/focus` |
| Line sits |  | inside |
| Radius |  | 11 |
