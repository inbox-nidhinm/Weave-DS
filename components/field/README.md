<!-- Made by tools/build.py from field.json. Change that, not this. -->

# Field

A number or another short value, with what it is at its start.

![Options](options.png)

## When to use it

- For numbers and short values in a panel, where many fields stand in columns.

## When to use something else

- For words, use a [Text field](../text-field/README.md).
- For a rough amount, use a [Slider](../slider/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Identifier: a square as wide as the field is high, 28. Shaded here.
- It holds an icon, 12, or one or two letters in Label M, `ink/tertiary`. Its tooltip names it.
- Value: Label M, `ink/primary`. Starts 30 in, whatever the identifier.
- Unit: Label M, `ink/tertiary`, 8 from the end.
- With no identifier, the value starts 10 in, as in a Text field.
- Error: a light red ground, `fill/field-danger`, and a 1 point `ink/danger` line.

What is inside what:

```text
Field
├─ Identifier
│  └─ Icon
├─ Value
└─ Unit
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Letters | Any words | X | One or two letters that say what the value is. |
| Icon | Any [icon](../../icons/README.md) |  | An icon that says it instead. |
| Value | Any words | 640 | The value. |
| Unit | Any words | px | What it is counted in. |
| Has unit | On, off | On | Shows the unit. |
| Identifier | Letters, Icon, None | Letters | What stands at the start. |
| State | Rest, Hover, Focus, Empty, Disabled, Error | Rest | What is happening to it now. |

## How it looks and behaves

- An icon or at most two letters say what the value is, never a word, in a square as wide as the field is high. So values in a column all start at the same point.
- Its full name, in one or two words, is its [Tooltip](../tooltip/README.md).
- Hover: the letters or icon turn `ink/secondary`.
- Focus: its own line turns to a 1 point `border/focus` line.
- Error: a 1 point `ink/danger` line on a light red ground, with the reason in a line under the field.
- Empty: the value in `ink/tertiary`.
- Disabled: the whole of it at `opacity/disabled`.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer over it | The pointer turns to the resize arrows over the whole field, identifier included, so it reads as a number that can be dragged. The field takes its Hover look; the identifier turns `ink/secondary`, and its tooltip names it after a moment. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| Press and let go | The field takes the keyboard in its Focus look with the whole value selected, so what is typed replaces it. A press that moves less than 3 points is still a click. | ![text](../../cursors/text.svg)<br>text |
| Press and drag | Once the pointer has moved 3 points, the value follows it: 1 for every point moved (a hundredth for seconds), up to the right and down to the left. Each step applies at once, so whatever it changes moves live, and the whole drag is one undo step. The field never takes the keyboard. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| Shift or Option while dragging | Shift moves ten times as fast. Option moves a tenth as fast, in steps a tenth as large. Either can be pressed or let go in the middle of a drag. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| The pointer while dragging | The real pointer is hidden and held where the drag began, so it never meets the screen’s edge and the drag can go on as far as the number needs. Stand-in arrows follow the mouse and come back in from the opposite edge when they leave one. Letting go shows the real pointer where the stand-in is. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| Dragging past a limit | The value stops at the last number the field takes and stays there however far the drag goes. Dragging back moves it again at once, with no distance to make up first. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| Up and Down while typing | Up raises the value by 1 (a tenth for seconds) and Down lowers it; with Shift, by 8. Each press applies at once and is its own undo step. | ![text](../../cursors/text.svg)<br>text |
| Return | Takes the value and leaves the field. The Focus look goes, nothing stays selected, and the next key pressed is a shortcut again. Return never leaves a field focused, wherever the field is. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Taking the value | Return, Tab and a click away all take the typed value. A unit is never typed, as it stands fixed at the end, but typing one is accepted. A number outside the field’s limits takes the nearest it allows; with none, the old value stays and the system beeps. The field then shows what was taken. Leaving without changing the words changes nothing, so a rounded value is never rounded again. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape | Puts back the value shown before typing and leaves the field, taking nothing. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Values that differ | Standing for several things whose values differ, the field reads Mixed. A typed number is given to every one of them. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| Disabled | No hover, no drag and no keyboard. The pointer stays the arrow. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Rest, Hover, Focus, Empty, Disabled, Error.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 100 is only the size it is drawn at.

### Field

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 100 |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/2` |
| Padding | Identifier Letters or Icon | 0, `space/8`, 0, 0 |
|  | Identifier None | 0, `space/8`, 0, `space/10` |
| Align |  | start, centre |
| Fill | State not Error | `fill/field` |
|  | State Error | `fill/field-danger` |
| Line | State Rest, Hover, Empty or Disabled | `border/field` |
|  | State Focus | `border/focus` |
|  | State Error | `ink/danger` |
| Line width | State Rest, Hover, Empty or Disabled | 0.5 |
|  | State Focus or Error | 1 |
| Line sits |  | inside |
| Radius |  | `radius/control` |
| Clips |  | yes |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Identifier

Shown when Identifier Letters or Icon.

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/control` |
| Height |  | fill |
| Layout |  | row |
| Align |  | centre, centre |

#### Identifier > Letters

Shown when Identifier Letters. Its words are *Letters*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour | State not Hover | `ink/tertiary` |
|  | State Hover | `ink/secondary` |

#### Value

Its words are *Value*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour | State not Empty | `ink/primary` |
|  | State Empty | `ink/tertiary` |

#### Unit

Turned on by *Has unit*. Its words are *Unit*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/tertiary` |

#### Identifier > Icon

Shown when Identifier Icon. *Icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Icon |  | angle |
| Size |  | 12 |
| Colour | State not Hover | `ink/tertiary` |
|  | State Hover | `ink/secondary` |
| Line width |  | 0.97 |
