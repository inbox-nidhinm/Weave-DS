<!-- Made by tools/build.py from the .tokens.json files here. Change that, not this. -->

# Tokens

Every colour, size, letter size and timing in Weave has a name. The components name these. The few plain numbers in them, such as an icon’s size, are in points.

## Reading the files

Each `.tokens.json` file follows the Design Tokens Community Group’s format, which most tools can read. You need no tool to read it. A token is an entry with a `$value`, and often a `$description` that says what it is for:

```json
"surface": {
  "$type": "color",
  "ground": {
    "$value": { "colorSpace": "srgb", "components": [0.9686, 0.9686, 0.949], "hex": "#f7f7f2" },
    "$description": "The window and the page."
  }
}
```

`$type` says what kind of value a whole group holds. A value in curly brackets, such as `{ink.accent}`, means the same as that token.

One name is written three ways:

| Where | Written |
| --- | --- |
| In words, and in the components | `surface/ground` |
| Inside the token files | `{surface.ground}` |
| In CSS | `var(--surface-ground)` |

Colours are in two files, [light](colour.light.tokens.json) and [dark](colour.dark.tokens.json), with the same names in both. Everything else has one value for both.

Sizes are in points. On the web, one point is one CSS pixel, which is why the files say `px`.

[`tokens.css`](tokens.css) holds all of it for a web page. It follows the device’s light or dark, and `data-theme="light"` or `data-theme="dark"` on any element holds one there.

## Colours

Each swatch shows light, then dark, over the window’s own colour.

### Surfaces

What things sit on.

| Light,&nbsp;dark | Token | For | Light | Dark |
| --- | --- | --- | --- | --- |
| ![](pictures/surface-ground.svg) | `surface/ground` | The window and the page. | #F7F7F2 | #292929 |
| ![](pictures/surface-sunken.svg) | `surface/sunken` | Panels and bars set into the ground; switch, slider and segment tracks. | #F2F2EC | #212121 |
| ![](pictures/surface-raised.svg) | `surface/raised` | Cards raised on the ground. | #FFFFFF | #313130 |
| ![](pictures/surface-elevated.svg) | `surface/elevated` | Menus, dialogs, popovers and floating cards. | #FFFFFF | #363635 |
| ![](pictures/surface-tooltip.svg) | `surface/tooltip` | Tooltips, dark in both light and dark. | #363635 | #363635 |

### Ink

Words, icons and lines.

| Light,&nbsp;dark | Token | For | Light | Dark |
| --- | --- | --- | --- | --- |
| ![](pictures/ink-primary.svg) | `ink/primary` | Titles, names and values. | #292929 | #FCFCF8 |
| ![](pictures/ink-secondary-strong.svg) | `ink/secondary-strong` | Rows in a list at rest. | #4E4D4B | #ACADA8 |
| ![](pictures/ink-secondary.svg) | `ink/secondary` | Labels, metadata, icons at rest. | #72726E | #9E9E99 |
| ![](pictures/ink-tertiary.svg) | `ink/tertiary` | Placeholders, units, group labels, what cannot be used. | #ACADA8 | #818179 |
| ![](pictures/ink-primary-inverse.svg) | `ink/primary-inverse` | Words on the primary button. | #FCFCF8 | #292929 |
| ![](pictures/ink-accent.svg) | `ink/accent` | The accent as a line or a word: focus rings, what is chosen. | #788C15 | #B2C248 |
| ![](pictures/ink-on-accent.svg) | `ink/on-accent` | Words and icons on the accent, danger and tooltips. | #FCFCF8 | #FCFCF8 |
| ![](pictures/ink-danger.svg) | `ink/danger` | Destructive items and errors. | #BD4A30 | #EC7558 |
| ![](pictures/ink-success.svg) | `ink/success` | Something went well, as a word, an icon or a line. | #2F7A55 | #6FC39A |
| ![](pictures/ink-warning.svg) | `ink/warning` | Something needs care, as a word, an icon or a line. | #946200 | #E2AD45 |
| ![](pictures/ink-info.svg) | `ink/info` | Something worth knowing, as a word, an icon or a line. | #2F6790 | #7FB6DE |
| ![](pictures/ink-link.svg) | `ink/link` | A link’s words. The accent, until a product gives links their own colour. | as `ink/accent` | as `ink/accent` |
| ![](pictures/ink-accent-strong.svg) | `ink/accent-strong` | Olive words and icons on the pale olive ground, strong enough to read there. | #5B6F00 | #B9C853 |
| ![](pictures/ink-notification.svg) | `ink/notification` | The words of a notification word badge. | #BD4A30 | #EC7558 |
| ![](pictures/ink-on-notification.svg) | `ink/on-notification` | The count on a notification badge. | #FCFCF8 | #FCFCF8 |

