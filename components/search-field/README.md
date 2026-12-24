<!-- Made by tools/build.py from search-field.json. Change that, not this. -->

# Search field

Finds things as it is typed in.

![Options](options.png)

## When to use it

- Over a list, a menu or a library, narrowing it with every letter.

## When to use something else

- For choosing one thing from a list and keeping it, use a [Combo box](../combo-box/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Identifier: the search icon, 12, in a square as wide as the field is high. Shaded here.
- Words: Label M, 2 after the square. Empty, it says Search in `ink/tertiary`.
- Clear: a 13 cross in `ink/secondary`, 8 from the end, only while there are words.

What is inside what:

```text
Search field
├─ Identifier
│  └─ Icon
├─ Value
└─ Clear
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Value | Any words | launch | The words typed. |
| Placeholder | Any words | Search | What it says while empty. |
| State | Empty, Hover, Focus, Filled, Disabled | Empty | What is happening to it now. |

## How it looks and behaves

- The search icon stands in a square as wide as the field is high, as the letters do in a [Field](../field/README.md).
- With words in it, a cross at the end clears them. Escape clears them too.
- Hover: the search icon turns `ink/secondary`.
- Focus: its own line turns to a 1 point `border/focus` line.
- Disabled: the whole of it at `opacity/disabled`.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer over it | The pointer is the text cursor over the field. Under the pointer the search icon turns `ink/secondary`. | ![text](../../cursors/text.svg)<br>text |
| Click | The field takes the keyboard in its Focus look, with any words in it selected. | ![text](../../cursors/text.svg)<br>text |
| Typing | What it searches narrows with every letter, with no need to press Return. The clear cross appears with the first letter. | ![text](../../cursors/text.svg)<br>text |
| Up and Down | When the results are a list, Up and Down move the highlight through it while the field keeps the keyboard; Return takes the highlighted result. | ![text](../../cursors/text.svg)<br>text |
| The clear cross | Empties the field and keeps the keyboard in it. The pointer is the arrow over the cross. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape | With words in the field, clears them. Pressed again on an empty field, leaves it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Disabled | No hover and no keyboard. The pointer stays the arrow. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 200 is only the size it is drawn at.

### Search field

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 200 |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/2` |
| Padding |  | 0, `space/8`, 0, 0 |
| Align |  | start, centre |
| Fill |  | `fill/field` |
| Line | State not Focus | `border/field` |
|  | State Focus | `border/focus` |
| Line width | State not Focus | 0.5 |
|  | State Focus | 1 |
| Line sits |  | inside |
| Radius |  | `radius/control` |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Identifier

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/control` |
| Height |  | `size/control` |
| Layout |  | row |
| Align |  | centre, centre |

#### Identifier > Icon

|  | When | Value |
| --- | --- | --- |
| Icon |  | search |
| Size |  | 12 |
| Colour | State not Hover | `ink/tertiary` |
|  | State Hover | `ink/secondary` |
| Line width |  | 0.97 |

#### Placeholder

Shown when State Empty, Hover or Disabled. Its words are *Placeholder*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/tertiary` |

#### Value

Shown when State Focus or Filled. Its words are *Value*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### Clear

Shown when State Focus or Filled.

|  | When | Value |
| --- | --- | --- |
| Icon |  | close |
| Size |  | 13 |
| Colour |  | `ink/secondary` |
| Line width |  | 1.06 |
