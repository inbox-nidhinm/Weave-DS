<!-- Made by tools/build.py from radio.json. Change that, not this. -->

# Radio

One choice out of a few, all of them in view.

![In light](light.png)

## When to use it

- For two to five choices in a form, each on its own row.

## When to use something else

- For on or off, use a [Switch](../switch/README.md).
- For more than five choices, use a [Menu field](../menu-field/README.md).

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Option | The words beside it. |
| On | Yes, No | Yes | Whether it is the one chosen. |
| State | Default, Hover, Focus, Disabled | Default | What is happening to it now. |

## How it looks and behaves

- One in a group is always chosen, and choosing another takes the choice from it.
- Hover: the line turns `ink/tertiary`, a chosen circle takes `fill/accent-hover`, and the label turns `ink/primary`.
- Focus: a 1 point ring in `border/focus`, standing 2 outside the circle. The arrow keys then move the choice.
- Disabled: the whole of it at `opacity/disabled`.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In dark

![In dark](dark.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Radio

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | `size/panel-row` |
| Layout |  | row |
| Gap |  | `space/8` |
| Align |  | start, centre |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Circle

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/checkbox` |
| Height |  | `size/checkbox` |
| Fill | On Yes, State not Hover | `fill/accent` |
|  | On Yes, State Hover | `fill/accent-hover` |
|  | On No | `surface/elevated` |
| Radius |  | `radius/pill` |
| Line | On Yes | none |
|  | On No, State not Hover | `border/control` |
|  | On No, State Hover | `ink/tertiary` |
| Line width | On Yes | none |
|  | On No | 0.5 |
| Line sits | On Yes | none |
|  | On No | inside |

#### Circle > Dot

Shown when On Yes.

|  | When | Value |
| --- | --- | --- |
| Placed |  | centred across, centred down |
| Width |  | 6 |
| Height |  | 6 |
| Fill |  | `fill/knob` |

#### Label

Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour | State not Hover | `ink/secondary` |
|  | State Hover | `ink/primary` |

#### Circle > Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius |  | `radius/pill` |
