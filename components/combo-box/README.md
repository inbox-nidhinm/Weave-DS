<!-- Made by tools/build.py from combo-box.json. Change that, not this. -->

# Combo box

Choosing one of many by typing.

![Options](options.png)

## When to use it

- For one choice out of a list too long to scan: a team, a country, a font.

## When to use something else

- When the choices are few enough to scan, use a [Menu field](../menu-field/README.md).
- When anything may be typed, use a [Text field](../text-field/README.md).

## Anatomy

Twice the size.

![Anatomy](anatomy.png)

- Gap, shaded: the list opens 4 under the field, as wide as it.
- Field: a Text field with a chevron at its end, pointing up while the list is open.
- List: the menu surface, 12 round, 4 inside, with the `shadow/floating` shadow.
- Menu item: 28 high, 8 round. The highlight is `fill/highlight`; the value in use is ticked.

What is inside what:

```text
Combo box
├─ Field
│  ├─ Value
│  └─ Chevron
└─ List
   ├─ Menu item
   │  └─ Label
   ├─ Menu item
   │  ├─ Label
   │  └─ Check
   └─ Menu item
      └─ Label
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Value | Any words | Design | The choice in use. |
| Placeholder | Any words | Choose a team | What it says while empty. |
| State | Rest, Placeholder, Hover, Focus, Disabled, Open | Rest | What is happening to it now. Open shows its list. |

## How it looks and behaves

- It takes only what is in its list.
- The first match is highlighted with `fill/highlight`; the value in use is ticked.
- When nothing matches, the list shows one line, No matches, in `ink/tertiary`.
- Hover, Focus and Disabled are the [Text field](../text-field/README.md)’s.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer over it | The text cursor over the words, the arrow over the chevron. | ![text](../../cursors/text.svg)<br>text |
| Press or type | Opens the list 4 under the field, as wide as it. Typing narrows the list to what matches, with the first match highlighted and the value in use ticked. | ![text](../../cursors/text.svg)<br>text |
| The chevron | Opens the whole list, or closes it when open, without changing the words. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Up, Down and Return | Up and Down move the highlight while the field keeps the keyboard. Return takes the highlighted row, closes the list and leaves the field. | ![text](../../cursors/text.svg)<br>text |
| Nothing matches | The list shows one line, No matches. Leaving the field puts the old value back, since it takes only what is in the list. | ![text](../../cursors/text.svg)<br>text |
| Escape | Closes the list and puts the old value back. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Disabled | No hover, no list and no keyboard. The pointer stays the arrow. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 200 is only the size it is drawn at.

### Combo box

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 200 |
| Height | State not Open | `size/control` |
|  | State Open | hug |
| Layout | State not Open | row |
|  | State Open | column |
| Gap | State not Open | `space/6` |
|  | State Open | `space/4` |
| Padding | State not Open | 0, `space/8`, 0, `space/10` |
|  | State Open | none |
| Align | State not Open | start, centre |
|  | State Open | start, start |
| Fill | State not Open | `fill/field` |
|  | State Open | none |
| Line | State Rest, Placeholder or Disabled | `border/field` |
|  | State Hover | `ink/tertiary` |
|  | State Focus | `border/focus` |
|  | State Open | none |
| Line width | State Rest, Placeholder, Hover or Disabled | 0.5 |
|  | State Focus | 1 |
|  | State Open | none |
| Line sits | State not Open | inside |
|  | State Open | none |
| Radius | State not Open | `radius/control` |
|  | State Open | none |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Value

Shown when State Rest, Hover, Focus or Disabled. Its words are *Value*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### Chevron

Shown when State not Open.

|  | When | Value |
| --- | --- | --- |
| Icon |  | chevron-down |
| Size |  | 16 |
| Colour |  | `ink/secondary` |
| Line width |  | 1.3 |

#### Placeholder

Shown when State Placeholder. Its words are *Placeholder*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/tertiary` |

#### Field

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/6` |
| Padding |  | 0, `space/8`, 0, `space/10` |
| Align |  | start, centre |
| Fill |  | `fill/field` |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius |  | `radius/control` |
| Clips |  | yes |

#### Field > Value

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### Field > Chevron

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Icon |  | chevron-up |
| Size |  | 16 |
| Colour |  | `ink/secondary` |
| Line width |  | 1.3 |

#### List

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Padding |  | `space/4` |
| Align |  | start, start |
| Fill |  | `surface/elevated` |
| Line |  | `border/hairline` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius |  | `radius/menu` |
| Clips |  | yes |
| Shadow |  | `shadow/floating` |

#### List > Menu item

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding |  | 0, `space/8` |
| Align |  | start, centre |
| Fill |  | `fill/highlight` |
| Radius |  | `radius/control` |
| Clips |  | yes |

#### List > Menu item > Label

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### List > Menu item 2

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding |  | 0, `space/8` |
| Align |  | start, centre |
| Radius |  | `radius/control` |
| Clips |  | yes |

#### List > Menu item 2 > Label

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### List > Menu item 2 > Check

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Icon |  | check |
| Size |  | 16 |
| Colour |  | `ink/primary` |
| Line width |  | 1.3 |

#### List > Menu item 3

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding |  | 0, `space/8` |
| Align |  | start, centre |
| Radius |  | `radius/control` |
| Clips |  | yes |

#### List > Menu item 3 > Label

Shown when State Open.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |
