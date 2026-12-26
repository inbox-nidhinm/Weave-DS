<!-- Made by tools/build.py from table.json. Change that, not this. -->

# Table

Rows and columns, in two kinds: a Celled table for dense data, and a List table for people or things in a dashboard.

![Celled table in use, in light](celled-in-use-light.png)

## When to use it

- Celled table, with a line round every cell and a tinted top row, for data read across and down.
- List table, with a line under each row and none between columns, for lists of people or things.

## When to use something else

- For things on one line each, with nothing to compare, use a [List](../list/README.md).
- For things known by their picture, use [Cards](../card/README.md).

## Options

### Celled table

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Size | S, M, L | M | Rows 40, 32 or 48 high. |

### List table

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Size | S, M, L | M | Rows 40, 32 or 48 high. |

### Table row

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Row line | On, off | On | Shows the line below it. |
| Kind | Celled, List | Celled | Which table it belongs to. |
| Size | S, M, L | M | The table’s size. |
| State | Default, Hover, Selected, Focus | Default | What is happening to it now. |

### Table header row

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Kind | Celled, List | Celled | Which table it belongs to. |
| Size | S, M, L | M | The table’s size. |

### Table cell

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Text | Any words | Text | The words or the number. |
| Detail | Any words | Detail | A second line under a person’s name, in size L. |
| Has detail | On, off | Off | Shows it. |
| Initial | Any words | M | The letter in the round beside a person’s name. |
| Has second action | On, off | Off | Shows a second icon button before the first. |
| Column line | On, off | Off | Shows the line at its end. On in a Celled table. |
| Kind | Text, Number, Status, Person, Checkbox, Actions | Text | What the cell holds. |
| Size | S, M, L | M | The table’s size. |

### Table header cell

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Label | Any words | Label | The column’s name. |
| Column line | On, off | Off | Shows the line at its end. On in a Celled table. |
| Kind | Celled, List | Celled | Which table it belongs to. |
| Size | S, M, L | M | The table’s size. |
| Content | Label, Number, Checkbox, Empty | Label | What it holds. |
| Sort | None, Ascending, Descending | None | Which way the column orders the table. |

### Status dot

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Tone | Success, Neutral, Warning, Danger, Info | Success | How things stand. |

## How it looks and behaves

- Both tables are made of the same parts: a header row and rows, which hold cells.
- Rows are 32, 40 and 48 high at S, M and L. M is the default, S is for dense data, L is roomy.
- Hover: the row takes `fill/highlight`. Chosen: `fill/accent-highlight`, with its checkbox ticked. Focus: a 1 point ring in `border/focus`, inside the row.
- Numbers stand at the right of their column, and so do their names.
- The arrow beside a column’s name shows which way it orders the table. Only one column has one.
- The last row of a table shows no line below it.
- The widths below are a starting point: columns are set to suit what they hold, and one or two of them fill what is left.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Celled table in use, in dark

![Celled table in use, in dark](celled-in-use-dark.png)

### List table in use, in light

![List table in use, in light](list-in-use-light.png)

### List table in use, in dark

![List table in use, in dark](list-in-use-dark.png)

### Celled table, three sizes, in light

![Celled table, three sizes, in light](celled-sizes-light.png)

### Celled table, three sizes, in dark

![Celled table, three sizes, in dark](celled-sizes-dark.png)

### List table, three sizes, in light

![List table, three sizes, in light](list-sizes-light.png)

### List table, three sizes, in dark

![List table, three sizes, in dark](list-sizes-dark.png)

### Rows, in light

![Rows, in light](row-light.png)

### Rows, in dark

![Rows, in dark](row-dark.png)

### Header rows, in light

![Header rows, in light](header-row-light.png)

### Header rows, in dark

![Header rows, in dark](header-row-dark.png)

### Cells, in light

![Cells, in light](cell-light.png)

### Cells, in dark

![Cells, in dark](cell-dark.png)

### Header cells, in light

![Header cells, in light](header-cell-light.png)

### Header cells, in dark

![Header cells, in dark](header-cell-dark.png)

### Status dots, in light

