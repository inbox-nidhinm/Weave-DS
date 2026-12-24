<!-- Made by tools/build.py from button.json. Change that, not this. -->

# Button

Things that are pressed. One button does it all: words, an icon at either end, or an icon alone.

![Options](options.png)

## When to use it

- For anything that does something when pressed. One Primary button in a view, the rest quieter.
- Outline, with an icon at its start when it helps, for a suggested reply, a next step, or a small action on what is in view.
- Link for a quiet last action, or for going somewhere. Beside or under another button it stands 12 from it.
- Danger for what cannot be undone.

## When to use something else

- For one main action with other ways to do it, use a [Split button](../split-button/README.md).
- For a choice among things side by side, use a [Segmented button](../segmented-button/README.md).
- For narrowing a list, use a [Filter chip](../filter-chip/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Label padding, shaded: 6 on each side of the words, inside Label. Beside an icon it is the gap to the icon; at an end with no icon it adds to the 8, so the words stand 14 in.
- Frame: 32 high at M (size/button-m), 8 in at each end (space/8), a pill (radius/pill) or 8 round.
- Start icon and End icon: 16 at M, each turned on and chosen on its own.
- Words: Label M Strong on the filled kinds. Sizes: XS 24, S 28, M 32, L 40, XL 48 high.
- Link has no fill and no padding: as tall and as wide as its words.

What is inside what:

```text
Button
├─ Start icon
├─ Label
│  └─ Words
└─ End icon
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Button | The words. |
| Has label | On, off | On | Off makes an [Icon button](../icon-button/README.md), as long as one icon is on. |
| Has start icon | On, off | Off | Shows an icon before the words. |
| Start icon | Any [icon](../../icons/README.md) |  | Which icon that is. |
| Has end icon | On, off | Off | Shows an icon after the words. |
| End icon | Any [icon](../../icons/README.md) |  | Which icon that is. |
| Kind | Primary dark, Primary accent, Secondary dark, Secondary accent, Outline, Ghost, Danger, Link | Primary dark | Primary dark is the main action of a view. Primary accent is the one thing that matters most. Secondary dark and Secondary accent are quieter fills. Outline has a line and no fill. Ghost has neither. Danger is for what cannot be undone. Link is words alone. |
| Size | XS, S, M, L, XL | M | 24, 28, 32, 40 and 48 high. |
| Shape | Pill, Rounded | Pill | Pill, the main one, or Rounded. |
| State | Default, Hover, Pressed, Focus, Disabled | Default | What is happening to it now. |

## How it looks and behaves

- Words stand 10, 12, 14, 18 and 22 in from an end with no icon, from XS to XL. An icon stands 6, 7, 8, 12 and 14 in, and 4, 5, 6, 6 and 8 from the words.
- Icons are 12, 14, 16, 16 and 20 from XS to XL, always in the colour of the words.
- The filled kinds (Primary dark, Primary accent, Danger) set their words in the strong weight.
- Hover: the kind’s hover fill. Outline and Ghost take `fill/highlight`, and Ghost’s words turn `ink/primary`. Link takes no fill and underlines its words.
- Pressed: the hover look at `opacity/pressed`.
- Focus: a 1 point ring in `border/focus`, standing 2 outside. On Danger the ring is `border/focus-danger`. On Link it stands 4 from the words at the sides and 2 above and below.
- Disabled: the whole of it at `opacity/disabled`.
- Link has no fill and no padding: it is as tall and as wide as its words, so one that ends a card or a form adds no space below it.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant, pill

Each cell: Default, Hover, Pressed, Focus, Disabled.

![Every variant, pill](every-variant-pill.png)

### Every variant, rounded

Each cell: Default, Hover, Pressed, Focus, Disabled.

![Every variant, rounded](every-variant-rounded.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Button

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height | Kind not Link, Size XS | `size/button-xs` |
|  | Kind not Link, Size S | `size/button-s` |
|  | Kind not Link, Size M | `size/button-m` |
|  | Kind not Link, Size L | `size/button-l` |
|  | Kind not Link, Size XL | `size/button-xl` |
|  | Kind Link | hug |
| Layout |  | row |
| Padding | Kind not Link, Size XS | 0, `space/6` |
|  | Kind not Link, Size S | 0, `space/7` |
|  | Kind not Link, Size M | 0, `space/8` |
|  | Kind not Link, Size L | 0, `space/12` |
|  | Kind not Link, Size XL | 0, `space/14` |
|  | Kind Link | none |
| Align |  | centre, centre |
| Fill | Kind Primary dark, State Default, Focus or Disabled | `fill/primary` |
|  | Kind Primary dark, State Hover or Pressed | `fill/primary-hover` |
|  | Kind Primary accent, State Default, Focus or Disabled | `fill/accent` |
|  | Kind Primary accent, State Hover or Pressed | `fill/accent-hover` |
|  | Kind Secondary dark, State Default, Focus or Disabled | `fill/highlight` |
|  | Kind Secondary dark, State Hover or Pressed | `fill/highlight-strong` |
|  | Kind Secondary accent, State Default, Focus or Disabled | `fill/accent-highlight` |
|  | Kind Secondary accent, State Hover or Pressed | `fill/accent-highlight-hover` |
|  | Kind Outline, Ghost or Link, State Default, Focus or Disabled | none |
|  | Kind Outline or Ghost, State Hover or Pressed | `fill/highlight` |
|  | Kind Danger, State Default, Focus or Disabled | `fill/danger` |
|  | Kind Danger, State Hover or Pressed | `fill/danger-hover` |
|  | Kind Link, State Hover or Pressed | none |
| Radius | Shape Pill | `radius/pill` |
|  | Size XS, Shape Rounded | `radius/button-xs` |
|  | Size S, Shape Rounded | `radius/button-s` |
|  | Size M, Shape Rounded | `radius/button-m` |
|  | Size L, Shape Rounded | `radius/button-l` |
|  | Size XL, Shape Rounded | `radius/button-xl` |
| Opacity | State Default, Hover or Focus | full |
|  | State Pressed | `opacity/pressed` |
|  | State Disabled | `opacity/disabled` |
| Line | Kind not Outline | none |
|  | Kind Outline | `border/control` |
| Line width | Kind not Outline | none |
|  | Kind Outline | 0.5 |
| Line sits | Kind not Outline | none |
|  | Kind Outline | inside |
| Gap | Kind not Link | none |
|  | Kind Link, Size XS | `space/4` |
|  | Kind Link, Size S | `space/5` |
|  | Kind Link, Size M or L | `space/6` |
|  | Kind Link, Size XL | `space/8` |

#### Start icon

Turned on by *Has start icon*. *Start icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Icon |  | plus |
| Size | Size XS | 12 |
|  | Size S | 14 |
|  | Size M or L | 16 |
|  | Size XL | 20 |
| Colour |  | the words’ colour |

#### Label

Turned on by *Has label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Padding | Kind not Link, Size XS | 0, `space/4`, 1, `space/4` |
|  | Kind not Link, Size S | 0, `space/5` |
|  | Kind not Link, Size M or L | 0, `space/6` |
|  | Kind not Link, Size XL | 0, `space/8`, 1, `space/8` |
|  | Kind Link, Size XS or XL | 0, 0, 1, 0 |
|  | Kind Link, Size S, M or L | none |
| Align |  | start, start |

#### Label > Words

Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | Kind Primary dark, Primary accent or Danger, Size XS | `text/label/s-strong` |
|  | Kind Primary dark, Primary accent or Danger, Size S or M | `text/label/m-strong` |
|  | Kind Primary dark, Primary accent or Danger, Size L | `text/label/l-strong` |
|  | Kind Primary dark, Primary accent or Danger, Size XL | `text/body/m-strong` |
|  | Kind Secondary dark, Secondary accent, Outline, Ghost or Link, Size XS | `text/label/s` |
|  | Kind Secondary dark, Secondary accent, Outline, Ghost or Link, Size S or M | `text/label/m` |
|  | Kind Secondary dark, Secondary accent, Outline, Ghost or Link, Size L | `text/label/l` |
|  | Kind Secondary dark, Secondary accent, Outline, Ghost or Link, Size XL | `text/body/m` |
| Colour | Kind Primary dark | `ink/primary-inverse` |
|  | Kind Primary accent or Danger | `ink/on-accent` |
|  | Kind Secondary dark or Outline | `ink/primary` |
|  | Kind Secondary accent | `ink/accent-strong` |
|  | Kind Ghost, State Default, Focus or Disabled | `ink/secondary` |
|  | Kind Ghost, State Hover or Pressed | `ink/primary` |
|  | Kind Link | `ink/link` |
| Underline | Kind not Link | none |
|  | Kind Link, State Default, Focus or Disabled | none |
|  | Kind Link, State Hover or Pressed | yes |

#### End icon

Turned on by *Has end icon*. *End icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Icon |  | chevron-right |
| Size | Size XS | 12 |
|  | Size S | 14 |
|  | Size M or L | 16 |
|  | Size XL | 20 |
| Colour |  | the words’ colour |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed | Kind not Link | left -3, right -3, top -3, bottom -3 |
|  | Kind Link | left -5, right -5, top -3, bottom -3 |
| Line | Kind not Danger | `border/focus` |
|  | Kind Danger | `border/focus-danger` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius | Shape Pill | `radius/pill` |
|  | Size XS, Shape Rounded | 9 |
|  | Size S or M, Shape Rounded | 11 |
|  | Size L, Shape Rounded | 13 |
|  | Size XL, Shape Rounded | 15 |
