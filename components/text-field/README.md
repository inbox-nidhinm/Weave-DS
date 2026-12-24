<!-- Made by tools/build.py from text-field.json. Change that, not this. -->

# Text field

One line of words.

![Options](options.png)

## When to use it

- For a name, an email, a title: anything short, typed freely.

## When to use something else

- For several lines, use a [Text area](../text-area/README.md).
- For a number, use a [Field](../field/README.md).
- For one of a list, use a [Combo box](../combo-box/README.md) or a [Menu field](../menu-field/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Padding, shaded: 10 at the start, 8 at the end.
- Frame: 28 high, 8 round, `fill/field` with a 0.5 `border/field` line.
- Value: Label M, `ink/primary`, as wide as the field allows.
- Placeholder: an example in `ink/tertiary`, never the field’s name.
- Error: a light red ground, `fill/field-danger`, and a 1 point `ink/danger` line.

What is inside what:

```text
Text field
└─ Value
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Value | Any words | Text | The words typed. |
| Placeholder | Any words | Placeholder | An example of what to type, never the field’s name. |
| State | Rest, Placeholder, Hover, Focus, Disabled, Error | Rest | What is happening to it now. |

## How it looks and behaves

- Its name stands above or beside it, in a [Form field](../form-field/README.md).
- Hover: the line turns `ink/tertiary`.
- Focus: its own line turns to a 1 point `border/focus` line.
- Error: a 1 point `ink/danger` line on a light red ground, with the reason in a line under the field.
- Disabled: the whole of it at `opacity/disabled`.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer over it | The pointer is the text cursor over the whole field. The field takes its Hover look: its line turns `ink/tertiary`. | ![text](../../cursors/text.svg)<br>text |
| Click | The field takes the keyboard in its Focus look with all its words selected, so what is typed replaces them. A second click places the caret. | ![text](../../cursors/text.svg)<br>text |
| Typing | Words are edited as in any text field. Nothing is applied until the words are taken. The placeholder goes with the first letter. | ![text](../../cursors/text.svg)<br>text |
| Return | Takes the words and leaves the field, as in a Field: the Focus look goes, nothing stays selected, and the next key pressed is a shortcut again. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Tab or a click away | Takes the words too. Leaving with the words as they were changes nothing. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape | Puts back the words from before and leaves the field, taking nothing. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Error | The light red ground and the reason under the field stay while the words are edited, and clear once words that can be used are taken. | ![text](../../cursors/text.svg)<br>text |
| Disabled | No hover and no keyboard. The pointer stays the arrow. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 200 is only the size it is drawn at.

### Text field

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 200 |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/6` |
| Padding |  | 0, `space/8`, 0, `space/10` |
| Align |  | start, centre |
| Fill | State not Error | `fill/field` |
|  | State Error | `fill/field-danger` |
| Line | State Rest, Placeholder or Disabled | `border/field` |
|  | State Hover | `ink/tertiary` |
|  | State Focus | `border/focus` |
|  | State Error | `ink/danger` |
| Line width | State Rest, Placeholder, Hover or Disabled | 0.5 |
|  | State Focus or Error | 1 |
| Line sits |  | inside |
| Radius |  | `radius/control` |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Value

Shown when State not Placeholder. Its words are *Value*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### Placeholder

Shown when State Placeholder. Its words are *Placeholder*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/tertiary` |