![Status dots, in light](status-dot-light.png)

### Status dots, in dark

![Status dots, in dark](status-dot-dark.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Celled table

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 960 |
| Height |  | hug |
| Layout |  | column |
| Align |  | start, start |
| Fill |  | `surface/raised` |
| Line |  | `border/control` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius |  | `radius/card` |
| Clips |  | yes |

#### Header row

A Table header row.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Celled |
| Its Size |  | The Celled table’s own Size |
| Width |  | fill |
| Height | Size S | `size/table-row-s` |
|  | Size M | `size/table-row-m` |
|  | Size L | `size/table-row-l` |

#### Row 1 to Row 5

A Table row.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Celled |
| Its Size |  | The Celled table’s own Size |
| Its State |  | Default |
| Width |  | fill |
| Height | Size S | `size/table-row-s` |
|  | Size M | `size/table-row-m` |
|  | Size L | `size/table-row-l` |

### List table

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 960 |
| Height |  | hug |
| Layout |  | column |
| Align |  | start, start |
| Fill |  | `surface/raised` |
| Line |  | `border/control` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius |  | `radius/card` |
| Clips |  | yes |

#### Header row

A Table header row.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | List |
| Its Size |  | The List table’s own Size |
| Width |  | fill |
| Height | Size S | `size/table-row-s` |
|  | Size M | `size/table-row-m` |
|  | Size L | `size/table-row-l` |

#### Row 1 to Row 5

A Table row.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | List |
| Its Size |  | The List table’s own Size |
| Its State |  | Default |
| Width |  | fill |
| Height | Size S | `size/table-row-s` |
|  | Size M | `size/table-row-m` |
|  | Size L | `size/table-row-l` |

### Table row

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 960 |
| Height | Size S | `size/table-row-s` |
|  | Size M | `size/table-row-m` |
|  | Size L | `size/table-row-l` |
| Layout |  | column |
| Align |  | start, start |
| Fill | State Default or Focus | none |
|  | State Hover | `fill/highlight` |
|  | State Selected | `fill/accent-highlight` |
| Line | State not Focus | none |
|  | State Focus | `border/focus` |
| Line width | State not Focus | none |
|  | State Focus | 1 |
| Line sits | State not Focus | none |
|  | State Focus | inside |

#### Cells

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | fill |
| Layout |  | row |
| Align |  | start, start |
| Clips |  | yes |

#### Cells > Select

A Table cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Checkbox |
| Its Size |  | The Table row’s own Size |
| Width |  | hug |
| Height |  | fill |

#### Cells > Cell 1

A Table cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind | Kind Celled | Text |
|  | Kind List | Person |
| Its Size |  | The Table row’s own Size |
| Width |  | fill |
| Height |  | fill |

#### Cells > Cell 2

A Table cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Text |
| Its Size |  | The Table row’s own Size |
| Width | Kind Celled | fill |
|  | Kind List | 160 |
| Height |  | fill |

#### Cells > Cell 3

A Table cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind | Kind Celled | Text |
|  | Kind List | Status |
| Its Size |  | The Table row’s own Size |
| Width | Kind Celled | 160 |
|  | Kind List | 140 |
| Height |  | fill |

#### Cells > Cell 4

A Table cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind | Kind Celled | Number |
|  | Kind List | Text |
| Its Size |  | The Table row’s own Size |
| Width | Kind Celled | 120 |
|  | Kind List | 160 |
| Height |  | fill |

#### Cells > Cell 5

A Table cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Number |
| Its Size |  | The Table row’s own Size |
| Width | Kind Celled | 120 |
|  | Kind List | 100 |
| Height |  | fill |

#### Row line

Turned on by *Row line*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `line/hairline` |
| Fill |  | `border/hairline` |

#### Cells > Actions

Shown when Kind List. A Table cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Actions |
| Its Size |  | The Table row’s own Size |
| Width |  | hug |
| Height |  | fill |

### Table header row

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 960 |
| Height | Size S | `size/table-row-s` |
|  | Size M | `size/table-row-m` |
|  | Size L | `size/table-row-l` |
| Layout |  | column |
| Align |  | start, start |

#### Cells

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | fill |
| Layout |  | row |
| Align |  | start, start |
| Clips |  | yes |

#### Cells > Select

A Table header cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Table header row’s own Kind |
| Its Size |  | The Table header row’s own Size |
| Its Content |  | Checkbox |
| Its Sort |  | None |
| Width |  | hug |
| Height |  | fill |

#### Cells > Column 1

A Table header cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Table header row’s own Kind |
| Its Size |  | The Table header row’s own Size |
| Its Content |  | Label |
| Its Sort |  | None |
| Width |  | fill |
| Height |  | fill |

#### Cells > Column 2

A Table header cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Table header row’s own Kind |
| Its Size |  | The Table header row’s own Size |
| Its Content |  | Label |
| Its Sort |  | None |
| Width | Kind Celled | fill |
|  | Kind List | 160 |
| Height |  | fill |

#### Cells > Column 3

A Table header cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Table header row’s own Kind |
| Its Size |  | The Table header row’s own Size |
| Its Content |  | Label |
| Its Sort |  | None |
| Width | Kind Celled | 160 |
|  | Kind List | 140 |
| Height |  | fill |

#### Cells > Column 4

A Table header cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Table header row’s own Kind |
| Its Size |  | The Table header row’s own Size |
| Its Content | Kind Celled | Number |
|  | Kind List | Label |
| Its Sort |  | None |
| Width | Kind Celled | 120 |
|  | Kind List | 160 |
| Height |  | fill |

#### Cells > Column 5

A Table header cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | The Table header row’s own Kind |
| Its Size |  | The Table header row’s own Size |
| Its Content |  | Number |
| Its Sort |  | None |
| Width | Kind Celled | 120 |
|  | Kind List | 100 |
| Height |  | fill |

#### Row line

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `line/hairline` |
| Fill |  | `border/hairline` |

#### Cells > Actions

Shown when Kind List. A Table header cell.

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | List |
| Its Size |  | The Table header row’s own Size |
| Its Content |  | Empty |
| Its Sort |  | None |
| Width | Size S | 40 |
|  | Size M or L | 44 |
| Height |  | fill |

### Table cell

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Kind Text, Number, Status or Person | 160 |
|  | Kind Checkbox or Actions | hug |
| Height | Size S | `size/table-row-s` |
|  | Size M | `size/table-row-m` |
|  | Size L | `size/table-row-l` |
| Layout |  | row |
| Align |  | start, start |

#### Content

|  | When | Value |
| --- | --- | --- |
| Width | Kind Text, Number, Status or Person | fill |
|  | Kind Checkbox or Actions | hug |
| Height |  | fill |
| Layout |  | row |
| Gap | Kind not Actions, Size S | `space/6` |
|  | Kind not Actions, Size M or L | `space/8` |
|  | Kind Actions | `space/2` |
| Padding | Kind not Actions, Size S or M | 0, `space/12` |
|  | Kind not Actions, Size L | 0, `space/16` |
|  | Kind Actions | 0, `space/8` |
| Align | Kind not Actions | start, centre |
|  | Kind Actions | end, centre |
| Clips |  | yes |

#### Content > Text

Shown when Kind Text, Number or Status. Its words are *Text*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style | Size S | `text/body/s` |
|  | Size M or L | `text/body/m` |
| Colour |  | `ink/primary` |
| Text align | Kind Text or Status | none |
|  | Kind Number | right |

#### Column line

Turned on by *Column line*.

|  | When | Value |
| --- | --- | --- |
| Width |  | `line/hairline` |
| Height |  | fill |
| Fill |  | `border/hairline` |

#### Content > Status dot

Shown when Kind Status. A Status dot.

|  | When | Value |
| --- | --- | --- |
| Its Tone |  | Success |
| Width |  | `size/status-dot` |
| Height |  | `size/status-dot` |

#### Content > Avatar

Shown when Kind Person.

|  | When | Value |
| --- | --- | --- |
| Width | Size S | `size/avatar-s` |
|  | Size M | `size/avatar-m` |
|  | Size L | `size/avatar-l` |
| Height | Size S | `size/avatar-s` |
|  | Size M | `size/avatar-m` |
|  | Size L | `size/avatar-l` |
| Layout |  | row |
| Align |  | centre, centre |
| Fill |  | `fill/highlight-strong` |
| Radius |  | `radius/pill` |
| Clips |  | yes |

#### Content > Avatar > Initial

Shown when Kind Person. Its words are *Initial*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | Size S or M | `text/label/s-medium` |
|  | Size L | `text/label/m-medium` |
| Colour |  | `ink/secondary-strong` |

#### Content > Words

Shown when Kind Person.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Align |  | start, start |
| Clips |  | yes |

#### Content > Words > Text

Shown when Kind Person. Its words are *Text*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style | Size S | `text/body/s` |
|  | Size M or L | `text/body/m` |
| Colour |  | `ink/primary` |

#### Content > Words > Detail

Shown when Kind Person. Turned on by *Has detail*. Its words are *Detail*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/secondary` |

#### Content > Checkbox

Shown when Kind Checkbox. A [Checkbox](../checkbox/README.md).

|  | When | Value |
| --- | --- | --- |
| Its On |  | No |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/panel-row` |

#### Content > Second action

Shown when Kind Actions. Turned on by *Has second action*. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Ghost |
| Its Size | Size S | XS |
|  | Size M or L | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height | Size S | `size/button-xs` |
|  | Size M or L | `size/button-s` |

#### Content > Action

Shown when Kind Actions. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Ghost |
| Its Size | Size S | XS |
|  | Size M or L | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height | Size S | `size/button-xs` |
|  | Size M or L | `size/button-s` |

### Table header cell

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Content Label or Number | 140 |
|  | Content Checkbox | hug |
|  | Content Empty | 44 |
| Height | Size S | `size/table-row-s` |
|  | Size M | `size/table-row-m` |
|  | Size L | `size/table-row-l` |
| Layout |  | row |
| Align |  | start, start |
| Fill | Kind Celled | `surface/sunken` |
|  | Kind List | none |

#### Content

|  | When | Value |
| --- | --- | --- |
| Width | Content not Checkbox | fill |
|  | Content Checkbox | hug |
| Height |  | fill |
| Layout |  | row |
| Gap |  | `space/4` |
| Padding | Size S or M | 0, `space/12` |
|  | Size L | 0, `space/16` |
| Align | Content not Number | start, centre |
|  | Content Number | end, centre |
| Clips |  | yes |

#### Content > Label

Shown when Content Label or Number. Its words are *Label*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style | Size S | `text/label/m-medium` |
|  | Kind Celled, Size M or L | `text/label/l-medium` |
|  | Kind List, Size M or L | `text/label/m-medium` |
| Colour | Kind Celled, Sort None | `ink/secondary-strong` |
|  | Sort Ascending or Descending | `ink/primary` |
|  | Kind List, Sort None | `ink/secondary` |

#### Column line

Turned on by *Column line*.

|  | When | Value |
| --- | --- | --- |
| Width |  | `line/hairline` |
| Height |  | fill |
| Fill |  | `border/hairline` |

#### Content > Sort icon

Shown when Sort Ascending or Descending.

|  | When | Value |
| --- | --- | --- |
| Icon | Sort Ascending | arrow-up |
|  | Sort Descending | arrow-down |
| Size |  | 12 |
| Colour |  | `ink/primary` |
| Line width |  | 1.3 |

#### Content > Checkbox

Shown when Content Checkbox. A [Checkbox](../checkbox/README.md).

|  | When | Value |
| --- | --- | --- |
| Its On |  | No |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/panel-row` |

### Status dot

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | `size/status-dot` |
| Height |  | `size/status-dot` |
| Fill | Tone Success | `fill/success` |
|  | Tone Neutral | `fill/neutral` |
|  | Tone Warning | `fill/warning` |
|  | Tone Danger | `fill/danger` |
|  | Tone Info | `fill/info` |
| Radius |  | `radius/pill` |