### Fills

Hover, selection and the filled controls.

| Light,&nbsp;dark | Token | For | Light | Dark |
| --- | --- | --- | --- | --- |
| ![](pictures/fill-highlight.svg) | `fill/highlight` | Hover and selection: rows, menu items, soft buttons. Key caps. | #625A22 at 6% | #FFFFFF at 6% |
| ![](pictures/fill-highlight-strong.svg) | `fill/highlight-strong` | Chips, what is current or held on. | #56512E at 12% | #FFFFFF at 15% |
| ![](pictures/fill-highlight-strong-inverse.svg) | `fill/highlight-strong-inverse` | A divider inside a primary button. | #FFFFFF at 15% | #56512E at 12% |
| ![](pictures/fill-primary.svg) | `fill/primary` | The primary button. | #292929 | #EAEBE5 |
| ![](pictures/fill-primary-hover.svg) | `fill/primary-hover` | The primary button under the pointer. | #3F3F3E | #D6D7D0 |
| ![](pictures/fill-accent.svg) | `fill/accent` | Olive: a switch that is on, a ticked checkbox, the accent button. | #5B6F00 | #5B6F00 |
| ![](pictures/fill-accent-hover.svg) | `fill/accent-hover` | The accent under the pointer. | #6C8205 | #6C8205 |
| ![](pictures/fill-knob.svg) | `fill/knob` | Switch and slider knobs. | #FFFFFF | #FCFCF8 |
| ![](pictures/fill-neutral.svg) | `fill/neutral` | A switch that is off. | #ACADA8 | #72726E |
| ![](pictures/fill-danger.svg) | `fill/danger` | The danger button. | #E95D3D | #BD4A30 |
| ![](pictures/fill-danger-hover.svg) | `fill/danger-hover` | The danger button under the pointer. | #D8522F | #A8412A |
| ![](pictures/fill-danger-highlight.svg) | `fill/danger-highlight` | A destructive item under the pointer; the ground under an error. | #FFE7E2 | #BD4A30 at 15% |
| ![](pictures/fill-success.svg) | `fill/success` | Something went well, as a solid fill under `ink/on-accent`. | #3A9468 | #2F7A55 |
| ![](pictures/fill-success-highlight.svg) | `fill/success-highlight` | Something went well, as a faint ground. | #DFF1E7 | #2F7A55 at 15% |
| ![](pictures/fill-warning.svg) | `fill/warning` | Something needs care, as a solid fill under `ink/on-accent`. | #B87A00 | #946200 |
| ![](pictures/fill-warning-highlight.svg) | `fill/warning-highlight` | Something needs care, as a faint ground. | #FBEECB | #946200 at 15% |
| ![](pictures/fill-info.svg) | `fill/info` | Something worth knowing, as a solid fill under `ink/on-accent`. | #3F86BD | #2F6790 |
| ![](pictures/fill-info-highlight.svg) | `fill/info-highlight` | Something worth knowing, as a faint ground. | #E0EDF7 | #2F6790 at 15% |
| ![](pictures/fill-accent-highlight.svg) | `fill/accent-highlight` | A pale olive ground: the secondary accent button. | #E9EDD3 | #B2C248 at 15% |
| ![](pictures/fill-accent-highlight-hover.svg) | `fill/accent-highlight-hover` | The pale olive ground under the pointer. | #E0E6C4 | #B2C248 at 22% |
| ![](pictures/fill-notification.svg) | `fill/notification` | A notification badge: a count or a dot. | #E95D3D | #BD4A30 |
| ![](pictures/fill-notification-highlight.svg) | `fill/notification-highlight` | The ground of a notification word badge. | #FFE7E2 | #BD4A30 at 15% |
| ![](pictures/fill-banner-neutral.svg) | `fill/banner-neutral` | The ground of a Neutral banner. Solid, so nothing behind the banner shows through. | #E3E3DA | #494949 |
| ![](pictures/fill-banner-info.svg) | `fill/banner-info` | The ground of an Info banner. Solid, so nothing behind the banner shows through. | #E0EDF7 | #2A3238 |
| ![](pictures/fill-banner-success.svg) | `fill/banner-success` | The ground of a Success banner. Solid, so nothing behind the banner shows through. | #DFF1E7 | #2A3530 |
| ![](pictures/fill-banner-warning.svg) | `fill/banner-warning` | The ground of a Warning banner. Solid, so nothing behind the banner shows through. | #FBEECB | #393123 |
| ![](pictures/fill-banner-danger.svg) | `fill/banner-danger` | The ground of a Danger banner. Solid, so nothing behind the banner shows through. | #FFE7E2 | #3F2E2A |
| ![](pictures/fill-field-danger.svg) | `fill/field-danger` | The ground of a field in its error state: a light red, solid, so the error shows before its line is read. | #FFE7E2 | #4A3934 |
| ![](pictures/fill-field.svg) | `fill/field` | The ground of a field: a faint tint of ink, so a field shows on the page and on a white card alike. | #47432A at 3% | #FFFFFF at 3% |
| ![](pictures/fill-key-on-dark.svg) | `fill/key-on-dark` | The ground of a key cap on something dark in both light and dark, such as a tooltip. | #FFFFFF at 15% | #FFFFFF at 15% |

