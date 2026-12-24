<!-- Made by tools/build.py from menu-field.json. Change that, not this. -->

# Menu field

Opens a menu of choices.

![Options](options.png)

## When to use it

- For one choice out of a list short enough to scan.

## When to use something else

- For a long list, use a [Combo box](../combo-box/README.md), which narrows as it is typed in.
- For up to five choices worth seeing at once, use a [Segmented button](../segmented-button/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Chevron: 16, `ink/secondary`, 8 from the end. Shaded here.
- Value: Label M, `ink/primary`, 10 in.
- Field style: `fill/field`, 8 round, a 0.5 `border/field` line.
- Pill style: no fill, a 0.5 `border/control` line.

What is inside what:

```text
Menu field
├─ Value
└─ Chevron
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Value | Any words | Option | The choice in use. |
| Style | Field, Pill | Field | Field, to stand among other fields. Pill, to stand on its own or among buttons. |
| State | Default, Hover, Focus, Disabled | Default | What is happening to it now. |

## How it looks and behaves

- Its menu looks as the list of a [Combo box](../combo-box/README.md) does. The menu has no page of its own yet.
- Hover: `fill/highlight`, laid over the field’s own fill.
- Focus, and while its menu is open: a 1 point `border/focus` line.
- Disabled: the whole of it at `opacity/disabled`.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer over it | The pointer stays the arrow: this is a control that is pressed, not typed in. The field takes its Hover look. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Press | Opens its menu just under the field, at least as wide as it, with the value in use ticked. The field keeps its Focus look while the menu is open. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Choosing | Rows light under the pointer. A click on one takes it, closes the menu and applies at once. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Keys | With the field focused, Space, Return or Down opens the menu. Up and Down move the highlight, Return takes it, and a letter jumps to the first choice that starts with it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape or a click outside | Closes the menu and changes nothing. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Disabled | No hover and no menu. The pointer stays the arrow. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Default, Hover, Focus, Disabled.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 140 is only the size it is drawn at.

### Menu field

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 140 |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/6` |
| Padding |  | 0, `space/8`, 0, `space/10` |
| Align |  | start, centre |
| Fill | Style Field, State not Hover | `fill/field` |
|  | Style Field, State Hover | `fill/field` + `fill/highlight` |
|  | Style Pill, State not Hover | none |
|  | Style Pill, State Hover | `fill/highlight` |
| Line | Style Field, State not Focus | `border/field` |
|  | State Focus | `border/focus` |
|  | Style Pill, State not Focus | `border/control` |
| Line width | State not Focus | 0.5 |
|  | State Focus | 1 |
| Line sits |  | inside |
| Radius | Style Field | `radius/control` |
|  | Style Pill | `radius/pill` |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Value

Its words are *Value*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/primary` |

#### Chevron

|  | When | Value |
| --- | --- | --- |
| Icon |  | chevron-down |
| Size |  | 16 |
| Colour |  | `ink/secondary` |
| Line width |  | 1.3 |
