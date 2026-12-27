<!-- Made by tools/build.py from tooltip.json. Change that, not this. -->

# Tooltip

Names a control when the pointer rests on it.

![Options](options.png)

## When to use it

- On every control with no name beside it: an icon button, a number field.
- With the control’s key after its name, on a [Key cap](../key-cap/README.md), where it has one.

## When to use something else

- It is not for help, errors or anything that has to be pressed. Help and errors go under a [Form field](../form-field/README.md).
- A control with its name beside it has none, unless it has a key to give.

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Tail, shaded: 10 wide and 5 high, always towards the control. 14 from the end in Start and End.
- Body: 24 high, `radius/tooltip` corners, `surface/tooltip` with a 0.5 `border/hairline` line.
- Padding: 8 at the sides, 5 above and below.
- Words: Label M, `ink/on-accent`. One or two words.
- Key cap, where there is a key: the small one for dark grounds, 6 after the words. 3 from the top, end and foot, its end corners 3.
- The same dark in light and dark, with no shadow.

What is inside what:

```text
Tooltip
├─ Tail
│  ├─ Shape
│  └─ Line
└─ Body
   ├─ Words
   └─ Key cap
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Words | Any words | Width | What the control is, in one or two words, never an explanation. |
| Side | Below, Above | Below | Below the control, or above it when there is no room below. |
| Align | Centre, Start, End | Centre | Where the tail stands. Centre for most controls. Start for a field with a longer name, so tooltip and field start together. End for a control near the right edge. |
| Has key | No, Yes | No | Yes when the control has a key that does the same thing. It stands on a cap after the words. |
| Key | Any words | ⌘E | The key or the whole shortcut, when it has one. |

## How it looks and behaves

- With a key it is as high as without one. The cap is 18 high, 3 in from the top, the end and the foot, and its right corners are 3 (radius/key-tooltip), the tooltip’s 6 less those 3.
- One cap holds the whole shortcut. A control with no key has no cap, and no empty space kept for one.
- It stands 2 (space/2) from the control and at least 4 (space/4) inside the window.
- It is the same dark in light and dark, with no shadow.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer comes onto a control | Nothing at first. After half a second (delay/tooltip) the tooltip fades in over 120 milliseconds (duration/quick). A pointer only passing over a control shows nothing. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer leaves the control | The tooltip goes at once, with no fade. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| On to the next control | With one tooltip showing, the next control’s shows at once, with no wait and no fade, if the pointer reaches it within half a second. After longer than that, the wait starts again. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A press, a key or a scroll | The tooltip goes at once and stays away until the pointer has left the control and come back. Before it has shown, any of these stops it from coming. The next control then waits its own half second. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A number field | The pointer anywhere on the field shows its name, with the tail on the identifier. Pressing to type or drag puts it away, as any press does. | ![resize-horizontal](../../cursors/resize-horizontal.svg)<br>resize-horizontal |
| A control inside another | Only one tooltip shows at a time: the one for the control the pointer came onto last. A field’s always comes before that of whatever it sits in. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Its words change | If the name changes by itself while the tooltip shows, such as Pause to Play when the video ends, the new words show at once. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Near an edge | It goes above the control when it would come nearer than 4 to the bottom of the window or the screen. At the sides it slides to stay 4 inside, and the tail keeps to the control, never nearer than 11 to the tooltip’s own end. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer on the tooltip | It takes no press and no hover. Both go through to whatever is under it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Moving by keyboard | Tab onto a control shows no tooltip. A screen reader reads its words out instead. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Leaving the window | Going to another window or app, or closing the window, puts it away at once. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Centre, Start, End.

![Every variant](every-variant.png)

### On a control

Always 2 from the control.

![On a control](on-a-control.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Tooltip

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | column |
| Align | Align Centre | start, centre |
|  | Align Start | start, start |
|  | Align End | start, end |

#### Tail

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/control` |
| Height |  | 5 |

#### Tail > Shape

|  | When | Value |
| --- | --- | --- |
| Placed | Side Below | left 9, top 0.47 |
|  | Side Above | left 9, top -1 |
| Width |  | 10 |
| Height |  | 5.53 |
| Fill |  | `surface/tooltip` |

#### Tail > Line

|  | When | Value |
| --- | --- | --- |
| Placed | Side Below | left 9.6, top 0.47 |
|  | Side Above | left 9.6, top -0.25 |
| Width |  | 8.8 |
| Height |  | 4.78 |
| Line |  | `border/hairline` |
| Line width |  | 0.5 |
| Line sits |  | centre |

#### Body

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | 24 |
| Layout |  | row |
| Gap |  | `space/6` |
| Padding | Has key No | 0, `space/8` |
|  | Has key Yes | 0, `space/3`, 0, `space/8` |
| Align |  | start, centre |
| Fill |  | `surface/tooltip` |
| Line |  | `border/hairline` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius |  | `radius/tooltip` |

#### Body > Words

Its words are *Words*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/on-accent` |

#### Body > Key cap

Shown when Has key Yes. Its words are *Key*. A [Key cap](../key-cap/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Key |
| Its Size |  | S |
| Its Ground |  | Dark |
| Width |  | hug |
| Height |  | `size/key-cap-s` |
| Radius |  | `radius/key-s`, `radius/key-tooltip`, `radius/key-tooltip`, `radius/key-s` |