### Lines

Edges and rules.

| Light,&nbsp;dark | Token | For | Light | Dark |
| --- | --- | --- | --- | --- |
| ![](pictures/border-hairline.svg) | `border/hairline` | Panels, menus, cards and the rules between sections. Always 0.5. | #47432A at 20% | #FFFFFF at 15% |
| ![](pictures/border-control.svg) | `border/control` | Pill outlines, checkbox and radio outlines, tracks. | #D4D3CA | #424242 |
| ![](pictures/border-field.svg) | `border/field` | Input fields, fainter than the hairline. | #47432A at 12% | #FFFFFF at 7% |
| ![](pictures/border-edge.svg) | `border/edge` | A hairline over colour the theme does not control: a swatch, a picture. | #000000 at 12% | #FFFFFF at 12% |
| ![](pictures/border-edge-hover.svg) | `border/edge-hover` | `border/edge` under the pointer. | #000000 at 32% | #FFFFFF at 32% |
| ![](pictures/border-focus.svg) | `border/focus` | The focus ring, and the line of a field in focus. The accent, muted: lighter than `ink/accent` in light, quieter than it in dark. | #879543 | #96A35B |
| ![](pictures/border-focus-danger.svg) | `border/focus-danger` | The focus ring round a danger control: the danger red, muted, as `border/focus` is the accent muted. | #C4705D | #CF8876 |
| ![](pictures/border-info.svg) | `border/info` | The outline of an Info banner, when it has one: the tone’s ink, softened. | #2F6790 at 40% | #7FB6DE at 40% |
| ![](pictures/border-success.svg) | `border/success` | The outline of a Success banner, when it has one: the tone’s ink, softened. | #2F7A55 at 40% | #6FC39A at 40% |
| ![](pictures/border-warning.svg) | `border/warning` | The outline of a Warning banner, when it has one: the tone’s ink, softened. | #946200 at 40% | #E2AD45 at 40% |
| ![](pictures/border-danger.svg) | `border/danger` | The outline of a Danger banner, when it has one: the tone’s ink, softened. | #BD4A30 at 40% | #EC7558 at 40% |
| ![](pictures/border-key-on-dark.svg) | `border/key-on-dark` | The line round a key cap on something dark in both light and dark, such as a tooltip. | #FFFFFF at 15% | #FFFFFF at 15% |

