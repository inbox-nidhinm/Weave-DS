<!-- Made by tools/build.py from tool.json. Change that, not this. -->

# Tool

One button of a toolbar: an icon that picks a tool, does something, or turns something on.

![Options](options.png)

## When to use it

- In a [Floating toolbar](../floating-toolbar/README.md), size M, to pick what the pointer does.
- In a [Docked toolbar](../docked-toolbar/README.md), size S, for an action or a switch.
- With a menu, for a few tools of one kind, such as shapes. The bar shows the one used last.

## When to use something else

- Outside a toolbar, use an [Icon button](../icon-button/README.md).
- For something that needs a word to be understood, use a [Button](../button/README.md).
- For a setting that is on or off in a form, use a [Switch](../switch/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Square: 32 (M) or 28 (S), 8 round. Chosen, `fill/highlight`.
- Icon: 16, in the middle of the square. `ink/secondary`, and `ink/primary` while the tool is chosen.
- Menu arrow, shaded: 16 wide and as high as the square, outside it, so it never lights up with the tool.
- Chevron: 13, `ink/tertiary`. Under the pointer, or with the menu open, `ink/primary` on `fill/highlight`.
- No words: the tooltip names it and gives its key.

What is inside what:

```text
Tool
├─ Square
│  └─ Icon
└─ Menu arrow
   └─ Chevron
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Icon | Any [icon](../../icons/README.md) | pen | What it shows. With a menu, the icon of the one used last. |
| Has menu | No, Yes | No | Adds an arrow after the square, which opens a [Menu](../menu/README.md) of tools of the same kind. |
| Size | M, S | M | M in a floating toolbar, S in a docked one. |
| State | Rest, Hover, Pressed, Chosen, On, Menu open, Focus, Disabled | Rest | What is happening to it now. Chosen is the tool in hand. On is a switch, so only without a menu. Menu open is only with one. |

## How it looks and behaves

- A tool does one of three things. It picks what the pointer does, and is Chosen while in hand, one at a time. It does something at once, and never stays lit. Or it is a switch, and is On until pressed again.
- Chosen is grey: `fill/highlight`, with the icon in `ink/primary`. On is olive: `fill/accent-highlight`, with the icon in `ink/accent-strong`. So a switch is never taken for the tool in hand.
- Pressed: the hover look at `opacity/pressed`. Disabled: the whole tool at `opacity/disabled`.
- The menu arrow is a button of its own beside the square, and lights up on its own.
- With no words, it is always named in a [Tooltip](../tooltip/README.md), with its key, and read out by that name.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer comes onto a tool | `fill/highlight` shows behind it. In a floating toolbar it slides there from the tool before. The icon keeps its colour. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer rests on a tool | Its tooltip shows: its name in one or two words, then its key. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on a tool | It is chosen, and the grey slides to it from the one chosen before. One is always chosen, so a click on the chosen one changes nothing. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on an action | It is done at once and nothing stays lit: Undo, Zoom in. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on a switch | It goes on, in olive, or off. It changes nothing else in the bar, and the chosen tool stays chosen. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on the menu arrow | The menu opens. What is picked there is chosen, and its icon takes the place of the one in the square. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Its key | The same as a click. While words are being typed, the key types. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Tab | Moves the ring to the next tool. Space or Return presses it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Disabled | No highlight and no click. The tooltip still names it. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Rest, Hover, Pressed, Chosen, On, Focus, Disabled. With a menu, Menu open takes the place of On.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Tool

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Align |  | start, start |
| Opacity | State Rest, Hover, Chosen, On, Menu open or Focus | full |
|  | State Pressed | `opacity/pressed` |
|  | State Disabled | `opacity/disabled` |

#### Square

|  | When | Value |
| --- | --- | --- |
| Width | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Layout |  | row |
| Align |  | centre, centre |
| Fill | State Rest, Menu open, Focus or Disabled | none |
|  | State Hover, Pressed or Chosen | `fill/highlight` |
|  | State On | `fill/accent-highlight` |
| Radius | Size M | `radius/button-m` |
|  | Size S | `radius/button-s` |

#### Icon

*Icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Size |  | 16 |
| Colour | State Rest, Hover, Pressed, Menu open, Focus or Disabled | `ink/secondary` |
|  | State Chosen | `ink/primary` |
|  | State On | `ink/accent-strong` |
| Line width |  | 1.3 |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3, round the square |
| Line |  | `border/focus` |
| Line width |  | `line/focus` |
| Line sits |  | inside |
| Radius |  | 11 |

#### Menu arrow

Shown when Has menu Yes.

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/icon` |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Layout |  | row |
| Align |  | centre, centre |
| Fill | State not Menu open | none |
|  | State Menu open | `fill/highlight` |
| Radius |  | `radius/row` |

#### Chevron

Shown when Has menu Yes.

|  | When | Value |
| --- | --- | --- |
| Icon |  | chevron-down |
| Size |  | 13 |
| Colour | State not Menu open | `ink/tertiary` |
|  | State Menu open | `ink/primary` |
| Line width |  | 1.3 |
