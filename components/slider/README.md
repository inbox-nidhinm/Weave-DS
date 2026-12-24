<!-- Made by tools/build.py from slider.json. Change that, not this. -->

# Slider

How much, by dragging.

![In light](light.png)

## When to use it

- For an amount judged by eye: strength, volume, quality.

## When to use something else

- For an exact number, use a [Field](../field/README.md).

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Value | Any words | 50% | The amount, as words. |
| State | Default, Focus, Disabled | Default | What is happening to it now. |

## How it looks and behaves

- The value is a pill that fills the track from the left, with a small grip near its end that says it drags.
- The readout stands at the right and turns `control/text-on-fill` once the fill reaches it.
- Focus: a 1 point ring in `border/focus`, standing 2 outside. The arrow keys then move the value.
- Disabled: the whole of it at `opacity/disabled`.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In dark

![In dark](dark.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 208 is only the size it is drawn at. The fill is as wide as the value says; 110 is the example, 50%.

### Slider

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 208 |
| Height |  | `size/track` |
| Fill |  | `surface/sunken` |
| Line |  | `border/control` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius |  | `radius/pill` |
| Clips | State Default or Disabled | yes |
|  | State Focus | none |
| Opacity | State Default or Focus | full |
|  | State Disabled | `opacity/disabled` |

#### Fill

|  | When | Value |
| --- | --- | --- |
| Placed |  | left 2, top 2, bottom 2 |
| Width |  | as far as the value says |
| Fill |  | `fill/knob` |
| Radius |  | `radius/pill` |
| Clips |  | yes |
| Shadow |  | `shadow/knob` |

#### Fill > Grip

|  | When | Value |
| --- | --- | --- |
| Placed |  | right 10, centred down |
| Width |  | `size/grip-width` |
| Height |  | `size/grip-height` |
| Fill |  | `control/grip` |
| Radius |  | 1 |

#### Value

Its words are *Value*.

|  | When | Value |
| --- | --- | --- |
| Placed |  | right 10, centred down |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/secondary` |
| Text align |  | right |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius |  | `radius/pill` |