### Controls

Small fixed colours.

| Light,&nbsp;dark | Token | For | Light | Dark |
| --- | --- | --- | --- | --- |
| ![](pictures/control-grip.svg) | `control/grip` | The small bar on a slider’s knob that says it drags. | #B8B8B8 | #B8B8B8 |
| ![](pictures/control-text-on-fill.svg) | `control/text-on-fill` | A slider’s readout once the white fill reaches it. | #525252 | #525252 |
| ![](pictures/control-strip-fill.svg) | `control/strip-fill` | The filled part of an ultra compact slider, and its knob’s edge. | #5B6F00 | #FCFCF8 |
| ![](pictures/control-strip-fill-hover.svg) | `control/strip-fill-hover` | The same, under the pointer. White stays white in dark. | #6C8205 | #FCFCF8 |

### Shadows

The colours of the shadows, and how strong each is.

| Light,&nbsp;dark | Token | For | Light | Dark |
| --- | --- | --- | --- | --- |
| ![](pictures/effect-shadow.svg) | `effect/shadow` | Both shadows under every floating card and menu. | #000000 at 10% | #000000 at 30% |
| ![](pictures/effect-card-shadow.svg) | `effect/card-shadow` | The faint shadow under a card on the ground. | #000000 at 6% | #000000 at 6% |
| ![](pictures/effect-knob-shadow.svg) | `effect/knob-shadow` | Under a switch’s or slider’s knob. | #000000 at 12% | #000000 at 12% |

### Overlay



| Light,&nbsp;dark | Token | For | Light | Dark |
| --- | --- | --- | --- | --- |
| ![](pictures/overlay-scrim.svg) | `overlay/scrim` | Over the window behind a dialog. | #000000 at 12% | #000000 at 35% |

## Opacity

Two strengths for a whole control: held down, and not to be used.

| Token | Value | For |
| --- | --- | --- |
| `opacity/disabled` | 40% | A control that cannot be used: the whole control. |
| `opacity/pressed` | 70% | A control held down: its hover look. |

## Type

Two faces, five roles, three sizes of each. AA Bridge Slab is for display. The interface is SF Pro where the device has it, as every Mac does, and Inter everywhere else. AA Bridge Slab and Inter are in [`fonts/`](../fonts/README.md). SF Pro is Apple’s and cannot be passed on, so it is not here.

![The type scale](pictures/type.png)

- Display: the one great title of a page, or a big number.
- Headline: titles of pages, sections and large surfaces.
- Title: the name of the thing in view.
- Body: running words. Strong is for emphasis inside them.
- Label: controls, rows and small print, on one line. Regular for a label, Medium for what is current, Strong for a heading or a filled button.
- Label Key: outside the scale, 9 on 12, for the text on a [Key cap](../components/key-cap/README.md) and nothing else.

Line heights are fixed numbers, so a layout keeps its height in either face. Letter spacing is always 0.

