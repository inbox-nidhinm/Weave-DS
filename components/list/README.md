<!-- Made by tools/build.py from list.json. Change that, not this. -->

# List

Things of one kind, one under the other, to pick from or open.

![Options](options.png)

## When to use it

- In a side panel, for the parts of what is open: its layers, its folders.
- On a page, for things known by their name, each opened with a click: recent projects, files.

## When to use something else

- For columns to compare, use the List table in [Table](../table/README.md).
- For commands, or a short choice that goes away when one is picked, use a [Menu](../menu/README.md).
- For things known by their picture, use [Cards](../card/README.md).

## Anatomy

Twice the size.

![Anatomy](anatomy.png)

- Frame: no ground, line or padding of its own. It takes the ground of the page or panel it is on.
- Heading: 28 high, Label M in `ink/tertiary`, 10 in, the same as the rows. Only when there are groups to name.
- Rows: List rows, each as wide as the list.
- Gaps, shaded: 2 between rows, so a lit row and a selected one beside it stay apart.

What is inside what:

```text
List
└─ Rows
   ├─ Folders
   ├─ Launch film
   ├─ Brand
   └─ Team videos
```

## Options

### List

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Rows | Anything |  | Its list rows and list headings, one under the other, each as wide as the list. |

### List row

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Launch film | Its name, on one line. |
| Has icon | On, off | On | Shows an icon before the name. Plain and Nested only. |
| Icon | Any [icon](../../icons/README.md) | folder | Which icon that is. |
| Has detail | On, off | Off | Shows a detail at the end of a Plain row. A Picture row always has one. |
| Detail | Any words | Brand | A folder, a date or a count, in a word or two. |
| Date | Any words | 12 May 2026 | When it was last changed. Picture only. |
| Has arrow | On, off | Off | Shows that a Nested row holds others. |
| Arrow | Any [icon](../../icons/README.md) | chevron-right | chevron-right when it is closed, chevron-down when it is open. |
| Level 2 | On, off | Off | Goes in by one level. Nested only. |
| Level 3 | On, off | Off | Goes in by one more. Nested only. |
| Has lock | On, off | Off | Shows that a Nested row is locked. |
| Kind | Plain, Nested, Picture | Plain | Plain is a name. Nested can hold others. Picture is a project or a file. |
| State | Rest, Hover, Selected, Renaming, Drop inside, Hidden, Drop before | Rest | What is happening to it now. Hidden and Drop before are only for Nested. A Picture row opens on a click, so it only has Rest and Hover. |

### List heading

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Heading | Any words | Recent | Names the rows under it. It does not light and cannot be selected. |

## How it looks and behaves

- A list is made of list rows and list headings, one under the other, 2 (space/2) apart.
- It keeps to one kind of row.
- In a panel it stands 8 (space/8) in from the sides. On a page it has no ground.
- A name too long for its row is cut short with three dots.
- A picture in a row has 6 (space/6) above it, below it and at its left, the same on every side that is close to the row’s edge. While the row is lit, the two corners there are 2, the row’s 8 less those 6, so they follow the row’s corners.
- Details and dates are plain words in `ink/tertiary`, level at the right.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| Pointer comes onto a row | It lights. A Nested row shows its lock and eye as well. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Pointer comes onto a Picture row | The picture’s left corners ease from 8 to 2 as the row lights. It takes `duration/quick` with `easing/out`, and goes back the same way. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on a row | Selects that row and lets go of the others. In a list of pictures, it opens the row. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Shift and a click | Selects every row from the last one clicked to this one. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Command and a click | Adds the row to what is selected, or takes it away. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on the arrow | Opens or closes the row. What is selected stays selected. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on the lock or eye | Locks or hides it. When the row is one of several selected, all of them change. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A double-click | On a Nested row, the name becomes a field in the row’s place. Other rows are renamed from their menu. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Return, or a click away, while renaming | Keeps the name that was typed. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Escape while renaming | Puts the old name back. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Right-click | Shows the row’s menu, with its corner at the pointer. A row in a list you select from is selected first. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A drag | Takes the row along, or every selected row when it is one of them. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Something held over a row | A row that can take it shows Drop inside. Near the top or bottom of a Nested row, a line shows where it will land. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Something is selected elsewhere | The list scrolls just far enough to show its row, and opens the rows that hold it. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Up and Down | Where one row is always chosen, go to the row above or below, and stop at the first and last. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| More rows than fit | The list scrolls. A heading scrolls with its rows. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Nothing to show | One line in `ink/tertiary` says so where the first row would be: No projects yet. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## List row

One thing in a list: a project, a folder, a layer.

### Anatomy

Three times the size.

![Anatomy](row-anatomy.png)

- Frame: 32 high, 8 round, as wide as the list. It has no ground until it is lit or selected.
- Arrow box, shaded: 16, kept on every row, so names on one level line up with or without an arrow.
- Icon: 16 in `ink/secondary`, 4 from the arrow and the name. On a Plain row, 8 from the name.
- Label: Label M in `ink/secondary-strong`, cut short with three dots when there is no room.
- Lock and eye: 24 each, under the pointer in `ink/tertiary`. One that is on stays, in `ink/primary`.

What is inside what:

```text
List row
├─ Start
│  └─ Arrow box
│     └─ Arrow
├─ Icon
├─ Label
├─ Lock
└─ Eye
```

### The forms

| Form | What it shows |
| --- | --- |
| Plain | A name, with a detail at its end if there is one. |
| Nested | A thing that can hold others, with an arrow, a lock and an eye. |
| Picture | A project or a file: its picture, name, a detail and a date. It opens on a click. |

![List row](row-options.png)

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### In place

In a panel, or straight on the page.

![In place](in-place.png)

