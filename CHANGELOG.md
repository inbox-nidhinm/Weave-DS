# Changes

Every commit raises the version by one. After v0.0.99 comes v0.1.00.

## v0.0.24

28 December 2026

- Pagination, new: goes through a long list cut into pages, and shows which page it is on. Many pages, with dots for the pages left out; Few pages, with every number; and Compact, in words. Two sizes.
- Page button, new: one page’s number in it.
- Dependencies: Pagination is built from Button and Page button. The picture is taken again and shows both, and the parts of the command menu, which has no page here yet.

## v0.0.23

27 December 2026

- Dependencies: the picture is taken again. It now shows Popover and Popover with button, and the newer icons of the drawer.

## v0.0.22

27 December 2026

- Slider: two smaller sizes. S is compact, 20 high. XS is ultra compact, a thin strip with a round knob.
- Slider: a Hover state, and a number that can be left out. At the least it keeps a circle to hold, and its page says what each press, drag and key does.
- Six new tokens: `size/track-s`, `size/grip-height-s`, `size/strip`, `size/strip-knob`, `control/strip-fill` and `control/strip-fill-hover`.
- Forms: the Quality slider in the pictures is filled as far as its 80% says.

## v0.0.21

27 December 2026

- Popover, new: a button that opens a card beside it, with more to see or set about one thing. The popover is a part of its own too, for when something else opens it. Two sizes, with a header and a footer that can each be left out.
- Two new sizes: `width/popover-s` and `width/popover-m`.
- Menu and Dialog say when a popover is the better choice.

## v0.0.20

27 December 2026

- Dependencies, new: which components are built from which, as a picture and as links to every page. The links are made from the components’ own files each time the pages are.
- Menu, List and the two toolbars say in their files what stands in them, as `contains`.

## v0.0.19

27 December 2026

- Floating toolbar, new: the tools for a canvas or a picture, over its foot. One highlight slides from tool to tool under the pointer, and the grey of the chosen tool slides to the next one chosen. Its page also holds the Toolbar divider.
- Docked toolbar, new: a row of actions along the edge of a window or a panel, with a place at the start, the middle and the end.
- Tool, new: the one button both are made of, in two sizes, with a menu or without.
- Menu: one highlight slides from item to item, where each item lit in its place. It crosses a divider without a break and turns red on its way to a Danger item. The arrow keys move it the same way.
- Seven new icons: `cursor`, `frame`, `rectangle`, `pen`, `text`, `comment` and `magnet`.

## v0.0.18

27 December 2026

- Key hint, new: names a key in the middle of a sentence, such as Press ⌘K to search.
- Key cap: a small size for text and tooltips, and a ground for things that are dark in both light and dark.
- Key cap: its text is smaller, 9 where it was 10, so it sits in the middle of the cap and stays quieter than the words beside it. Menu shows it too.
- Tooltip: a control’s key sits on a key cap after its name, where it was plain words in brackets. The tooltip is as high as before.
- Eight new tokens: `size/key-cap-s`, `radius/key-s`, `radius/key-tooltip`, `fill/key-on-dark`, `border/key-on-dark`, `type/size/key`, `type/line/key` and the text style `text/label/key`.

## v0.0.17

27 December 2026

- Divider, new: a line that parts one group from the next, lying down or standing up. It is always 0.5, and what holds it gives the space around it.
- Card and Dialog: their lines are the Divider now. They look as they did.

## v0.0.16

26 December 2026

- List, new: things of one kind, one under the other, to pick from or open. Its page also holds the list row, in three kinds (Plain, Nested and Picture), and the list heading.
- Corners now follow the edge they hug: the outer corner less the room between them.
  - List: a picture’s left corners ease from 8 to 2 while its row is lit.
  - Menu: a key cap’s right corners ease from 6 to 5 while its item is lit.
  - Card: the picture’s top corners are 6, where they were 8.
- Six new tokens: `size/list-row`, `size/list-row-picture`, `size/list-picture`, `radius/row-inner`, `radius/card-inner` and `radius/key-inner`.

## v0.0.15

26 December 2026

- Combo box: its list is the Menu now, so the tick is in `ink/secondary`, softer than before. It opens where it did, as wide as the field.

## v0.0.14

26 December 2026

- Menu, new: a short list of things to do or choose, on a right-click, under a control or as a submenu. Its page also holds the menu item, the menu heading and the menu divider.
- An icon at the start of a menu item is in `ink/secondary`, softer than its words. On a Danger item it stays `ink/danger`.
- Two new tokens, `size/menu-heading` and `width/menu`.
- Menu field: what it opens is the new Menu, so its tick is in `ink/secondary`.

## v0.0.13

26 December 2026

- Key cap, new: the key that does the same thing, at the end of a menu item or in a list of shortcuts, and a plain word for what the mouse does.
- In a menu, a key cap stands 3 from the right of its row, the same as above and below. A row that ends in words, a tick or an arrow keeps 8.
- Two new tokens, `size/key-cap` and `radius/key`. Key caps are on `fill/highlight`: the colour notes said `fill/highlight-strong`.

## v0.0.12

25 December 2026

- Banner: one neutral colour, so Tone is gone. Close is no longer a button in the row: a round close button shows at the top left corner when the pointer is on the banner, and a two-finger swipe off the nearest side dismisses it. A banner has one action or none.
- Dialog: no icon above the title.
- Input chip: initials are in AA Bridge Slab, and there is a new lead for two of them, in a pill.
- The Info, Success, Warning and Danger banner colours are still in the tokens. No component uses them now.

## v0.0.11

24 December 2026

- The colour swatches, curves and cursors show at their full size on their pages.

## v0.0.10

24 December 2026

- The new design of Weave, in place of the old one, which is gone.
- 25 component pages, each in a folder of its own, with what it is for, its options, every value and pictures in light and dark. Some hold a family: the table and its rows and cells, for one.
- Tokens in the Design Tokens format, one file a kind, with light and dark apart, and a CSS file made from them.
- 47 icons and 19 cursors, redrawn.
- Inter added, for devices with no SF Pro.
- Everything needed is here. Nothing points anywhere else.

## v0.0.1 to v0.0.9

14 to 24 December 2026

- The first design: its tokens, 32 components, icons, cursors and texture.
- Fields say what they are with an icon or at most two letters, with the full name in a tooltip.
- The system was named Weave.