| Token | In words | Face | Weight | Size | Line height | For |
| --- | --- | --- | --- | --- | --- | --- |
| `text/display/l` | Display L | AA Bridge Slab | 300 | 56 | 62 | The one great title of a page, or a big number. |
| `text/display/m` | Display M | AA Bridge Slab | 300 | 44 | 50 | A large title; the figure that leads a card. |
| `text/display/s` | Display S | AA Bridge Slab | 300 | 34 | 40 | A title that opens a part of a page. |
| `text/headline/l` | Headline L | AA Bridge Slab | 300 | 28 | 34 | A page’s title. |
| `text/headline/m` | Headline M | AA Bridge Slab | 300 | 24 | 30 | A section’s title; the title of a large surface. |
| `text/headline/s` | Headline S | AA Bridge Slab | 300 | 20 | 26 | A card’s or a panel’s title, in the display face. |
| `text/title/l` | Title L | SF Pro or Inter | 600 | 17 | 22 | A page’s title in the interface face. |
| `text/title/m` | Title M | SF Pro or Inter | 600 | 15 | 20 | A dialog’s, a sheet’s or a section’s title. |
| `text/title/s` | Title S | SF Pro or Inter | 600 | 13 | 16 | The name of the thing in view, where room is tight. |
| `text/body/l` | Body L | SF Pro or Inter | 400 | 15 | 22 | An opening paragraph; words meant to be read first. |
| `text/body/l-strong` | Body L Strong | SF Pro or Inter | 600 | 15 | 22 | Emphasis inside Body L. |
| `text/body/m` | Body M | SF Pro or Inter | 400 | 13 | 18 | Running words: notes, descriptions, messages. |
| `text/body/m-strong` | Body M Strong | SF Pro or Inter | 600 | 13 | 18 | Emphasis inside Body M. |
| `text/body/s` | Body S | SF Pro or Inter | 400 | 12 | 16 | Running words where room is tight: a table, a side panel. |
| `text/body/s-strong` | Body S Strong | SF Pro or Inter | 600 | 12 | 16 | Emphasis inside Body S. |
| `text/label/l` | Label L | SF Pro or Inter | 400 | 12 | 14 | Controls and rows at a roomier size. |
| `text/label/l-medium` | Label L Medium | SF Pro or Inter | 500 | 12 | 14 | What is current, at the roomier size. |
| `text/label/l-strong` | Label L Strong | SF Pro or Inter | 600 | 12 | 14 | Headings and filled buttons, at the roomier size. |
| `text/label/m` | Label M | SF Pro or Inter | 400 | 11 | 13 | Labels, values, menu rows; outline, soft and ghost buttons. |
| `text/label/m-medium` | Label M Medium | SF Pro or Inter | 500 | 11 | 13 | What is current in a list. |
| `text/label/m-strong` | Label M Strong | SF Pro or Inter | 600 | 11 | 13 | Section headings, card titles, filled buttons. |
| `text/label/s` | Label S | SF Pro or Inter | 400 | 10 | 12 | Small print: readouts, second lines, group labels, the help under a field. |
| `text/label/s-medium` | Label S Medium | SF Pro or Inter | 500 | 10 | 12 | The count on a badge, the initial in a round. |
| `text/label/s-strong` | Label S Strong | SF Pro or Inter | 600 | 10 | 12 | A small heading over a group. |
| `text/label/key` | Label Key | SF Pro or Inter | 400 | 9 | 12 | The text on a key cap, and nothing else. |

## Space

Gaps and paddings.

| Token | Value |
| --- | --- |
| `space/1` | 1 |
| `space/2` | 2 |
| `space/3` | 3 |
| `space/4` | 4 |
| `space/5` | 5 |
| `space/6` | 6 |
| `space/7` | 7 |
| `space/8` | 8 |
| `space/10` | 10 |
| `space/12` | 12 |
| `space/14` | 14 |
| `space/16` | 16 |
| `space/20` | 20 |
| `space/44` | 44 |

## Radius

How round corners are.

