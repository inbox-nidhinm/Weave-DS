<!-- Made by tools/build.py from checkbox.json. Change that, not this. -->

# Checkbox

One of several things that can each be on.

![In light](light.png)

## When to use it

- For several choices of which any number may be on.
- For one yes or no in a form.

## When to use something else

- For a setting that takes effect at once, use a [Switch](../switch/README.md).
- For one choice out of a few, use a [Radio](../radio/README.md).

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Label | The words beside it. |
| Has label | On, off | On | Shows them. |
| On | Yes, No, Mixed | Yes | On, off, or Mixed when what it stands for is partly on. |
| State | Default, Hover, Focus, Disabled | Default | What is happening to it now. |

## How it looks and behaves

- Hover: an off box’s line turns `ink/tertiary`, an on box takes `fill/accent-hover`, and the label turns `ink/primary`.
- Focus: a 1 point ring in `border/focus`, standing 2 outside the box.
- Pressing the label works as pressing the box does.
- Disabled: the whole of it at `opacity/disabled`.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In dark

![In dark](dark.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Checkbox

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

#### Box

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/checkbox` |
| Height |  | `size/checkbox` |
| Layout |  | row |
| Align |  | centre, centre |
| Fill | On Yes or Mixed, State not Hover | `fill/accent` |
|  | On Yes or Mixed, State Hover | `fill/accent-hover` |
|  | On No | `surface/elevated` |
| Radius |  | 4 |
| Line | On Yes or Mixed | none |
|  | On No, State not Hover | `border/control` |
|  | On No, State Hover | `ink/tertiary` |
| Line width | On Yes or Mixed | none |
|  | On No | 0.5 |
| Line sits | On Yes or Mixed | none |
|  | On No | inside |

#### Box > Mark

Shown when On Yes or Mixed.

|  | When | Value |
| --- | --- | --- |
| Icon | On Yes | check |
|  | On Mixed | minus |
| Size |  | 11 |
| Colour |  | `ink/on-accent` |
| Line width |  | 1.2 |

#### Label

Turned on by *Has label*. Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour | State not Hover | `ink/secondary` |
|  | State Hover | `ink/primary` |

#### Box > Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius |  | 7 |
