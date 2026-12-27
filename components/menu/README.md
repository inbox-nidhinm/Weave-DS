<!-- Made by tools/build.py from menu.json. Change that, not this. -->

# Menu

A short list of things to do or choose, which goes away when one is picked.

![Options](options.png)

## When to use it

- On a right-click, for what can be done with the thing under the pointer.
- Under a control, for more than fits on it: a button with a chevron, a [Menu field](../menu-field/README.md), a [Split button](../split-button/README.md).
- Beside an item of another menu, as its submenu.

## When to use something else

- To choose a value in a form, use a [Menu field](../menu-field/README.md), which opens a menu.
- For a long list that is searched by typing, use a [Combo box](../combo-box/README.md).
- For up to five choices worth seeing at once, use a [Segmented button](../segmented-button/README.md).
- For things that stay in view to pick from or open, use a [List](../list/README.md).
- For something to read or fill in, use a [Popover](../popover/README.md), or a [Dialog](../dialog/README.md) when it has to be dealt with first.

## Anatomy

Twice the size.

![Anatomy](anatomy.png)

- Frame: 12 round, `surface/elevated`, solid, with a 0.5 `border/hairline` line and the `shadow/floating` shadow. As wide as its longest item, and at least 168.
- Padding, shaded: 4 on every side, so the 8 round items follow the 12 round menu.
- Items: 28 high, one under the other with no gap.
- Divider: a 0.5 `border/hairline` line, 8 in at the sides, 4 above and below. It sets apart kinds of thing, and always what cannot be undone.

What is inside what:

```text
Menu
└─ Items
   ├─ Copy
   ├─ Paste
   ├─ Duplicate
   ├─ Divider
   └─ Delete
```

## Options

### Menu

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Items | Anything |  | Its menu items, headings and dividers, one under the other with no gap, each as wide as the menu. |

### Menu item

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Copy | What it does, on one line. |
| Has icon | On, off | Off | Shows an icon before the words. |
| Icon | Any [icon](../../icons/README.md) | copy | Which icon that is. |
| End | None, Key cap, Tick, Arrow | None | What stands at its end: nothing, its shortcut, a tick on the choice in force, or an arrow for a submenu. |
| Tone | Neutral, Danger | Neutral | Danger is for what cannot easily be undone. It ends in nothing or a key cap. |
| State | Rest, Hover, Current, Disabled | Rest | What is happening to it now. Hover is for the pointer and the arrow keys. Current is the choice in force where the items show their keys, so never with a tick, an arrow or Danger. |

### Menu heading

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Heading | Any words | Folders | Names the items under it. It does not light, and the arrow keys pass over it. |

## How it looks and behaves

- A menu is made of menu items, menu headings and menu dividers, one under the other.
- It is as wide as its longest item needs, and at least `width/menu`. No item’s words are cut short.
- A menu keeps to one kind of end, so its right edge stays level. An item with nothing to show there ends in nothing.
- Give an icon to every item in a menu, or to none.
- The choice in force has a tick. Where the items show their keys, a key stands in the tick’s place, so it is Current instead: on `fill/highlight-strong`.
- What cannot easily be undone is a Danger item, last, after a divider.
- It opens 4 (space/4) under its control, level with its start. A submenu stands 2 (space/2) beside its menu, with its first item level with the item that opened it.
- It stays 8 (space/8) inside the window, and shows and goes at once, with no fade.
- One highlight lies under the items and slides to the one the pointer or the arrow keys are on. So an item draws no ground of its own for Hover in a menu: the highlight is that ground. Current keeps its own.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Right-click | The thing under the pointer is picked, and its menu shows at once, with its corner at the pointer. On an empty place, the menu is for the place itself. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on a control that has a menu | The menu shows 4 below the control, level with its start. From a bar along the bottom of the window, it goes up instead. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Near an edge | The menu moves to stay 8 inside the window. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer comes onto the menu | The highlight fades in behind the item under it, over `duration/glide`. It does not slide in from anywhere. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| On to the next item | One highlight slides from item to item, over `duration/glide` (280 milliseconds) with `easing/glide`, so only one is lit at a time. A divider between them does not break the slide. On its way to a Danger item it turns red, and back. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Over a heading or a disabled item | The highlight waits `delay/linger` (60 milliseconds), then fades where it was. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer leaves the menu | The highlight waits `delay/linger`, then fades where it was. While a submenu is out, it stays on the item that opened it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| The item ends in a key cap | The cap’s right corners ease from 6 to 5 as the item lights, so they follow the item’s corners. It takes `duration/quick` with `easing/out`, and goes back the same way. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on an item | The menu goes, then the command runs. Where the items are choices, that one is now in force. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| An item that cannot be used | It does not light, a click on it does nothing and the menu stays. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| An item that opens a submenu | The submenu opens as soon as the pointer is on it: to the right, or to the left when there is no room. The item stays lit while the submenu is out. A submenu never opens another. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| On from a submenu’s item | The submenu goes as the highlight slides on. On the way from its item to the submenu, it stays. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click anywhere else | The menu goes, and the click does nothing more. Over a pop-up, only the menu goes and the pop-up stays. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Up and Down | The highlight slides to the next item that can be used, going round from the last to the first. Headings, dividers and disabled items are passed over. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Return or Space | Picks the lit item. On an item with a submenu, opens it and lights its first item. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Right and Left | Right opens the lit item’s submenu and goes into it. Left comes back out. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A letter | The highlight slides to the next item that starts with it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape | The menu goes, with its submenu, and nothing is picked. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Any other key | Nothing. While a menu is up, every key is the menu’s. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Menu item