| Token | Value | For |
| --- | --- | --- |
| `radius/control` | 8 | Fields, menu items, icon buttons. |
| `radius/row` | 8 | List rows. |
| `radius/well` | 8 | Thumbnails and wells. |
| `radius/menu` | 12 | Menus. |
| `radius/panel` | 12 | Floating panels. |
| `radius/card` | 12 | Cards. |
| `radius/dialog` | 16 | Dialogs and large surfaces. |
| `radius/pill` | 999 | Buttons, switches, tracks: always fully round. |
| `radius/button-xs` | 6 | The corners of a rounded button, size XS. |
| `radius/button-s` | 8 | The corners of a rounded button, size S. |
| `radius/button-m` | 8 | The corners of a rounded button, size M. |
| `radius/button-l` | 10 | The corners of a rounded button, size L. |
| `radius/button-xl` | 12 | The corners of a rounded button, size XL. |
| `radius/split` | 4 | The inner corners where joined parts meet: split buttons and joined groups. |
| `radius/pill-s` | 14 | A pill end on a part 28 high whose other corners keep their own radius: exactly half the height. |
| `radius/pill-xs` | 12 | A pill end on a part 24 high whose other corners keep their own radius: exactly half the height. |
| `radius/pill-m` | 16 | A pill end on a part 32 high whose other corners keep their own radius: exactly half the height. |
| `radius/pill-l` | 20 | A pill end on a part 40 high whose other corners keep their own radius: exactly half the height. |
| `radius/pill-xl` | 24 | A pill end on a part 48 high whose other corners keep their own radius: exactly half the height. |
| `radius/chip-s` | 6 | The corners of a Rounded chip, size S. |
| `radius/chip-m` | 8 | The corners of a Rounded chip, size M. |
| `radius/chip-l` | 8 | The corners of a Rounded chip, size L. |
| `radius/tooltip` | 6 | The corners of a tooltip. |
| `radius/key` | 6 | The corners of a key cap. |
| `radius/key-s` | 4 | The corners of the small key cap. |
| `radius/row-inner` | 2 | The corners of a picture in a lit row, where it hugs the row’s edge: the row’s 8 less the 6 between them. |
| `radius/card-inner` | 6 | The top corners of a card’s picture, where it hugs the card: the card’s 12 less the 6 between them. |
| `radius/key-inner` | 5 | The right corners of a key cap in a lit menu item, where it hugs the item’s edge: the item’s 8 less the 3 between them. |
| `radius/key-tooltip` | 3 | The right corners of a key cap in a tooltip, where it hugs the tooltip’s edge: the tooltip’s 6 less the 3 between them. |

## Sizes

Heights, widths and line weights.

| Token | Value | For |
| --- | --- | --- |
| `size/control` | 28 | Fields and menu items. |
| `size/button-m` | 32 | A button, size M. |
| `size/panel-row` | 28 | A row of controls: a checkbox or a radio with its label. |
| `size/icon` | 16 | The box an icon is drawn in, with a 1.3 line. |
| `size/icon-small` | 13 | Ticks and small chevrons. |
| `size/icon-grid` | 24 | A larger grid for drawing icons on, shown at 16. |
| `size/icon-button` | 24 | Square icon buttons, 8 round. |
| `size/field-icon` | 12 | The icon at the start of a field. |
| `size/checkbox` | 14 | A checkbox’s box and a radio’s circle. |
| `size/switch-width` | 32 | A switch’s width. |
| `size/switch-height` | 20 | A switch’s height. |
| `size/switch-knob` | 16 | A switch’s knob, across. |
| `size/track` | 26 | A slider’s track. |
| `size/track-s` | 20 | A compact slider’s track, as high as a switch. |
| `size/grip-width` | 2 | The grip on a slider’s knob. |
| `size/grip-height` | 10 | The grip’s height. |
| `size/grip-height-s` | 8 | The grip’s height on a compact slider. |
| `size/strip` | 4 | The strip of an ultra compact slider. |
| `size/strip-knob` | 12 | The knob on an ultra compact slider, and how high that slider is. |
| `size/button-xs` | 24 | A button, size XS. |
| `size/button-s` | 28 | A button, size S. |
| `size/button-l` | 40 | A button, size L. |
| `size/button-xl` | 48 | A button, size XL. |
| `size/table-row-s` | 32 | A table row, size S. |
| `size/table-row-m` | 40 | A table row, size M. |
| `size/table-row-l` | 48 | A table row, size L. |
| `size/avatar-s` | 20 | The round initial in a person cell, in a size S row. |
| `size/avatar-m` | 24 | The round initial in a person cell, in a size M row. |
| `size/avatar-l` | 28 | The round initial in a person cell, in a size L row. |
| `size/status-dot` | 6 | The dot beside a status word. |
| `size/badge` | 16 | The height of a number or word badge, and the least width of a number badge. |
| `size/badge-dot` | 6 | A dot badge. |
| `size/chip-s` | 24 | The height of a chip, size S. |
| `size/chip-m` | 28 | The height of a chip, size M. |
| `size/chip-l` | 32 | The height of a chip, size L. |
| `size/avatar-xs` | 16 | The round initial in an input chip, size S. |
| `size/card-image-min` | 96 | The least height of a card’s picture, which takes the height the card’s words leave. |
| `size/key-cap` | 22 | The height and least width of a key cap. |
| `size/key-cap-s` | 18 | The height and least width of the small key cap, for text and tooltips. |
| `size/menu-heading` | 26 | A heading over a group of items in a menu. |
| `size/list-row` | 32 | A row in a list. |
| `size/list-row-picture` | 48 | A row in a list that starts with a picture. |
| `size/list-picture` | 64 | The width of the picture in a list row, 16 to 9. |
| `width/label` | 58 | The column a field’s name stands in, beside the field. |
| `width/dialog-s` | 384 | A dialog that asks one thing: alerts. |
| `width/dialog-m` | 480 | A dialog that holds a short form. |
| `width/dialog-l` | 640 | A dialog for reading or browsing. |
| `width/popover-s` | 232 | A popover for settings. |
| `width/popover-m` | 320 | A popover for a short form or a list of choices. |
| `width/menu` | 168 | The least width of a menu. |
| `line/hairline` | 0.5 | Every ordinary line. Never 1. |
| `line/line` | 1.5 | Outlines that must be seen. |
| `line/heavy` | 2 | A line that has to carry: a drop mark, a chosen edge. |
| `line/focus` | 1 | The focus ring, and a field’s line in focus or in error. |
| `line/icon` | 1.95 | An icon’s line on a 24 grid. In the 16 box the icons here are drawn in, that is 1.3. |
| `height/dialog-body` | 320 | The most a dialog’s middle shows before it scrolls. |

