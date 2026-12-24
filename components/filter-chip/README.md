<!-- Made by tools/build.py from filter-chip.json. Change that, not this. -->

# Filter chip

Turns on and off to narrow what a list shows, such as Videos or This week. Several can be on at once.

![Options](options.png)

## When to use it

- Over a list or a grid, a few of them in a row, each one a plain yes or no.

## When to use something else

- For one choice out of a few, use a [Segmented button](../segmented-button/README.md).
- For a filter that opens a menu of choices, use a [Button](../button/README.md) with a chevron at its end.
- For a suggested reply or a small action, use an Outline [Button](../button/README.md). Weave has no chips for those.

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Frame: 28 high (size/chip-m), ends of `radius/pill-s`, 7 in at the ends (space/7); off, no fill and a 0.5 `border/control` line; on, `fill/accent-highlight` and no line.
- Tick, shaded: 14, `ink/accent-strong`, shown only when on, in place of the start icon (off by default; Has icon turns it on, Icon chooses it).
- Label: 5 either side of the words (space/5), so words stand 12 from an end with no icon and 5 from an icon.
- Words: Label M, `ink/primary`; on, Label M Medium, `ink/accent-strong`.

What is inside what:

```text
Filter chip
├─ Tick
└─ Label
   └─ Words
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Videos | The words. |
| Has icon | On, off | Off | Shows an icon before the words while the chip is off. |
| Icon | Any [icon](../../icons/README.md) |  | Which icon that is. |
| Size | S, M, L | M | 24, 28 and 32 high. |
| Shape | Pill, Rounded | Pill | Round ends, or corners of 6, 8 and 8. |
| Selected | Off, On | Off | Whether the filter is on. |
| State | Rest, Hover, Pressed, Focus, Disabled | Rest | What is happening to it now. |

## How it looks and behaves

- On: a pale olive fill with no line, a tick at the start in place of the icon, and the words in the medium weight.
- Words stand 10, 12 and 14 in from an end with no icon, from S to L. An icon stands 6, 7 and 8 in, and 4, 5 and 6 from the words.
- Hover: `fill/highlight`, or `fill/accent-highlight-hover` when on.
- Pressed: the hover look at `opacity/pressed`.
- Focus: a 1 point ring in `border/focus`, standing 2 outside.
- Disabled: the whole of it at `opacity/disabled`.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant, pill

Each cell: S, M, L.

![Every variant, pill](every-variant-pill.png)

### Every variant, rounded

Each cell: S, M, L.

![Every variant, rounded](every-variant-rounded.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Filter chip

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height | Size S | `size/chip-s` |
|  | Size M | `size/chip-m` |
|  | Size L | `size/chip-l` |
| Layout |  | row |
| Padding | Size S | 0, `space/6` |
|  | Size M | 0, `space/7` |
|  | Size L | 0, `space/8` |
| Align |  | start, centre |
| Line | Selected Off | `border/control` |
|  | Selected On | none |
| Line width | Selected Off | 0.5 |
|  | Selected On | none |
| Line sits | Selected Off | inside |
|  | Selected On | none |
| Radius | Size S, Shape Pill | `radius/pill-xs` |
|  | Size S, Shape Rounded | `radius/chip-s` |
|  | Size M, Shape Pill | `radius/pill-s` |
|  | Size M, Shape Rounded | `radius/chip-m` |
|  | Size L, Shape Pill | `radius/pill-m` |
|  | Size L, Shape Rounded | `radius/chip-l` |
| Fill | Selected Off, State Rest, Focus or Disabled | none |
|  | Selected Off, State Hover or Pressed | `fill/highlight` |
|  | Selected On, State Rest, Focus or Disabled | `fill/accent-highlight` |
|  | Selected On, State Hover or Pressed | `fill/accent-highlight-hover` |
| Opacity | State Rest, Hover or Focus | full |
|  | State Pressed | `opacity/pressed` |
|  | State Disabled | `opacity/disabled` |

#### Start icon

Shown when Selected Off. Turned on by *Has icon*. *Icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Icon |  | image |
| Size | Size S | 12 |
|  | Size M | 14 |
|  | Size L | 16 |
| Colour |  | `ink/secondary-strong` |
| Line width | Size S | 0.97 |
|  | Size M | 1.14 |
|  | Size L | 1.3 |

#### Label

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Padding | Size S | 0, `space/4`, `space/1`, `space/4` |
|  | Size M | 0, `space/5` |
|  | Size L | 0, `space/6` |
| Align |  | start, start |
| Clips |  | yes |

#### Label > Words

Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | Size S, Selected Off | `text/label/s` |
|  | Size S, Selected On | `text/label/s-medium` |
|  | Size M or L, Selected Off | `text/label/m` |
|  | Size M or L, Selected On | `text/label/m-medium` |
| Colour | Selected Off | `ink/primary` |
|  | Selected On | `ink/accent-strong` |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius | Shape Pill | `radius/pill` |
|  | Size S, Shape Rounded | 9 |
|  | Size M or L, Shape Rounded | 11 |

#### Tick

Shown when Selected On.

|  | When | Value |
| --- | --- | --- |
| Icon |  | check |
| Size | Size S | 12 |
|  | Size M | 14 |
|  | Size L | 16 |
| Colour |  | `ink/accent-strong` |
| Line width | Size S | 0.97 |
|  | Size M | 1.14 |
|  | Size L | 1.3 |
