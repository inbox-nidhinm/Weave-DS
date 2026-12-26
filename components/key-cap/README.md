<!-- Made by tools/build.py from key-cap.json. Change that, not this. -->

# Key cap

Shows the key that does the same thing.

![Options](options.png)

## When to use it

- At the end of an item in a [Menu](../menu/README.md), for its shortcut.
- In a list of shortcuts, at the end of each row.
- Gesture, in the same list, for what the mouse does: click, drag, scroll.

## When to use something else

- In a [Tooltip](../tooltip/README.md) the key is plain words after the name: Export (⌘E).
- To mark or count something, use a [Badge](../badge/README.md).
- For something to press, use a [Button](../button/README.md). A key cap is only a label.

## Anatomy

Four times the size.

![Anatomy](anatomy.png)

- Cap: 22 high and at least 22 wide, 6 round, `fill/highlight` with a 0.5 `border/hairline` line.
- Padding, shaded: 6 at each side. A cap with one letter keeps the least width, so it is square.
- Key: Label S in `ink/secondary-strong`. One cap holds the whole shortcut.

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

## How it looks and behaves

- A whole shortcut sits on one cap: ⇧⌘E, not three caps.
- Modifiers come first, in the Mac’s order: ⌃ ⌥ ⇧ ⌘.
- Return, Space, Tab and Esc are written out. Delete and the arrows are signs: ⌫ ↑ ↓.
- Side by side, they stand 6 (space/6) apart. Two caps are two shortcuts. A cap and a word are done together: ⌥ drag.
- In a menu it stands 3 (space/3) from the right of its row, the same as above and below: the row is 28 high (size/control) and the cap 22. A row that ends in words, a tick or an arrow keeps 8 (space/8).
- While its row in a menu is lit, its two right corners are 5 (radius/key-inner), the row’s 8 less those 3, so they follow the row’s corners. They ease there and back with the row.
- In a list of shortcuts the rows have no ground of their own, so the keys end level at the right edge.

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

Always at the end of its row. In a menu, 3 in from the right, the same as above and below.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Key cap

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | `size/key-cap` |
| Least width | Kind Key | `size/key-cap` |
|  | Kind Gesture | none |
| Layout |  | row |
| Padding | Kind Key | 0, `space/6` |
|  | Kind Gesture | none |
| Align |  | centre, centre |
| Fill | Kind Key | `fill/highlight` |
|  | Kind Gesture | none |
| Line | Kind Key | `border/hairline` |
|  | Kind Gesture | none |
| Line width | Kind Key | 0.5 |
|  | Kind Gesture | none |
| Line sits | Kind Key | inside |
|  | Kind Gesture | none |
| Radius | Kind Key | `radius/key` |
|  | Kind Gesture | none |

#### Key

Shown when Kind Key. Its words are *Key*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/secondary-strong` |

#### Word

Shown when Kind Gesture. Its words are *Word*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/tertiary` |
