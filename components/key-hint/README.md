<!-- Made by tools/build.py from key-hint.json. Change that, not this. -->

# Key hint

Names a key in the middle of a sentence.

![Options](options.png)

## When to use it

- In help and other running words, where a key does the thing being told about.
- Under a heading when a search finds nothing: Press Esc to clear the search.
- In a paragraph, with more than one key if it needs them.

## When to use something else

- At the end of a menu item, use a [Key cap](../key-cap/README.md) alone.
- For a control’s own key, use a [Tooltip](../tooltip/README.md).
- It is not pressed, so it does not stand in for a [Button](../button/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Words: Body M, or Label M in the small size, in `ink/secondary`.
- Key cap: the small one, 18 high, as high as a line of Body M, so lines do not move apart.
- Gaps, shaded: 4 on each side of the cap, about the width of a space.

What is inside what:

```text
Key hint
├─ Before
├─ Key cap
└─ After
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Before | Any words | Press | The words before the key. |
| Key | Any words | ⌘K | The key or the whole shortcut. |
| After | Any words | to search | The words after the key. |
| Has before | On, off | On | Off when the sentence starts with the key. |
| Has after | On, off | On | Off when the sentence ends with the key. |
| Size | M, S | M | M in body text. S in small text, on one line. |

## How it looks and behaves

- The cap stands in its line like a word, with 4 (space/4) in place of the space on each side of it.
- The lines of a paragraph stay as far apart as without it.
- One cap holds the whole shortcut, written as on any [Key cap](../key-cap/README.md).

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer comes onto it | Nothing. The words and the cap are only read. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Its key is pressed | The command runs. The cap stays as it is: it does not light or move. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The line is too narrow | The words wrap as usual. The cap moves to the next line whole, and is never broken in two. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| It is read aloud | A screen reader reads it as one sentence, with the key’s full name: Press Command K to search. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In place

The cap sits in its line like a word. The lines of a paragraph stay as far apart as without it.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Key hint

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/4` |
| Align |  | start, centre |

#### Before

Turned on by *Has before*. Its words are *Before*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | Size M | `text/body/m` |
|  | Size S | `text/label/m` |
| Colour |  | `ink/secondary` |

#### Key cap

Its words are *Key*. A [Key cap](../key-cap/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Key |
| Its Size |  | S |
| Its Ground |  | Page |
| Width |  | hug |
| Height |  | `size/key-cap-s` |

#### After

Turned on by *Has after*. Its words are *After*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | Size M | `text/body/m` |
|  | Size S | `text/label/m` |
| Colour |  | `ink/secondary` |
