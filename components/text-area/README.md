<!-- Made by tools/build.py from text-area.json. Change that, not this. -->

# Text area

Several lines of words.

![Options](options.png)

## When to use it

- For a message, a note, a description.

## When to use something else

- For one line, use a [Text field](../text-field/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Padding, shaded: 10 at the start, 8 at the end, 8 above and below.
- Frame: at least 72 high, 8 round. It grows with what is typed, then scrolls.
- Value: Label M, `ink/primary`, from the top.

What is inside what:

```text
Text area
└─ Value
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Value | Any words | A few lines of text, as long as they need to be. | The words typed. |
| Placeholder | Any words | Placeholder | An example of what to type, never the field’s name. |
| State | Rest, Placeholder, Focus, Disabled, Error | Rest | What is happening to it now. |

## How it looks and behaves

- At least 72 high. It grows with what is typed before it scrolls.
- Focus and Error look as they do on a [Text field](../text-field/README.md). There is no hover look.
- Disabled: the whole of it at `opacity/disabled`.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer over it | The pointer is the text cursor over the whole area, padding included. | ![text](../../cursors/text.svg)<br>text |
| Click | The area takes the keyboard in its Focus look with the caret where the click landed. Unlike a text field, nothing is selected, as long words are edited more than replaced. | ![text](../../cursors/text.svg)<br>text |
| Return | Starts a new line. Command and Return takes the words and leaves the area, as Return does in a Field. Tab or a click away takes them too. | ![text](../../cursors/text.svg)<br>text |
| Growing | The area grows a line at a time from 72 high as words are added, up to its tallest, then scrolls. The scroll bar shows only while it scrolls. | ![text](../../cursors/text.svg)<br>text |
| Escape | Puts back the words from before and leaves the area, taking nothing. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Disabled | No hover and no keyboard. The pointer stays the arrow. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 200 is only the size it is drawn at.

### Text area

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 200 |
| Height |  | hug |
| Least height |  | 72 |
| Layout |  | row |
| Padding |  | `space/8`, `space/8`, `space/8`, `space/10` |
| Align |  | start, start |
| Fill | State not Error | `fill/field` |
|  | State Error | `fill/field-danger` |
| Line | State Rest, Placeholder or Disabled | `border/field` |
|  | State Focus | `border/focus` |
|  | State Error | `ink/danger` |
| Line width | State Rest, Placeholder or Disabled | 0.5 |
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