### Every list row

Each cell: Rest, Hover, Selected, Renaming, Hidden, Drop inside, Drop before. Hidden and Drop before are only for Nested. A Picture row only has Rest and Hover.

![Every list row](row-every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. A list’s width is set by hand: 240 is only the size it is drawn at.

### List

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 240 |
| Height |  | hug |
| Layout |  | column |
| Align |  | start, start |

#### Rows

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap |  | `space/2` |
| Align |  | start, start |

### List row

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height | Kind Plain or Nested | `size/list-row` |
|  | Kind Picture | `size/list-row-picture` |
| Layout |  | row |
| Gap | Kind Plain | `space/8` |
|  | Kind Nested | `space/4` |
|  | Kind Picture | `space/12` |
| Padding | Kind Plain | 0, `space/10` |
|  | Kind Nested | 0, `space/4`, 0, `space/6` |
|  | Kind Picture | 0, `space/10`, 0, `space/6` |
| Align |  | start, centre |
| Fill | State Rest, Hidden or Drop before | none |
|  | State Hover, Selected or Drop inside | `fill/highlight` |
|  | State Renaming | `fill/field` |
| Line | State Rest, Hover, Selected, Hidden or Drop before | none |
|  | State Renaming | `border/focus` |
|  | State Drop inside | `ink/accent` |
| Line width | State Rest, Hover, Selected, Hidden or Drop before | none |
|  | State Renaming or Drop inside | 1 |
| Line sits | State Rest, Hover, Selected, Hidden or Drop before | none |
|  | State Renaming or Drop inside | inside |
| Radius |  | `radius/row` |
| Opacity | State not Hidden | full |
|  | State Hidden | `opacity/disabled` |

#### Start

Shown when Kind Nested.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Align |  | start, centre |

#### Level 2, in Start

Shown when Kind Nested. Turned on by *Level 2*.

|  | When | Value |
| --- | --- | --- |
| Width |  | `space/12` |

#### Level 3, in Start

Shown when Kind Nested. Turned on by *Level 3*.

|  | When | Value |
| --- | --- | --- |
| Width |  | `space/12` |

#### Arrow box, in Start

Shown when Kind Nested.

|  | When | Value |
| --- | --- | --- |
| Width |  | 16 |
| Height |  | 16 |
| Layout |  | row |
| Align |  | centre, centre |

#### Arrow, in its box

Shown when Kind Nested. Turned on by *Has arrow*. *Arrow* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Size |  | 13 |
| Colour |  | `ink/secondary` |
| Line width |  | 1.3 |

#### Picture

Shown when Kind Picture.

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/list-picture` |
| Height |  | 36 |
| Layout |  | row |
| Align |  | centre, centre |
| Fill |  | `fill/highlight-strong` |
| Radius | State Hover | `radius/row-inner`, `radius/row`, `radius/row`, `radius/row-inner` |
|  | State not Hover | `radius/row` |

#### Picture’s icon, until there is a picture

Shown when Kind Picture.

|  | When | Value |
| --- | --- | --- |
| Icon |  | image |
| Size |  | 16 |
| Colour |  | `ink/tertiary` |
| Line width |  | 1.3 |

#### Icon

Shown when Kind Plain or Nested. Turned on by *Has icon*. *Icon* chooses the icon.

|  | When | Value |
| --- | --- | --- |
| Size |  | 16 |
| Colour | State Rest, Hover, Drop inside, Hidden or Drop before | `ink/secondary` |
|  | State Selected or Renaming | `ink/primary` |
| Line width |  | 1.3 |

#### Label

Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style | State not Selected | `text/label/m` |
|  | State Selected | `text/label/m-medium` |
| Colour | Kind Plain or Nested, State Rest, Hover, Drop inside, Hidden or Drop before | `ink/secondary-strong` |
|  | Kind Plain or Nested, State Selected or Renaming | `ink/primary` |
|  | Kind Picture | `ink/primary` |
| Too long |  | cut short with three dots |

#### Detail

Shown when Kind Plain or Picture. Turned on by *Has detail*. Its words are *Detail*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/tertiary` |

#### Date

Shown when Kind Picture. Its words are *Date*.

|  | When | Value |
| --- | --- | --- |
| Width |  | 88 |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Text align |  | right |
| Colour |  | `ink/tertiary` |

#### Lock, under the pointer

Shown when Kind Nested, State Hover.

|  | When | Value |
| --- | --- | --- |
| Box |  | `size/icon-button` |
| Icon |  | unlock |
| Size |  | 16 |
| Colour |  | `ink/tertiary` |
| Line width |  | 1.3 |

#### Lock, when locked

Shown when Kind Nested. Turned on by *Has lock*.

|  | When | Value |
| --- | --- | --- |
| Box |  | `size/icon-button` |
| Icon |  | lock |
| Size |  | 16 |
| Colour |  | `ink/primary` |
| Line width |  | 1.3 |

#### Eye

Shown when Kind Nested, State Hover or Hidden.

|  | When | Value |
| --- | --- | --- |
| Box |  | `size/icon-button` |
| Icon | State Hover | eye |
|  | State Hidden | eye-slash |
| Size |  | 16 |
| Colour | State Hover | `ink/tertiary` |
|  | State Hidden | `ink/primary` |
| Line width |  | 1.3 |

#### Drop line

Shown when Kind Nested, State Drop before.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left 0, right 0, top -2 |
| Height |  | `line/heavy` |
| Fill |  | `ink/accent` |
| Radius |  | 1 |

### List heading

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `size/control` |
| Layout |  | row |
| Padding |  | 0, `space/10` |
| Align |  | start, centre |

#### Heading

Its words are *Heading*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/tertiary` |
| Too long |  | cut short with three dots |