## Shadows

Four shadows, on light and on dark.

![The four shadows](pictures/shadows.svg)

| Token | Across, down, blur, spread | Colour | For |
| --- | --- | --- | --- |
| `shadow/floating` | 0, 10, 15, -3<br>0, 4, 6, -4 | `effect/shadow` | Floating cards, menus and pop-ups. |
| `shadow/dialog` | 0, 20, 25, -5<br>0, 8, 10, -6 | `effect/shadow` | Dialogs and the larger surfaces over a scrim. |
| `shadow/card` | 0, 1, 2, 0 | `effect/card-shadow` | A card on the ground. |
| `shadow/knob` | 0, 1, 2, 0 | `effect/knob-shadow` | Under a switch’s or slider’s knob. |

## Motion

How long things take.

| Token | Value | For |
| --- | --- | --- |
| `duration/quick` | 120 ms | Hover and press answers, and tooltips fading in. |
| `duration/base` | 180 ms | Menus and pop-ups coming and going. |
| `duration/glide` | 280 ms | A highlight gliding from one item to the next. |
| `duration/slow` | 400 ms | Dialogs and sheets, a notice arriving. |
| `duration/turn` | 900 ms | One turn of a loader. |
| `delay/tooltip` | 500 ms | The wait before a tooltip shows. |
| `delay/linger` | 60 ms | How long a hover highlight stays once the pointer has left. |

The curve a change follows, time across and progress up:

| Time&nbsp;across | Token | Curve | For |
| --- | --- | --- | --- |
| ![](pictures/easing-out.svg) | `easing/out` | 0, 0, 0.58, 1 | What arrives: quick, then settling. |
| ![](pictures/easing-in.svg) | `easing/in` | 0.42, 0, 1, 1 | What leaves: slow, then gone. |
| ![](pictures/easing-glide.svg) | `easing/glide` | 0.5, 0, 0, 1 | What moves from place to place. |

## Palette

The tones the colours are chosen from, for charts and pictures. Components never use these: they use the colours above. Each runs from 100, the darkest, to 0, near white, evenly in lightness. Each colour sits unchanged at 60, the grey at 100.

