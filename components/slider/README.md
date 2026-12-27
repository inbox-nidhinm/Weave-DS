<!-- Made by tools/build.py from slider.json. Change that, not this. -->

# Slider

How much, by dragging.

![Options](options.png)

## When to use it

- For an amount judged by eye: strength, volume, quality.
- M in panels and forms, with its number inside.
- S, compact, in toolbars, narrow panels and beside small buttons. It is as high as a [Switch](../switch/README.md).
- XS, ultra compact, where a thin strip is enough: a volume beside its icon, or a panel of many amounts, each with its name and number above.

## When to use something else

- For an exact number, use a [Field](../field/README.md), or a slider with a field beside it.
- For a choice of a few, use a [Segmented button](../segmented-button/README.md).
- For on and off, use a [Switch](../switch/README.md).

## Anatomy

Three times the size: M, then XS. S is built as M is.

![Anatomy](anatomy.png)

- Track: 26 high, fully round, `surface/sunken` with a 0.5 `border/control` line. As wide as its place.
- Padding, shaded: 2 on every side, so the fill’s round ends follow the track’s.
- Fill: `fill/knob` with the `shadow/knob` shadow. It is the amount and the handle in one, and never shorter than 22, a circle.
- Grip: 2 by 10 in `control/grip`, 10 from the fill’s end. It says that this end can be dragged.
- Readout: Label M in `ink/secondary`, 10 from the track’s end. It can be left out.
- S: 20 high. The least fill is 16, the grip 8 high and 7 from the fill’s end, and the number Label S, 8 from the track’s end.
- XS, its press area shaded: 28 high, 8 above and below, as the strip alone is too thin to catch.
- XS, strip: 4 high, fully round, `fill/highlight-strong`. As wide as its place.
- XS, fill: 4 high, `control/strip-fill`, up to the middle of the knob. Olive in light, white in dark.
- XS, knob: 12 round, `fill/knob` with a 1.5 edge in `control/strip-fill` and the `shadow/knob` shadow. 14 under the pointer.

What is inside what:

