<!-- Made by tools/build.py from key-cap.json. Change that, not this. -->

# Key cap

Shows the key that does the same thing.

![Options](options.png)

## When to use it

- At the end of an item in a [Menu](../menu/README.md), for its shortcut.
- In a list of shortcuts, at the end of each row.
- In a sentence, as a [Key hint](../key-hint/README.md).
- In a [Tooltip](../tooltip/README.md), after the control’s name.
- Gesture, in the same list, for what the mouse does: click, drag, scroll.

## When to use something else

- Not in a button or a field. The key of a control goes in its [Tooltip](../tooltip/README.md).
- To mark or count something, use a [Badge](../badge/README.md).
- For something to press, use a [Button](../button/README.md). A key cap is only a label.

## Anatomy

Four times the size.

![Anatomy](anatomy.png)

- Cap: 22 high and at least 22 wide, 6 round, `fill/highlight` with a 0.5 `border/hairline` line.
- Padding, shaded: 6 at each side. A cap with one letter keeps the least width, so it is square.
- Key: Label Key, 9 on 12, in `ink/secondary-strong`. One cap holds the whole shortcut.
- Small, for text and tooltips: 18 high and at least 18 wide, 4 round and 4 in at each side. Its key is the same size.
- On a dark ground: `fill/key-on-dark`, `border/key-on-dark` and `ink/on-accent`, the same in light and dark.

What is inside what:

```text
Key cap
└─ Key
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Key | Any words | R | The key or the whole shortcut, in the Key kind. |
| Word | Any words | drag | What the mouse does, in lower case, in the Gesture kind. |
| Kind | Key, Gesture | Key | Key for a key on the keyboard, on a cap. Gesture for what the mouse does, a word with no cap. |
| Size | M, S | M | M in menus and lists of shortcuts. S in text and tooltips. Only for the Key kind. |
| Ground | Page, Dark | Page | What it stands on. Page for a page, a card or a menu. Dark for what is dark in both light and dark, such as a tooltip. Only for the Key kind. |

## How it looks and behaves

- A whole shortcut sits on one cap: ⇧⌘E, not three caps.
- Modifiers come first, in the Mac’s order: ⌃ ⌥ ⇧ ⌘.
- Return, Space, Tab and Esc are written out. Delete and the arrows are signs: ⌫ ↑ ↓.
- Side by side, they stand 6 (space/6) apart. Two caps are two shortcuts. A cap and a word are done together: ⌥ drag.
- In a menu it stands 3 (space/3) from the right of its row, the same as above and below: the row is 28 high (size/control) and the cap 22. A row that ends in words, a tick or an arrow keeps 8 (space/8).
- While its row in a menu is lit, its two right corners are 5 (radius/key-inner), the row’s 8 less those 3, so they follow the row’s corners. They ease there and back with the row.
- In a list of shortcuts the rows have no ground of their own, so the keys end level at the right edge.
- In a sentence it is the small one, 4 (space/4) from the words on each side. It is as high as a line of Body M, so the lines do not move apart.
- In a tooltip it is the small one for a dark ground, 6 (space/6) after the name and 3 (space/3) from the top, the end and the foot. Its two right corners are 3 (radius/key-tooltip), the tooltip’s 6 less those 3.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer comes onto a cap | Nothing of its own. The row it sits on takes the hover and the press. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Its key is pressed | The command runs. The cap stays as it is: it does not light or move. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Its row cannot be used | The cap fades with the row, to 40% (opacity/disabled). | ![arrow](../../cursors/arrow.svg)<br>arrow |
| There is no key for it | No cap, and no empty space kept for one. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In place

At the end of its row in a menu or a list, in line in a sentence, after the name in a tooltip. Where it meets an edge it is 3 in, the same on every side.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Key cap

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height | Kind Key, Size M | `size/key-cap` |
|  | Kind Key, Size S | `size/key-cap-s` |
|  | Kind Gesture | `size/key-cap` |
| Least width | Kind Key, Size M | `size/key-cap` |
|  | Kind Key, Size S | `size/key-cap-s` |
|  | Kind Gesture | none |
| Layout |  | row |
| Padding | Kind Key, Size M | 0, `space/6` |
|  | Kind Key, Size S | 0, `space/4` |
|  | Kind Gesture | none |
| Align |  | centre, centre |
| Fill | Kind Key, Ground Page | `fill/highlight` |
|  | Kind Key, Ground Dark | `fill/key-on-dark` |
|  | Kind Gesture | none |
| Line | Kind Key, Ground Page | `border/hairline` |
|  | Kind Key, Ground Dark | `border/key-on-dark` |
|  | Kind Gesture | none |
| Line width | Kind Key | 0.5 |
|  | Kind Gesture | none |
| Line sits | Kind Key | inside |
|  | Kind Gesture | none |
| Radius | Kind Key, Size M | `radius/key` |
|  | Kind Key, Size S | `radius/key-s` |
|  | Kind Gesture | none |

#### Key

Shown when Kind Key. Its words are *Key*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/key` |
| Colour | Ground Page | `ink/secondary-strong` |
|  | Ground Dark | `ink/on-accent` |

#### Word

Shown when Kind Gesture. Its words are *Word*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/tertiary` |
