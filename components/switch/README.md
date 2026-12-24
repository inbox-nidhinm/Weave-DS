<!-- Made by tools/build.py from switch.json. Change that, not this. -->

# Switch

On or off, taking effect at once.

![In light](light.png)

## When to use it

- For a setting that changes the moment it is pressed.

## When to use something else

- For a choice that waits for a Save, or any form sent with a button, use a [Checkbox](../checkbox/README.md).

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| On | No, Yes | No | Whether it is on. |
| State | Default, Hover, Focus, Disabled | Default | What is happening to it now. |

## How it looks and behaves

- In a row, its label is Label M in `ink/secondary`, and the row is 28 high.
- Hover: `fill/accent-hover` when on. Off, it does not change.
- Focus: a 1 point ring in `border/focus`, standing 2 outside.
- Disabled: the whole of it at `opacity/disabled`.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In dark

![In dark](dark.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Switch

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/switch-width` |
| Height |  | `size/switch-height` |
| Layout |  | row |
| Padding |  | 0, `space/2` |
| Align | On No | start, centre |
|  | On Yes | end, centre |
| Fill | On No | `fill/neutral` |
|  | On Yes, State not Hover | `fill/accent` |
|  | On Yes, State Hover | `fill/accent-hover` |
| Radius |  | `radius/pill` |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Knob

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/switch-knob` |
| Height |  | `size/switch-knob` |
| Fill |  | `fill/knob` |
| Shadow |  | `shadow/knob` |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius |  | `radius/pill` |