```text
Slider, M and S
├─ Fill
│  └─ Grip
└─ Readout
   └─ Words
Slider, XS
├─ Strip
└─ Fill
   ├─ Bar
   └─ Knob
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Value | Any words | 50% | The amount. It sets how far the fill goes and what the readout says, as a share or in its own unit. |
| Has readout | On, off | On | Shows the number inside. XS never does. |
| Size | M, S, XS | M | M is the usual one. S is compact. XS is ultra compact, a thin strip with a round knob. |
| State | Default, Hover, Focus, Disabled | Default | What is happening to it now. Hover is also how it looks while it is dragged. |

## How it looks and behaves

- It always has a name, beside it or above it, or an icon that says what it changes.
- The fill keeps its share at any width. At nothing it is still a circle, so there is something to hold.
- The part of the number that the fill reaches turns `control/text-on-fill`, and the grip gives way where it would run through the number.
- Under the pointer, and while it is dragged: the grip turns `control/text-on-fill`. At XS the knob grows to 14, and its edge and the fill turn `control/strip-fill-hover`, which is still white in dark.
- Focus: a 1 point ring in `border/focus`, standing 2 outside the track, or 2 outside the knob at XS.
- Disabled: the whole of it at `opacity/disabled`.
- The number can be in another unit, such as 12 px. Leave it out when a field beside it shows it. XS has no room for one, so it goes beside or above.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| The pointer comes over it | The grip darkens to `control/text-on-fill`. At XS the knob grows from 12 to 14, and it and the fill turn `control/strip-fill-hover`. Both take `duration/quick` (120 milliseconds) with `easing/out`, and go back the same way. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A press on the track | The fill’s end comes to the pointer at once, and a drag can go on from there. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A press beside a small one | It counts up to 4 above and below at S, and up to 8 above and below at XS, so they are as easy to catch as M. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A drag from the fill’s end | The end, or the knob, moves with the pointer from where it was held, with no jump, and goes on following outside the track until it is let go. What it changes follows at once, and one undo takes back the whole drag. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The fill reaches the readout | The part of the number on the fill turns `control/text-on-fill`, and the grip fades where it would run through the number. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| At either end | The fill stops. At the least there is still a circle, so it can be held and dragged back. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The amount goes in steps | The end goes to the nearest step while it is dragged. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| It cannot be used | It does not darken, a press does nothing, and Tab goes past it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Tab | Goes to the slider, and its focus ring shows. A press does not show the ring. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The arrow keys | Right and Up add a step, Left and Down take one away. With Shift, ten steps. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Home and End | Go to the least and to the most. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape, during a drag | The amount goes back to what it was before the drag. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Default and Hover, then Focus and Disabled.

![Every variant](every-variant.png)

### In place

As wide as the fields it stands with, and always with a name, or with icons that say what it changes.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 208 is only the size it is drawn at. At nothing the fill is as wide as it is high at M and S, and as wide as the knob at XS; the rest of the way is shared out by the value.

### Slider

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 208 |
| Height | Size M | `size/track` |
|  | Size S | `size/track-s` |
|  | Size XS | `size/strip-knob` |
| Fill | Size M or S | `surface/sunken` |
|  | Size XS | none |
| Line | Size M or S | `border/control` |
|  | Size XS | none |
| Line width | Size M or S | 0.5 |
|  | Size XS | none |
| Line sits | Size M or S | inside |
|  | Size XS | none |
| Radius | Size M or S | `radius/pill` |
|  | Size XS | none |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Strip

Shown when Size XS.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left 0, right 0, centred down |
| Height |  | `size/strip` |
| Fill |  | `fill/highlight-strong` |
| Radius |  | `radius/pill` |

#### Fill

|  | When | Value |
| --- | --- | --- |
| Placed | Size M or S | left 2, top 2, bottom 2 |
|  | Size XS | left 0, centred down |
| Width | Size M | 22, and the value’s share of the rest |
|  | Size S | 16, and the value’s share of the rest |
|  | Size XS | 12, and the value’s share of the rest |
| Height | Size M | 22 |
|  | Size S | 16 |
|  | Size XS | `size/strip` |
| Fill | Size M or S | `fill/knob` |
|  | Size XS | none |
| Radius | Size M or S | `radius/pill` |
|  | Size XS | none |
| Clips | Size M or S | yes |
|  | Size XS | no |
| Shadow | Size M or S | `shadow/knob` |
|  | Size XS | none |

#### Fill > Grip

Shown when Size M or S.

|  | When | Value |
| --- | --- | --- |
| Placed | Size M | right 10, centred down |
|  | Size S | right 7, centred down |
| Width |  | `size/grip-width` |
| Height | Size M | `size/grip-height` |
|  | Size S | `size/grip-height-s` |
| Fill | State not Hover | `control/grip` |
|  | State Hover | `control/text-on-fill` |
| Radius |  | 1 |

#### Fill > Bar

Shown when Size XS.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left 0, right 6, top 0, bottom 0 |
| Fill | State not Hover | `control/strip-fill` |
|  | State Hover | `control/strip-fill-hover` |
| Radius |  | `radius/pill` |

#### Fill > Knob

Shown when Size XS.

|  | When | Value |
| --- | --- | --- |
| Placed | State not Hover | right 0, centred down |
|  | State Hover | right -1, centred down |
| Width | State not Hover | `size/strip-knob` |
|  | State Hover | 14 |
| Height | State not Hover | `size/strip-knob` |
|  | State Hover | 14 |
| Fill |  | `fill/knob` |
| Line | State not Hover | `control/strip-fill` |
|  | State Hover | `control/strip-fill-hover` |
| Line width |  | 1.5 |
| Line sits |  | inside |
| Radius |  | `radius/pill` |
| Shadow |  | `shadow/knob` |

#### Readout

Shown when Size M or S. Turned on by *Has readout*. Its words are *Value*.

|  | When | Value |
| --- | --- | --- |
| Placed | Size M | right 10, centred down |
|  | Size S | right 8, centred down |
| Width |  | hug |
| Height |  | hug |
| Text style | Size M | `text/label/m` |
|  | Size S | `text/label/s` |
| Colour |  | `ink/secondary`, and `control/text-on-fill` where the fill is under it |
| Text align |  | right |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed | Size M or S | left -3, right -3, top -3, bottom -3 |
|  | Size XS | round the knob, 3 outside it on every side |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius |  | `radius/pill` |
