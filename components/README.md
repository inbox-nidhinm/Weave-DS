<!-- Made by tools/build.py from the .json file in each folder. Change that, not this. -->

# Components

Each folder holds one component: a `README.md` to read, a `.json` file with the same facts for a program, and its pictures, in light and in dark.

## Buttons

| Component | For |
| --- | --- |
| [Button](button/README.md) | Things that are pressed. One button does it all: words, an icon at either end, or an icon alone. |
| [Button group](button-group/README.md) | Two to four buttons that belong together, in a row or a stack: spaced apart, or joined with a small gap. |
| [Icon button](icon-button/README.md) | The Button with one icon and nothing else. It has every kind, size, shape and state the Button has. |
| [Segmented button](segmented-button/README.md) | A choice among two to five things that sit side by side, all in view: views of the same thing, an alignment, a mode. |
| [Split button](split-button/README.md) | A main action, with a menu of other ways to do it beside it. |

## Toolbars

| Component | For |
| --- | --- |
| [Docked toolbar](docked-toolbar/README.md) | A row of actions along the edge of a window or a panel, as wide as what it belongs to. |
| [Floating toolbar](floating-toolbar/README.md) | The tools for the thing under it, always at hand over a canvas or a picture. |
| [Tool](tool/README.md) | One button of a toolbar: an icon that picks a tool, does something, or turns something on. |

## Chips

| Component | For |
| --- | --- |
| [Filter chip](filter-chip/README.md) | Turns on and off to narrow what a list shows, such as Videos or This week. Several can be on at once. |
| [Input chip](input-chip/README.md) | Something a person entered, such as a name or an email, with a cross to remove it. |

## Fields

| Component | For |
| --- | --- |
| [Combo box](combo-box/README.md) | Choosing one of many by typing. |
| [Field](field/README.md) | A number or another short value, with what it is at its start. |
| [Form field](form-field/README.md) | A field with its name, and a line of help or the reason it cannot be used. |
| [Menu field](menu-field/README.md) | Opens a menu of choices. |
| [Search field](search-field/README.md) | Finds things as it is typed in. |
| [Text area](text-area/README.md) | Several lines of words. |
| [Text field](text-field/README.md) | One line of words. |

## Selection controls

| Component | For |
| --- | --- |
| [Checkbox](checkbox/README.md) | One of several things that can each be on. |
| [Radio](radio/README.md) | One choice out of a few, all of them in view. |
| [Slider](slider/README.md) | How much, by dragging. |
| [Switch](switch/README.md) | On or off, taking effect at once. |

## Surfaces

| Component | For |
| --- | --- |
| [Card](card/README.md) | A card for one thing to open: a picture, its name and a line about it. |
| [Dialog](dialog/README.md) | A question or a short task that has to be dealt with before going back to the page. |
| [Divider](divider/README.md) | A line that parts one group from the next, where space alone does not. |
| [Menu](menu/README.md) | A short list of things to do or choose, which goes away when one is picked. |
| [Popover](popover/README.md) | A button that opens a card beside it, with more to see or set about one thing. |

## Status and messages

| Component | For |
| --- | --- |
| [Badge](badge/README.md) | A small mark on another part: a count, a dot that says something is new, or a word beside text. |
| [Banner](banner/README.md) | A message that stays in place until it is dealt with, about the page, the panel or the work in it. Pointing at it shows a round button that closes it. |
| [Key cap](key-cap/README.md) | Shows the key that does the same thing. |
| [Key hint](key-hint/README.md) | Names a key in the middle of a sentence. |
| [Tooltip](tooltip/README.md) | Names a control when the pointer rests on it. |

## Data

| Component | For |
| --- | --- |
| [List](list/README.md) | Things of one kind, one under the other, to pick from or open. |
| [Page button](page-button/README.md) | One page’s number in a pagination. |
| [Pagination](pagination/README.md) | Goes through a long list cut into pages, and shows which page it is on. |
| [Table](table/README.md) | Rows and columns, in two kinds: a Celled table for dense data, and a List table for people or things in a dashboard. |

## Patterns

| Component | For |
| --- | --- |
| [Forms](forms/README.md) | Fields put together in a card: how far apart they stand, where the buttons go, and nine forms to start from. |

## Not made yet

Weave is still being made. There are no tabs, no drawer, and no passing message that leaves by itself.

## Reading the values

Each component’s page ends with every value it is made of, one part at a time, and its `.json` file holds the same.

| Word | Means |
| --- | --- |
| `space/8`, `ink/primary` and the like | A [token](../tokens/README.md) |
| A plain number | Points |
| Width or height: hug | As big as what is inside |
| Width or height: fill | As big as the room it is in |
| Layout: row, column, grid | How the things inside are set out |
| Gap | The room between them. For a grid, down and then across |
| Padding | The room between the edge and what is inside. One number is every side; two are above and below, then the sides; four are top, right, bottom, left |
| Align | Where the things inside stand, across and then down |
| Fill: a + b | b is laid over a |
| Line | The colour of its outline. Line width four at a time is top, right, bottom, left |
| Line sits: inside | The line takes no room of its own: it is drawn within the edge |
| Radius | How round the corners are. Four at a time are top left, top right, bottom right, bottom left |
| Placed: left -3 | Laid over its parent, not in the row or column. A minus stands outside the parent’s edge |
| Moves | How long it takes from one place to the next, and the curve it follows |
| Clips | What reaches past the edge is cut off |
| Box | The square an icon stands in the middle of, and that is pressed |
| Too long | What happens to words that do not fit |
| When | The options it is true for. Empty is always |

A focus ring placed at -3 with a 1 point line inside it stands 2 clear of the control.
