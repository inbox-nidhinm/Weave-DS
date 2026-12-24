<!-- Made by tools/build.py from segmented-button.json. Change that, not this. -->

# Segmented button

A choice among two to five things that sit side by side, all in view: views of the same thing, an alignment, a mode.

![Options](options.png)

## When to use it

- For two to five choices that are all worth seeing at once.
- Where several may be on at once, such as bold and italic: each that is on is filled.

## When to use something else

- For more than five choices, use a [Menu field](../menu-field/README.md).
- For moving between pages, a segmented button is the wrong part. Weave has no tabs yet.
- For one choice in a form, use a [Radio](../radio/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Segment, shaded: square corners of its own. The group’s outline gives the ends their shape.
- Outline: a 0.5 `border/control` line, 28 high, a pill or 8 round.
- Divider: a 0.5 `border/control` hairline between two segments.
- Segment: 12 in at each side, icon and words 6 apart, words in Label M.
- Chosen: `fill/highlight-strong` (Dark) or `fill/accent-highlight` (Accent), words in Label M Medium. No tick.

What is inside what:

```text
Segmented button
├─ Segment 1
├─ Divider
├─ Segment 2
├─ Divider
└─ Segment 3
```

## Options

### Segmented button

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Kind | Dark, Accent | Dark | The chosen segment is pale grey (Dark) or pale olive (Accent). |
| Shape | Pill, Rounded | Pill | The shape of the whole group. |
| Segments | 2, 3, 4, 5 | 2 | How many. |

### Segment

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Label | The words. |
| Has label | On, off | On | Off for an icon alone, which is then named in a tooltip. |
| Has icon | On, off | Off | Shows an icon before the words. |
| Icon | Any [icon](../../icons/README.md) |  | Which icon that is. |
| Kind | Dark, Accent | Dark | The group’s kind. |
| Selected | No, Yes | No | Whether it is chosen. |
| State | Default, Hover, Pressed, Focus, Disabled | Default | What is happening to it now. |
| Position | Start, Middle, End | Start | Where it sits in the group. It shapes only the focus ring. |
| Shape | Pill, Rounded | Pill | The group’s shape. It shapes only the focus ring. |

## How it looks and behaves

- Built from Segments, which are never used alone. A segment has square corners; the group’s outline gives the ends their shape.
- Choosing a segment takes the choice from the one before it.
- The fill alone says which is chosen, with the words in the medium weight. There is no tick.
- Hover: `fill/highlight`, laid over a chosen segment’s own fill in the Dark kind. In the Accent kind a chosen segment takes `fill/accent-highlight-hover`.
- Pressed: the hover look at `opacity/pressed`.
- Focus: a 1 point ring in `border/focus`, standing 2 inside the segment and following its shape.
- Disabled: the segment at `opacity/disabled`.
- Segments are as wide as their words, or share the width of their place equally.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Segment

Each cell: Default, Hover, Pressed, Focus, Disabled.

![Segment](segment.png)

### Every variant

Each cell: two, three, four and five segments.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Segmented button

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | `size/button-s` |
| Layout |  | row |
| Align |  | start, start |
| Line |  | `border/control` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius | Shape Pill | `radius/pill` |
|  | Shape Rounded | `radius/button-s` |
| Clips |  | yes |

#### Segment 1

A Segment.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Segmented button’s own Kind |
| Its Selected |  | Yes |
| Its State |  | Default |
| Its Position |  | Start |
| Its Shape |  | The Segmented button’s own Shape |
| Width |  | hug |
| Height |  | fill |

#### Divider

|  | When | Value |
| --- | --- | --- |
| Width |  | `line/hairline` |
| Height |  | fill |
| Fill |  | `border/control` |

#### Segment 2

A Segment.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Segmented button’s own Kind |
| Its Selected |  | No |
| Its State |  | Default |
| Its Position | Segments 2 | End |
|  | Segments not 2 | Middle |
| Its Shape |  | The Segmented button’s own Shape |
| Width |  | hug |
| Height |  | fill |

#### Divider 2

Shown when Segments not 2.

|  | When | Value |
| --- | --- | --- |
| Width |  | `line/hairline` |
| Height |  | fill |
| Fill |  | `border/control` |

#### Segment 3

Shown when Segments not 2. A Segment.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Segmented button’s own Kind |
| Its Selected |  | No |
| Its State |  | Default |
| Its Position | Segments 3 | End |
|  | Segments 4 or 5 | Middle |
| Its Shape |  | The Segmented button’s own Shape |
| Width |  | hug |
| Height |  | fill |

#### Divider 3

Shown when Segments 4 or 5.

|  | When | Value |
| --- | --- | --- |
| Width |  | `line/hairline` |
| Height |  | fill |
| Fill |  | `border/control` |

#### Segment 4

Shown when Segments 4 or 5. A Segment.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Segmented button’s own Kind |
| Its Selected |  | No |
| Its State |  | Default |
| Its Position | Segments 4 | End |
|  | Segments 5 | Middle |
| Its Shape |  | The Segmented button’s own Shape |
| Width |  | hug |
| Height |  | fill |

#### Divider 4

Shown when Segments 5.

|  | When | Value |
| --- | --- | --- |
| Width |  | `line/hairline` |
| Height |  | fill |
| Fill |  | `border/control` |

#### Segment 5

Shown when Segments 5. A Segment.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Segmented button’s own Kind |
| Its Selected |  | No |
| Its State |  | Default |
| Its Position |  | End |
| Its Shape |  | The Segmented button’s own Shape |
| Width |  | hug |
| Height |  | fill |

### Segment

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | `size/button-s` |
| Layout |  | row |
| Gap |  | `space/6` |
| Padding |  | 0, `space/12` |
| Align |  | centre, centre |
| Fill | Selected No, State Default, Focus or Disabled | none |
|  | Selected No, State Hover or Pressed | `fill/highlight` |
|  | Kind Dark, Selected Yes, State Default, Focus or Disabled | `fill/highlight-strong` |
|  | Kind Dark, Selected Yes, State Hover or Pressed | `fill/highlight-strong` + `fill/highlight` |
|  | Kind Accent, Selected Yes, State Default, Focus or Disabled | `fill/accent-highlight` |
|  | Kind Accent, Selected Yes, State Hover or Pressed | `fill/accent-highlight-hover` |
| Opacity | State Default, Hover or Focus | full |
|  | State Pressed | `opacity/pressed` |
|  | State Disabled | `opacity/disabled` |

#### Icon

Turned on by *Has icon*. *Icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Icon |  | folder |
| Size |  | 14 |
| Colour |  | the words’ colour |

#### Label

Turned on by *Has label*. Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | Selected No | `text/label/m` |
|  | Selected Yes | `text/label/m-medium` |
| Colour | Kind Dark | `ink/primary` |
|  | Kind Accent, Selected No | `ink/primary` |
|  | Kind Accent, Selected Yes | `ink/accent-strong` |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left 2, right 2, top 2, bottom 2 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius | Position Middle | 2 |
|  | Position Start, Shape Pill | 12, 2, 2, 12 |
|  | Position Start, Shape Rounded | 6, 2, 2, 6 |
|  | Position End, Shape Pill | 2, 12, 12, 2 |
|  | Position End, Shape Rounded | 2, 6, 6, 2 |
