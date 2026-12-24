<!-- Made by tools/build.py from split-button.json. Change that, not this. -->

# Split button

A main action, with a menu of other ways to do it beside it.

![Options](options.png)

## When to use it

- When one way of doing a thing is the usual one, and the others are worth a press: Export, and Export as.

## When to use something else

- When no way is the usual one, use a [Button](../button/README.md) with a chevron at its end that opens a menu.

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Gap, shaded: the two parts stand 2 apart (space/2).
- Action: does the main thing. 8 in at the start with an icon (14 without), 12 before its inner edge.
- Menu: 32 wide, a centred chevron that opens a menu of other ways to do it.
- Corners: the outer ends keep the shape (16 for Pill, 8 for Rounded); the corners facing each other are 4.
- Size: 32 high, the medium button’s size; words in Label M, icons 16.

What is inside what:

```text
Split button
├─ Action
│  ├─ Icon
│  └─ Label
│     └─ Words
└─ Menu
   └─ Menu icon
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Button | The words of the main action. |
| Has icon | On, off | Off | Shows an icon before the words. |
| Icon | Any [icon](../../icons/README.md) |  | Which icon that is. |
| Menu icon | Any [icon](../../icons/README.md) |  | The icon on the menu’s part. |
| Kind | Primary dark, Primary accent, Secondary dark, Secondary accent, Outline, Ghost, Danger | Primary dark | Primary dark is the main action of a view. Primary accent is the one thing that matters most. Secondary dark and Secondary accent are quieter fills. Outline has a line and no fill. Ghost has neither. Danger is for what cannot be undone. |
| Shape | Pill, Rounded | Pill | Pill, the main one, or Rounded. |
| State | Default, Hover action, Hover menu, Focus, Disabled | Default | What is happening to it now. Hover action and Hover menu light one part each. |

## How it looks and behaves

- One size, the medium button’s: 32 high.
- The two parts stand 2 apart. Their outer ends keep the shape; the corners where they face each other are 4 round.
- Each part answers the pointer on its own, with the kind’s hover fill.
- Focus: a 1 point ring in `border/focus`, standing 2 outside. It goes round the whole button; the keyboard reaches each part in turn. On Danger the ring is `border/focus-danger`.
- Disabled: the whole of it at `opacity/disabled`.
- On Outline, each part has its own line.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Default, Hover action, Hover menu, Focus, Disabled.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Split button

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | `size/button-m` |
| Layout |  | row |
| Gap |  | `space/2` |
| Align |  | start, start |
| Radius | Shape Pill | `radius/pill` |
|  | Shape Rounded | `radius/button-m` |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Action

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | fill |
| Layout |  | row |
| Padding |  | 0, `space/6`, 0, `space/8` |
| Align |  | centre, centre |
| Fill | Kind Primary dark, State not Hover action | `fill/primary` |
|  | Kind Primary dark, State Hover action | `fill/primary-hover` |
|  | Kind Primary accent, State not Hover action | `fill/accent` |
|  | Kind Primary accent, State Hover action | `fill/accent-hover` |
|  | Kind Secondary dark, State not Hover action | `fill/highlight` |
|  | Kind Secondary dark, State Hover action | `fill/highlight-strong` |
|  | Kind Secondary accent, State not Hover action | `fill/accent-highlight` |
|  | Kind Secondary accent, State Hover action | `fill/accent-highlight-hover` |
|  | Kind Outline or Ghost, State not Hover action | none |
|  | Kind Outline or Ghost, State Hover action | `fill/highlight` |
|  | Kind Danger, State not Hover action | `fill/danger` |
|  | Kind Danger, State Hover action | `fill/danger-hover` |
| Radius | Shape Pill | `radius/pill-m`, `radius/split`, `radius/split`, `radius/pill-m` |
|  | Shape Rounded | `radius/button-m`, `radius/split`, `radius/split`, `radius/button-m` |
| Line | Kind not Outline | none |
|  | Kind Outline | `border/control` |
| Line width | Kind not Outline | none |
|  | Kind Outline | 0.5 |
| Line sits | Kind not Outline | none |
|  | Kind Outline | inside |

#### Action > Icon

Turned on by *Has icon*. *Icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Icon |  | plus |
| Size |  | 16 |
| Colour |  | the words’ colour |

#### Action > Label

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Padding |  | 0, `space/6` |
| Align |  | start, start |

#### Action > Label > Words

Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | Kind Primary dark, Primary accent or Danger | `text/label/m-strong` |
|  | Kind Secondary dark, Secondary accent, Outline or Ghost | `text/label/m` |
| Colour | Kind Primary dark | `ink/primary-inverse` |
|  | Kind Primary accent or Danger | `ink/on-accent` |
|  | Kind Secondary dark or Outline | `ink/primary` |
|  | Kind Secondary accent | `ink/accent-strong` |
|  | Kind Ghost, State not Hover action | `ink/secondary` |
|  | Kind Ghost, State Hover action | `ink/primary` |

#### Menu

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | fill |
| Layout |  | row |
| Padding |  | 0, `space/8` |
| Align |  | centre, centre |
| Fill | Kind Primary dark, State not Hover menu | `fill/primary` |
|  | Kind Primary dark, State Hover menu | `fill/primary-hover` |
|  | Kind Primary accent, State not Hover menu | `fill/accent` |
|  | Kind Primary accent, State Hover menu | `fill/accent-hover` |
|  | Kind Secondary dark, State not Hover menu | `fill/highlight` |
|  | Kind Secondary dark, State Hover menu | `fill/highlight-strong` |
|  | Kind Secondary accent, State not Hover menu | `fill/accent-highlight` |
|  | Kind Secondary accent, State Hover menu | `fill/accent-highlight-hover` |
|  | Kind Outline or Ghost, State not Hover menu | none |
|  | Kind Outline or Ghost, State Hover menu | `fill/highlight` |
|  | Kind Danger, State not Hover menu | `fill/danger` |
|  | Kind Danger, State Hover menu | `fill/danger-hover` |
| Radius | Shape Pill | `radius/split`, `radius/pill-m`, `radius/pill-m`, `radius/split` |
|  | Shape Rounded | `radius/split`, `radius/button-m`, `radius/button-m`, `radius/split` |
| Line | Kind not Outline | none |
|  | Kind Outline | `border/control` |
| Line width | Kind not Outline | none |
|  | Kind Outline | 0.5 |
| Line sits | Kind not Outline | none |
|  | Kind Outline | inside |

#### Menu > Menu icon

*Menu icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Icon |  | chevron-down |
| Size |  | 16 |
| Colour | Kind Primary dark | `ink/primary-inverse` |
|  | Kind Primary accent or Danger | `ink/on-accent` |
|  | Kind Secondary dark or Outline | `ink/primary` |
|  | Kind Secondary accent | `ink/accent-strong` |
|  | Kind Ghost, State not Hover menu | `ink/secondary` |
|  | Kind Ghost, State Hover menu | `ink/primary` |
| Line width |  | 1.3 |

#### Focus ring

Shown when State Focus.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3 |
| Line | Kind not Danger | `border/focus` |
|  | Kind Danger | `border/focus-danger` |
| Line width |  | 1 |
| Line sits |  | inside |
| Radius | Shape Pill | `radius/pill` |
|  | Shape Rounded | 11 |
