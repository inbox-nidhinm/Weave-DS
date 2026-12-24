<!-- Made by tools/build.py from form-field.json. Change that, not this. -->

# Form field

A field with its name, and a line of help or the reason it cannot be used.

![Options](options.png)

## When to use it

- For every field in a form or a panel that needs its name in words.

## When to use something else

- In a tight panel of numbers, a [Field](../field/README.md) with letters at its start needs no name beside it.

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Gaps, shaded: the name 6 above the control, the help 6 below it.
- Label: the name, Label M, `ink/primary`. Beside the control in a panel: a column 58 wide, 8 apart.
- Control: a Text field here; any field, menu field or text area fits.
- Help: Label S, `ink/tertiary`, starting where the field’s words start. An error takes its place, in `ink/danger`.

What is inside what:

```text
Form field
├─ Label
├─ Control
└─ Help line
   └─ Help
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Label | The field’s name. |
| Help | Any words | A line of help. | A line of help. |
| Error | Any words | Why it cannot be used. | Why what was entered cannot be used. |
| Layout | Stacked, Beside | Stacked | Stacked, with the name above, in a form. Beside, with the name in a column 58 wide, in a panel. |
| State | Default, Help, Error | Default | Whether it shows help, an error, or neither. |

## How it looks and behaves

- The control is a [Text field](../text-field/README.md) by default. Any field, menu field or text area can stand in its place.
- The error takes the help’s place, with the control in its own error state.
- The line under the control starts where the control’s words start, not at its edge.
- A field that may be left empty says Optional in its help. Nothing marks the ones that must be filled.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Click on the name | Gives its control the keyboard, just as a click in the control does. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer over the control | The control’s own pointer: the text cursor for words, the resize arrows for a number, the arrow for a menu. | ![text](../../cursors/text.svg)<br>text |
| Tab | Moves to the next form field in reading order, Shift and Tab to the one before, each with its words selected. | ![text](../../cursors/text.svg)<br>text |
| Showing an error | The reason replaces the help once the field is left or the form is sent, never while the first words are still being typed. It clears as soon as what is in the control can be used. | ![text](../../cursors/text.svg)<br>text |
| Help | Always shown under the control; it never moves or hides while typing. | ![text](../../cursors/text.svg)<br>text |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Default, Help, Error.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 200 and 266 are only the sizes it is drawn at.

### Form field

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Layout Stacked | 200 |
|  | Layout Beside | 266 |
| Height |  | hug |
| Layout | Layout Stacked | column |
|  | Layout Beside | row |
| Gap | Layout Stacked | `space/6` |
|  | Layout Beside | `space/8` |
| Align |  | start, start |

#### Label

Shown when Layout Stacked. Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### Control

Shown when Layout Stacked. A [Text field](../text-field/README.md).

|  | When | Value |
| --- | --- | --- |
| Its State | State Default or Help | Rest |
|  | State Error | Error |
| Width |  | fill |
| Height |  | `size/control` |

#### Help line

Shown when Layout Stacked, State Help or Error.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Padding | State Help | 0, 0, 0, 10.5 |
|  | State Error | 0, 0, 0, 11 |
| Align |  | start, start |

#### Help line > Help

Shown when Layout Stacked, State Help. Its words are *Help*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/tertiary` |

#### Help line > Error

Shown when Layout Stacked, State Error. Its words are *Error*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/danger` |

#### Label box

Shown when Layout Beside.

|  | When | Value |
| --- | --- | --- |
| Width |  | `width/label` |
| Height |  | `size/panel-row` |
| Layout |  | row |
| Align |  | start, centre |

#### Label box > Label

Shown when Layout Beside. Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### Column

Shown when Layout Beside.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap |  | `space/6` |
| Align |  | start, start |

#### Column > Control

Shown when Layout Beside. A [Text field](../text-field/README.md).

|  | When | Value |
| --- | --- | --- |
| Its State | State Default or Help | Rest |
|  | State Error | Error |
| Width |  | fill |
| Height |  | `size/control` |

#### Column > Help line

Shown when Layout Beside, State Help or Error.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Padding | State Help | 0, 0, 0, 10.5 |
|  | State Error | 0, 0, 0, 11 |
| Align |  | start, start |

#### Column > Help line > Help

Shown when Layout Beside, State Help. Its words are *Help*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/tertiary` |

#### Column > Help line > Error

Shown when Layout Beside, State Error. Its words are *Error*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/danger` |
