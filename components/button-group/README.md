<!-- Made by tools/build.py from button-group.json. Change that, not this. -->

# Button group

Two to four buttons that belong together, in a row or a stack: spaced apart, or joined with a small gap.

![Options](options.png)

## When to use it

- Spaced, for actions that sit together: Cancel and Save.
- Joined, for actions of one kind on one thing: copy, link, delete.

## When to use something else

- For a choice, where one stays chosen, use a [Segmented button](../segmented-button/README.md).

## Anatomy

Twice the size.

![Anatomy](anatomy.png)

- Gaps, shaded: joined buttons stand 2 apart. A spaced group keeps 8.
- Each part is a Button: change its kind, words and icons on the button itself.
- Joined: the corners where buttons meet are small; the two outer ends keep the shape.
- Row or Stack, two to four buttons, in any of the five sizes.
- Focus: in a joined group, the group’s Focus options show it, not the button’s own.

What is inside what:

```text
Button group
├─ Holder 1
│  └─ Button 1
├─ Holder 2
│  └─ Button 2
└─ Holder 3
   └─ Button 3
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Focus first | On, off | Off | Shows the focus ring on the first button of a joined group. |
| Focus second | On, off | Off | The same, on the second. |
| Focus third | On, off | Off | The same, on the third. |
| Focus fourth | On, off | Off | The same, on the fourth. |
| Type | Spaced, Joined | Spaced | Spaced keeps a gap between the buttons. Joined sets them 2 apart with small corners where they meet. |
| Direction | Row, Stack | Row | Side by side, or one over another. In a stack every button takes the full width. |
| Size | XS, S, M, L, XL | M | The size of every button in it. |
| Shape | Pill, Rounded | Pill | The shape of every button in it. |
| Buttons | 2, 3, 4 | 2 | How many. |

## How it looks and behaves

- Each part is a [Button](../button/README.md). Its kind, words and icons are its own; the kinds in the values below are only examples.
- Joined: the corners where buttons meet are 4 round (radius/split), and the two outer ends keep the shape.
- In a joined group the focus ring follows each button’s own corners, standing 1 outside it so it fits the gap. In a spaced group it is the Button’s own ring.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: two, three and four buttons.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Button group

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Direction Row | hug |
|  | Direction Stack, Size XS | 160 |
|  | Direction Stack, Size S | 180 |
|  | Direction Stack, Size M | 200 |
|  | Direction Stack, Size L | 240 |
|  | Direction Stack, Size XL | 280 |
| Height |  | hug |
| Layout | Direction Row | row |
|  | Direction Stack | column |
| Gap | Type Spaced, Size XS | `space/6` |
|  | Type Spaced, Size S or M | `space/8` |
|  | Type Spaced, Size L or XL | `space/12` |
|  | Type Joined | `space/2` |
| Align |  | start, start |

#### Button 1

Shown when Type Spaced. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind | Direction Row | Outline |
|  | Direction Stack | Primary dark |
| Its Size |  | The Button group’s own Size |
| Its Shape |  | The Button group’s own Shape |
| Its State |  | Default |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height | Size XS | `size/button-xs` |
|  | Size S | `size/button-s` |
|  | Size M | `size/button-m` |
|  | Size L | `size/button-l` |
|  | Size XL | `size/button-xl` |

#### Button 2

Shown when Type Spaced. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind | Direction Row, Buttons 2 | Primary dark |
|  | Buttons 3 or 4 | Outline |
|  | Direction Stack, Buttons 2 | Outline |
| Its Size |  | The Button group’s own Size |
| Its Shape |  | The Button group’s own Shape |
| Its State |  | Default |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height | Size XS | `size/button-xs` |
|  | Size S | `size/button-s` |
|  | Size M | `size/button-m` |
|  | Size L | `size/button-l` |
|  | Size XL | `size/button-xl` |

#### Button 3

Shown when Type Spaced, Buttons 3 or 4. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind | Direction Row, Buttons 3 | Primary dark |
|  | Buttons 4 | Outline |
|  | Direction Stack, Buttons 3 | Outline |
| Its Size |  | The Button group’s own Size |
| Its Shape |  | The Button group’s own Shape |
| Its State |  | Default |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height | Size XS | `size/button-xs` |
|  | Size S | `size/button-s` |
|  | Size M | `size/button-m` |
|  | Size L | `size/button-l` |
|  | Size XL | `size/button-xl` |

#### Button 4

Shown when Type Spaced, Buttons 4. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind | Direction Row | Primary dark |
|  | Direction Stack | Outline |
| Its Size |  | The Button group’s own Size |
| Its Shape |  | The Button group’s own Shape |
| Its State |  | Default |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height | Size XS | `size/button-xs` |
|  | Size S | `size/button-s` |
|  | Size M | `size/button-m` |
|  | Size L | `size/button-l` |
|  | Size XL | `size/button-xl` |

#### Holder 1

Shown when Type Joined.

|  | When | Value |
| --- | --- | --- |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height |  | hug |
| Layout |  | row |
| Align |  | start, start |

#### Holder 1 > Button 1

Shown when Type Joined. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Secondary dark |
| Its Size |  | The Button group’s own Size |
| Its Shape |  | The Button group’s own Shape |
| Its State |  | Default |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height | Size XS | `size/button-xs` |
|  | Size S | `size/button-s` |
|  | Size M | `size/button-m` |
|  | Size L | `size/button-l` |
|  | Size XL | `size/button-xl` |

#### Holder 1 > Focus ring

Shown when Type Joined. Turned on by *Focus first*.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -2, right -2, top -2, bottom -2 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius | Direction Row, Size XS, Shape Pill | 14, 6, 6, 14 |
|  | Direction Row, Size XS, Shape Rounded | 8, 6, 6, 8 |
|  | Direction Row, Size S, Shape Pill | 16, 6, 6, 16 |
|  | Direction Row, Size S or M, Shape Rounded | 10, 6, 6, 10 |
|  | Direction Row, Size M, Shape Pill | 18, 6, 6, 18 |
|  | Direction Row, Size L, Shape Pill | 22, 6, 6, 22 |
|  | Direction Row, Size L, Shape Rounded | 12, 6, 6, 12 |
|  | Direction Row, Size XL, Shape Pill | 26, 6, 6, 26 |
|  | Direction Row, Size XL, Shape Rounded | 14, 6, 6, 14 |
|  | Direction Stack, Size XS, Shape Pill | 14, 14, 6, 6 |
|  | Direction Stack, Size XS, Shape Rounded | 8, 8, 6, 6 |
|  | Direction Stack, Size S, Shape Pill | 16, 16, 6, 6 |
|  | Direction Stack, Size S or M, Shape Rounded | 10, 10, 6, 6 |
|  | Direction Stack, Size M, Shape Pill | 18, 18, 6, 6 |
|  | Direction Stack, Size L, Shape Pill | 22, 22, 6, 6 |
|  | Direction Stack, Size L, Shape Rounded | 12, 12, 6, 6 |
|  | Direction Stack, Size XL, Shape Pill | 26, 26, 6, 6 |
|  | Direction Stack, Size XL, Shape Rounded | 14, 14, 6, 6 |

#### Holder 2

Shown when Type Joined.

|  | When | Value |
| --- | --- | --- |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height |  | hug |
| Layout |  | row |
| Align |  | start, start |

#### Holder 2 > Button 2

Shown when Type Joined. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Secondary dark |
| Its Size |  | The Button group’s own Size |
| Its Shape |  | The Button group’s own Shape |
| Its State |  | Default |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height | Size XS | `size/button-xs` |
|  | Size S | `size/button-s` |
|  | Size M | `size/button-m` |
|  | Size L | `size/button-l` |
|  | Size XL | `size/button-xl` |

#### Holder 2 > Focus ring

Shown when Type Joined. Turned on by *Focus second*.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -2, right -2, top -2, bottom -2 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius | Direction Row, Size XS, Shape Pill, Buttons 2 | 6, 14, 14, 6 |
|  | Buttons 3 or 4 | 6 |
|  | Direction Row, Size XS, Shape Rounded, Buttons 2 | 6, 8, 8, 6 |
|  | Direction Row, Size S, Shape Pill, Buttons 2 | 6, 16, 16, 6 |
|  | Direction Row, Size S or M, Shape Rounded, Buttons 2 | 6, 10, 10, 6 |
|  | Direction Row, Size M, Shape Pill, Buttons 2 | 6, 18, 18, 6 |
|  | Direction Row, Size L, Shape Pill, Buttons 2 | 6, 22, 22, 6 |
|  | Direction Row, Size L, Shape Rounded, Buttons 2 | 6, 12, 12, 6 |
|  | Direction Row, Size XL, Shape Pill, Buttons 2 | 6, 26, 26, 6 |
|  | Direction Row, Size XL, Shape Rounded, Buttons 2 | 6, 14, 14, 6 |
|  | Direction Stack, Size XS, Shape Pill, Buttons 2 | 6, 6, 14, 14 |
|  | Direction Stack, Size XS, Shape Rounded, Buttons 2 | 6, 6, 8, 8 |
|  | Direction Stack, Size S, Shape Pill, Buttons 2 | 6, 6, 16, 16 |
|  | Direction Stack, Size S or M, Shape Rounded, Buttons 2 | 6, 6, 10, 10 |
|  | Direction Stack, Size M, Shape Pill, Buttons 2 | 6, 6, 18, 18 |
|  | Direction Stack, Size L, Shape Pill, Buttons 2 | 6, 6, 22, 22 |
|  | Direction Stack, Size L, Shape Rounded, Buttons 2 | 6, 6, 12, 12 |
|  | Direction Stack, Size XL, Shape Pill, Buttons 2 | 6, 6, 26, 26 |
|  | Direction Stack, Size XL, Shape Rounded, Buttons 2 | 6, 6, 14, 14 |

#### Holder 3

Shown when Type Joined, Buttons 3 or 4.

|  | When | Value |
| --- | --- | --- |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height |  | hug |
| Layout |  | row |
| Align |  | start, start |

#### Holder 3 > Button 3

Shown when Type Joined, Buttons 3 or 4. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Secondary dark |
| Its Size |  | The Button group’s own Size |
| Its Shape |  | The Button group’s own Shape |
| Its State |  | Default |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height | Size XS | `size/button-xs` |
|  | Size S | `size/button-s` |
|  | Size M | `size/button-m` |
|  | Size L | `size/button-l` |
|  | Size XL | `size/button-xl` |

#### Holder 3 > Focus ring

Shown when Type Joined, Buttons 3 or 4. Turned on by *Focus third*.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -2, right -2, top -2, bottom -2 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius | Direction Row, Size XS, Shape Pill, Buttons 3 | 6, 14, 14, 6 |
|  | Buttons 4 | 6 |
|  | Direction Row, Size XS, Shape Rounded, Buttons 3 | 6, 8, 8, 6 |
|  | Direction Row, Size S, Shape Pill, Buttons 3 | 6, 16, 16, 6 |
|  | Direction Row, Size S or M, Shape Rounded, Buttons 3 | 6, 10, 10, 6 |
|  | Direction Row, Size M, Shape Pill, Buttons 3 | 6, 18, 18, 6 |
|  | Direction Row, Size L, Shape Pill, Buttons 3 | 6, 22, 22, 6 |
|  | Direction Row, Size L, Shape Rounded, Buttons 3 | 6, 12, 12, 6 |
|  | Direction Row, Size XL, Shape Pill, Buttons 3 | 6, 26, 26, 6 |
|  | Direction Row, Size XL, Shape Rounded, Buttons 3 | 6, 14, 14, 6 |
|  | Direction Stack, Size XS, Shape Pill, Buttons 3 | 6, 6, 14, 14 |
|  | Direction Stack, Size XS, Shape Rounded, Buttons 3 | 6, 6, 8, 8 |
|  | Direction Stack, Size S, Shape Pill, Buttons 3 | 6, 6, 16, 16 |
|  | Direction Stack, Size S or M, Shape Rounded, Buttons 3 | 6, 6, 10, 10 |
|  | Direction Stack, Size M, Shape Pill, Buttons 3 | 6, 6, 18, 18 |
|  | Direction Stack, Size L, Shape Pill, Buttons 3 | 6, 6, 22, 22 |
|  | Direction Stack, Size L, Shape Rounded, Buttons 3 | 6, 6, 12, 12 |
|  | Direction Stack, Size XL, Shape Pill, Buttons 3 | 6, 6, 26, 26 |
|  | Direction Stack, Size XL, Shape Rounded, Buttons 3 | 6, 6, 14, 14 |

#### Holder 4

Shown when Type Joined, Buttons 4.

|  | When | Value |
| --- | --- | --- |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height |  | hug |
| Layout |  | row |
| Align |  | start, start |

#### Holder 4 > Button 4

Shown when Type Joined, Buttons 4. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Secondary dark |
| Its Size |  | The Button group’s own Size |
| Its Shape |  | The Button group’s own Shape |
| Its State |  | Default |
| Width | Direction Row | hug |
|  | Direction Stack | fill |
| Height | Size XS | `size/button-xs` |
|  | Size S | `size/button-s` |
|  | Size M | `size/button-m` |
|  | Size L | `size/button-l` |
|  | Size XL | `size/button-xl` |

#### Holder 4 > Focus ring

Shown when Type Joined, Buttons 4. Turned on by *Focus fourth*.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -2, right -2, top -2, bottom -2 |
| Line |  | `border/focus` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius | Direction Row, Size XS, Shape Pill | 6, 14, 14, 6 |
|  | Direction Row, Size XS, Shape Rounded | 6, 8, 8, 6 |
|  | Direction Row, Size S, Shape Pill | 6, 16, 16, 6 |
|  | Direction Row, Size S or M, Shape Rounded | 6, 10, 10, 6 |
|  | Direction Row, Size M, Shape Pill | 6, 18, 18, 6 |
|  | Direction Row, Size L, Shape Pill | 6, 22, 22, 6 |
|  | Direction Row, Size L, Shape Rounded | 6, 12, 12, 6 |
|  | Direction Row, Size XL, Shape Pill | 6, 26, 26, 6 |
|  | Direction Row, Size XL, Shape Rounded | 6, 14, 14, 6 |
|  | Direction Stack, Size XS, Shape Pill | 6, 6, 14, 14 |
|  | Direction Stack, Size XS, Shape Rounded | 6, 6, 8, 8 |
|  | Direction Stack, Size S, Shape Pill | 6, 6, 16, 16 |
|  | Direction Stack, Size S or M, Shape Rounded | 6, 6, 10, 10 |
|  | Direction Stack, Size M, Shape Pill | 6, 6, 18, 18 |
|  | Direction Stack, Size L, Shape Pill | 6, 6, 22, 22 |
|  | Direction Stack, Size L, Shape Rounded | 6, 6, 12, 12 |
|  | Direction Stack, Size XL, Shape Pill | 6, 6, 26, 26 |
|  | Direction Stack, Size XL, Shape Rounded | 6, 6, 14, 14 |