One thing a menu offers. Only inside a menu: it is not a row of a [List](../list/README.md) or a [Table](../table/README.md).

### Anatomy

Three times the size.

![Anatomy](item-anatomy.png)

- Frame: 28 high, 8 round, as wide as the menu. It has no ground until it is lit.
- Padding, shaded: 8 at the start. At the end, 3 beside a key cap, the same as above and below it, and 8 beside anything else.
- Icon: 16 in `ink/secondary`, softer than the words, if there is one, 8 before them. In `ink/danger` on a Danger item.
- Label: Label M in `ink/primary`, on one line and never cut short.
- Key cap: the shortcut. A tick or an arrow, 16 in `ink/secondary`, can stand here instead, or nothing.
- Key cap corners: 6, and 5 on the right while the item is lit: the item’s 8 less the 3 between them.

What is inside what:

```text
Menu item
├─ Icon
├─ Label
└─ Key cap
```

### The forms

| Form | What it shows |
| --- | --- |
| None | Only its words. |
| Key cap | Its shortcut, on a [Key cap](../key-cap/README.md). |
| Tick | That it is the choice in force. |
| Arrow | That it opens a submenu. |

![Menu item](item-options.png)

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Moving

One highlight goes from item to item, and turns red on its way to what cannot be undone.

![Moving](moving.png)

### In place

On top of everything, and never outside the window.

![In place](in-place.png)

### Every menu item

Each cell: Rest, Hover, Current, Disabled. Current is only for items that end in a key cap or in nothing, and never for Danger.

![Every menu item](item-every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. A menu’s width is set by its longest item: 200 is only the size it is drawn at.

### Menu

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 200 |
| Least width |  | `width/menu` |
| Height |  | hug |
| Layout |  | column |
| Padding |  | `space/4` |
| Align |  | start, start |
| Fill |  | `surface/elevated` |
| Line |  | `border/hairline` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius |  | `radius/menu` |
| Shadow |  | `shadow/floating` |

#### Highlight

|  | When | Value |
| --- | --- | --- |
| Placed |  | under the item that is lit, as wide and as high |
| Fill |  | `fill/highlight`, or `fill/danger-highlight` on a Danger item |
| Radius |  | `radius/row` |
| Moves |  | `duration/glide`, with `easing/glide` |

#### Items

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Align |  | start, start |

### Menu item

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `size/control` |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding | End Key cap | 0, `space/3`, 0, `space/8` |
|  | End not Key cap | 0, `space/8` |
| Align |  | start, centre |
| Fill | State Rest or Disabled | none |
|  | Tone Neutral, State Hover | `fill/highlight` |
|  | Tone Danger, State Hover | `fill/danger-highlight` |
|  | State Current | `fill/highlight-strong` |
| Radius |  | `radius/row` |
| Opacity | State not Disabled | full |
|  | State Disabled | `opacity/disabled` |

#### Icon

Turned on by *Has icon*. *Icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Size |  | 16 |
| Colour | Tone Neutral | `ink/secondary` |
|  | Tone Danger | `ink/danger` |
| Line width |  | 1.3 |

#### Label

Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour | Tone Neutral | `ink/primary` |
|  | Tone Danger | `ink/danger` |

#### Spacer

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Least width | End not None | `space/20` |
|  | End None | none |

#### Key cap

Shown when End Key cap. A [Key cap](../key-cap/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Key |
| Its Size |  | M |
| Its Ground |  | Page |
| Width |  | hug |
| Height |  | `size/key-cap` |
| Radius | State Rest or Disabled | `radius/key` |
|  | State Hover or Current | `radius/key`, `radius/key-inner`, `radius/key-inner`, `radius/key` |

#### Tick

Shown when End Tick.

|  | When | Value |
| --- | --- | --- |
| Icon |  | check |
| Size |  | 16 |
| Colour |  | `ink/secondary` |
| Line width |  | 1.3 |

#### Arrow

Shown when End Arrow.

|  | When | Value |
| --- | --- | --- |
| Icon |  | chevron-right |
| Size |  | 16 |
| Colour |  | `ink/secondary` |
| Line width |  | 1.3 |

### Menu heading

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `size/menu-heading` |
| Layout |  | row |
| Padding |  | 0, `space/8`, `space/2`, `space/8` |
| Align |  | start, end |

#### Heading

Its words are *Heading*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/tertiary` |

### Menu divider

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Padding |  | `space/4`, `space/8` |
| Align |  | start, start |

#### Line

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `line/hairline` |
| Fill |  | `border/hairline` |
