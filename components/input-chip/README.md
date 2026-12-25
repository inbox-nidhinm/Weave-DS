<!-- Made by tools/build.py from input-chip.json. Change that, not this. -->

# Input chip

Something a person entered, such as a name or an email, with a cross to remove it.

![Options](options.png)

## When to use it

- Inside or under a field that takes several things: people in a To field, tags on a file.

## When to use something else

- It shows a thing, it does not act. For an action, use a [Button](../button/README.md).
- For something to turn on and off, use a [Filter chip](../filter-chip/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Frame: 28 high (size/chip-m), ends of `radius/pill-s`, 7 in at the ends (space/7), 4 at the start beside an avatar (space/4); no fill and a 0.5 `border/control` line.
- Avatar: 20 round (size/avatar-s) on `fill/highlight-strong`, its initial in the display face (font/display), Medium, `ink/secondary-strong`. Lead can also be None or Icon.
- Two initials: the same holder, as wide as its letters need, 5 either side (space/5), so the round becomes a pill of the same height.
- Label: 5 either side of the words (space/5).
- Words: Label M, `ink/primary`.
- Remove icon, shaded: a cross, 14, `ink/secondary-strong`, 7 from the end. Always there: it is how the chip is taken away.

What is inside what:

```text
Input chip
├─ Avatar
│  └─ Initial
├─ Label
│  └─ Words
└─ Remove icon
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Maya Rao | The words. |
| Icon | Any [icon](../../icons/README.md) |  | Which icon leads, when Lead is Icon. |
| Initial | Any words | M | The letter in the round, when Lead is Avatar. |
| Initials | Any words | MR | The two letters, when Lead is Two initials. |
| Size | S, M, L | M | 24, 28 and 32 high. |
| Shape | Pill, Rounded | Pill | Round ends, or corners of 6, 8 and 8. |
| Lead | None, Icon, Avatar, Two initials | None | What stands before the words: nothing, an icon, one initial in a round, or two in a pill. |
| State | Rest, Hover, Pressed, Focus, Disabled | Rest | What is happening to it now. |

## How it looks and behaves

- The cross is always there: it is how the chip is taken away.
- The round initial is 16, 20 and 24 from S to L, standing 4 from the start so it sits evenly in the chip.
- With two initials the round is as wide as its letters need, 4, 5 and 6 either side of them from S to L, so it becomes a pill of the same height.
- Initials are in the display face, AA Bridge Slab, at weight 500: 10 on S and M, 11 on L. Everything else in the chip is in the interface face.
- Words stand 4, 5 and 6 from the lead and from the cross, which stands 6, 7 and 8 from the end.
- Hover: `fill/highlight`.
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

### Input chip

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height | Size S | `size/chip-s` |
|  | Size M | `size/chip-m` |
|  | Size L | `size/chip-l` |
| Layout |  | row |
| Padding | Size S, Lead None or Icon | 0, `space/6` |
|  | Size S, Lead Avatar or Two initials | 0, `space/6`, 0, `space/4` |
|  | Size M, Lead None or Icon | 0, `space/7` |
|  | Size M, Lead Avatar or Two initials | 0, `space/7`, 0, `space/4` |
|  | Size L, Lead None or Icon | 0, `space/8` |
|  | Size L, Lead Avatar or Two initials | 0, `space/8`, 0, `space/4` |
| Align |  | start, centre |
| Line |  | `border/control` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius | Size S, Shape Pill | `radius/pill-xs` |
|  | Size S, Shape Rounded | `radius/chip-s` |
|  | Size M, Shape Pill | `radius/pill-s` |
|  | Size M, Shape Rounded | `radius/chip-m` |
|  | Size L, Shape Pill | `radius/pill-m` |
|  | Size L, Shape Rounded | `radius/chip-l` |
| Fill | State Rest, Focus or Disabled | none |
|  | State Hover or Pressed | `fill/highlight` |
| Opacity | State Rest, Hover or Focus | full |
|  | State Pressed | `opacity/pressed` |
|  | State Disabled | `opacity/disabled` |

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
| Text style | Size S | `text/label/s` |
|  | Size M or L | `text/label/m` |
| Colour |  | `ink/primary` |

#### Remove icon

|  | When | Value |
| --- | --- | --- |
| Icon |  | close |
| Size | Size S | 12 |
|  | Size M | 14 |
|  | Size L | 16 |
| Colour |  | `ink/secondary-strong` |
| Line width | Size S | 0.97 |
|  | Size M | 1.14 |
|  | Size L | 1.3 |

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

#### Start icon

Shown when Lead Icon. *Icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Icon |  | user |
| Size | Size S | 12 |
|  | Size M | 14 |
|  | Size L | 16 |
| Colour |  | `ink/secondary-strong` |
| Line width | Size S | 0.97 |
|  | Size M | 1.14 |
|  | Size L | 1.3 |

#### Avatar

Shown when Lead Avatar or Two initials.

|  | When | Value |
| --- | --- | --- |
| Width | Size S, Lead Avatar | `size/avatar-xs` |
|  | Size M, Lead Avatar | `size/avatar-s` |
|  | Size L, Lead Avatar | `size/avatar-m` |
|  | Lead Two initials | hug, never less than its height |
| Height | Size S | `size/avatar-xs` |
|  | Size M | `size/avatar-s` |
|  | Size L | `size/avatar-m` |
| Layout |  | row |
| Padding | Lead Avatar | none |
|  | Size S, Lead Two initials | 0, `space/4` |
|  | Size M, Lead Two initials | 0, `space/5` |
|  | Size L, Lead Two initials | 0, `space/6` |
| Align |  | centre, centre |
| Fill |  | `fill/highlight-strong` |
| Radius |  | `radius/pill` |
| Clips |  | yes |

#### Avatar > Initial

Shown when Lead Avatar. Its words are *Initial*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Face |  | `font/display` |
| Weight |  | `font/weight/medium` |
| Size | Size S or M | `type/size/label-s` |
|  | Size L | `type/size/label-m` |
| Line height | Size S or M | `type/line/label-s` |
|  | Size L | `type/line/label-m` |
| Colour |  | `ink/secondary-strong` |

#### Avatar > Initials

Shown when Lead Two initials. Its words are *Initials*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Face |  | `font/display` |
| Weight |  | `font/weight/medium` |
| Size | Size S or M | `type/size/label-s` |
|  | Size L | `type/size/label-m` |
| Line height | Size S or M | `type/line/label-s` |
|  | Size L | `type/line/label-m` |
| Colour |  | `ink/secondary-strong` |
