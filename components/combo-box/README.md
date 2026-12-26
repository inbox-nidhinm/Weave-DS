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
- Menu: a [Menu](../menu/README.md), 12 round and 4 inside, as wide as the field.
- Items: a menu item each. The first match is lit; the value in use has a tick.

What is inside what:

```text
Combo box
├─ Field
│  ├─ Value
│  └─ Chevron
└─ Menu
   └─ Items
      ├─ Delivery
      ├─ Design
      └─ Developer relations
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Value | Any words | Design | The choice in use. |
| Placeholder | Any words | Choose a team | What it says while empty. |
| State | Rest, Placeholder, Hover, Focus, Disabled, Open | Rest | What is happening to it now. Open shows its list. |

## How it looks and behaves

- It takes only what is in its list.
- Its list is a [Menu](../menu/README.md) with an item for each choice. Unlike other menus, it leaves the keyboard with the field, so typing goes on.
- The first match is lit, on `fill/highlight`, and the value in use has a tick.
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

#### Menu

Shown when State Open. A [Menu](../menu/README.md).

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |

#### Menu > Items > Delivery

Shown when State Open. A [Menu item](../menu/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Label |  | Delivery |
| Its End |  | None |
| Its Tone |  | Neutral |
| Its State |  | Hover |
| Width |  | fill |
| Height |  | `size/control` |

#### Menu > Items > Design

Shown when State Open. A [Menu item](../menu/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Label |  | Design |
| Its End |  | Tick |
| Its Tone |  | Neutral |
| Its State |  | Rest |
| Width |  | fill |
| Height |  | `size/control` |

#### Menu > Items > Developer relations

Shown when State Open. A [Menu item](../menu/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Label |  | Developer relations |
| Its End |  | None |
| Its Tone |  | Neutral |
| Its State |  | Rest |
| Width |  | fill |
| Height |  | `size/control` |