| Token | 100 | 90 | 80 | 70 | 60 | 50 | 40 | 30 | 20 | 10 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `palette/olive/…` | ![](pictures/palette-olive-100.svg)<br>#1F2413 | ![](pictures/palette-olive-90.svg)<br>#2C3700 | ![](pictures/palette-olive-80.svg)<br>#3B4900 | ![](pictures/palette-olive-70.svg)<br>#4B5C00 | ![](pictures/palette-olive-60.svg)<br>#5B6F00 | ![](pictures/palette-olive-50.svg)<br>#728630 | ![](pictures/palette-olive-40.svg)<br>#8A9E50 | ![](pictures/palette-olive-30.svg)<br>#A3B670 | ![](pictures/palette-olive-20.svg)<br>#BDCF92 | ![](pictures/palette-olive-10.svg)<br>#D9E7B6 | ![](pictures/palette-olive-0.svg)<br>#F8FCEE |
| `palette/red/…` | ![](pictures/palette-red-100.svg)<br>#2E1C18 | ![](pictures/palette-red-90.svg)<br>#5A1F12 | ![](pictures/palette-red-80.svg)<br>#7B2B18 | ![](pictures/palette-red-70.svg)<br>#9C3923 | ![](pictures/palette-red-60.svg)<br>#BD4A30 | ![](pictures/palette-red-50.svg)<br>#D1644B | ![](pictures/palette-red-40.svg)<br>#E57E66 | ![](pictures/palette-red-30.svg)<br>#F79882 | ![](pictures/palette-red-20.svg)<br>#FFB7A6 | ![](pictures/palette-red-10.svg)<br>#FFD9CF | ![](pictures/palette-red-0.svg)<br>#FFF8F7 |
| `palette/blue/…` | ![](pictures/palette-blue-100.svg)<br>#15232F | ![](pictures/palette-blue-90.svg)<br>#10344D | ![](pictures/palette-blue-80.svg)<br>#174464 | ![](pictures/palette-blue-70.svg)<br>#22557A | ![](pictures/palette-blue-60.svg)<br>#2F6790 | ![](pictures/palette-blue-50.svg)<br>#4B7FA7 | ![](pictures/palette-blue-40.svg)<br>#6698BE | ![](pictures/palette-blue-30.svg)<br>#83B1D5 | ![](pictures/palette-blue-20.svg)<br>#A1CAEC | ![](pictures/palette-blue-10.svg)<br>#C3E4FF | ![](pictures/palette-blue-0.svg)<br>#F6FBFF |
| `palette/amber/…` | ![](pictures/palette-amber-100.svg)<br>#2A1F11 | ![](pictures/palette-amber-90.svg)<br>#482D00 | ![](pictures/palette-amber-80.svg)<br>#603E00 | ![](pictures/palette-amber-70.svg)<br>#795000 | ![](pictures/palette-amber-60.svg)<br>#946200 | ![](pictures/palette-amber-50.svg)<br>#A97930 | ![](pictures/palette-amber-40.svg)<br>#BF9150 | ![](pictures/palette-amber-30.svg)<br>#D4A96F | ![](pictures/palette-amber-20.svg)<br>#E8C290 | ![](pictures/palette-amber-10.svg)<br>#FBDCB4 | ![](pictures/palette-amber-0.svg)<br>#FFF9F2 |
| `palette/grey/…` | ![](pictures/palette-grey-100.svg)<br>#292929 | ![](pictures/palette-grey-90.svg)<br>#3B3B3B | ![](pictures/palette-grey-80.svg)<br>#4D4D4D | ![](pictures/palette-grey-70.svg)<br>#616161 | ![](pictures/palette-grey-60.svg)<br>#757575 | ![](pictures/palette-grey-50.svg)<br>#8A8A8A | ![](pictures/palette-grey-40.svg)<br>#9F9F9F | ![](pictures/palette-grey-30.svg)<br>#B5B5B5 | ![](pictures/palette-grey-20.svg)<br>#CCCCCC | ![](pictures/palette-grey-10.svg)<br>#E3E3E3 | ![](pictures/palette-grey-0.svg)<br>#FAFAFA |
