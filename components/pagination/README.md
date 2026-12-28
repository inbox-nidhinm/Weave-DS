<!-- Made by tools/build.py from pagination.json. Change that, not this. -->

# Pagination

Goes through a long list cut into pages, and shows which page it is on.

![Options](options.png)

## When to use it

- Under a [Table](../table/README.md) or a grid of [cards](../card/README.md) too long to show at once.
- In a narrow panel, as Compact: the page and how many there are, in words.

## When to use something else

- For a list people read from top to bottom, load more as they scroll.
- To choose a view of the same thing, use a [Segmented button](../segmented-button/README.md).
- A list that fits on one page has no pagination.

## Anatomy

Twice the size.

![Anatomy](anatomy.png)

- Frame: as wide as its buttons, which stand 2 (space/2) apart, with no ground of its own.
- Previous and Next: a [Button](../button/README.md), Ghost and Rounded, with a chevron alone.
- Pages: a [Page button](../page-button/README.md) each. The first and last always show, with the current page and those beside it.
- Gap, shaded: “…” in `ink/tertiary`, for the pages left out. It is as wide as a page, so there are always seven places and nothing moves as the pages turn.

What is inside what:

```text
Pagination
├─ Previous
├─ Page 1
├─ Gap
│  └─ Dots
├─ Page 5
├─ Page 6
├─ Page 7
├─ Gap
│  └─ Dots
├─ Page 12
└─ Next
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Kind | Many pages, Few pages, Compact | Many pages | Many pages is for more than seven, with dots for the pages left out. Few pages is for two to seven, all of them shown. Compact is for a narrow place, in words. |
| Place | First, Middle, Last | First | Where in the list it is. First has no page before, and Last none after. With Many pages, First is also how the first four pages are laid out, and Last the last four. |
| Size | M, S | M | M is 32 high, for a page of its own. S is 28, for under a table or in a panel. |
| Page 3 | On, off | On | Shows page 3. Only with Few pages. |
| Page 4 | On, off | On | Shows page 4. Only with Few pages. |
| Page 5 | On, off | On | Shows page 5. Only with Few pages. |
| Page 6 | On, off | Off | Shows page 6. Only with Few pages. |
| Page 7 | On, off | Off | Shows page 7. Only with Few pages. |

## How it looks and behaves

- Many pages, for more than seven, always has seven places, so the arrows and the numbers stay where they are as the pages turn.
- Within the first four pages it shows 1 to 5, the dots and the last page. Within the last four, the first page, the dots and the last five. Anywhere else, the first page, the dots, the current page with one on each side, the dots and the last page.
- The dots never stand for just one page, and cannot be pressed.
- If a number is too long for the square, all seven places take its width.
- Few pages, for two to seven, shows every number.
- Compact shows the page in `ink/primary` and how many there are in `ink/secondary`. The page keeps room for two digits, so the arrows hold still up to 99.
- At the first page Previous is disabled, and at the last page Next is.
- It is always under the list it turns, never over it. Under a table it is S, at the end, with the count at the start, such as 251 to 300 of 582. Under a grid it is M, in the middle. In a panel it is Compact and S, in the middle.

## What each press, drag and key does

| When | What happens | Pointer |
| --- | --- | --- |
| A click on a number | That page shows at once, from its top. The number is lit as current before the page has come. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| A click on an arrow | The page before or after shows. The arrow stays under the pointer, so it can be clicked again and again. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| At the first or last page | The arrow that leads nowhere is disabled, and a click on it does nothing. It does not go round to the other end. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Over the dots | Nothing. They do not light and cannot be clicked. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Searched, sorted or filtered | The list goes back to its first page, and the pages are counted again. With one page left, the pagination goes. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Tab | The focus ring goes from button to button, from start to end. It passes over a disabled arrow. | ![arrow](../../cursors/arrow.svg)<br>arrow |
| Return or Space | The same as a click on the button that has the focus ring. If that disables the arrow, the ring goes to the current page. | ![arrow](../../cursors/arrow.svg)<br>arrow |

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: First, Middle, Last.

![Every variant](every-variant.png)

### In place

Always under the list it turns, never over it.

![In place](in-place.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. The numbers here are an example: 12 pages for Many pages and Compact, five for Few pages. Current goes on the page that is showing.

### Pagination

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/2` |
| Align |  | start, centre |
| Fill |  | none |

#### Previous

A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Ghost |
| Its Size | Size M | M |
|  | Size S | S |
| Its Shape |  | Rounded |
| Its State | Place Middle or Last | Default |
|  | Place First | Disabled |
| Icon |  | chevron-left |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Page 1

Shown when Kind Many pages or Few pages. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 1 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State | Place Middle or Last | Rest |
|  | Place First | Current |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Gap, after page 1

Shown when Kind Many pages, Place Middle or Last.

|  | When | Value |
| --- | --- | --- |
| Width | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Layout |  | row |
| Align |  | centre, centre |

#### Gap, after page 1 > Dots

Shown when Kind Many pages, Place Middle or Last.

|  | When | Value |
| --- | --- | --- |
| Words |  | … |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/tertiary` |

#### Pages 2 to 5

Shown when Kind Many pages, Place First. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 2, 3, 4 and 5 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State |  | Rest |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Pages 5 and 7

Shown when Kind Many pages, Place Middle. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 5 and 7, on each side of page 6 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State |  | Rest |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Page 6

Shown when Kind Many pages, Place Middle. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 6 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State |  | Current |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Pages 8 to 11

Shown when Kind Many pages, Place Last. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 8, 9, 10 and 11 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State |  | Rest |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Gap, before page 12

Shown when Kind Many pages, Place First or Middle.

|  | When | Value |
| --- | --- | --- |
| Width | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
| Layout |  | row |
| Align |  | centre, centre |

#### Gap, before page 12 > Dots

Shown when Kind Many pages, Place First or Middle.

|  | When | Value |
| --- | --- | --- |
| Words |  | … |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/tertiary` |

#### Page 12

Shown when Kind Many pages. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 12 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State | Place First or Middle | Rest |
|  | Place Last | Current |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Page 2, of few

Shown when Kind Few pages. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 2 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State |  | Rest |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Page 3, of few

Shown when Kind Few pages. Turned on by *Page 3*. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 3 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State | Place First or Last | Rest |
|  | Place Middle | Current |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Page 4, of few

Shown when Kind Few pages. Turned on by *Page 4*. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 4 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State |  | Rest |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Page 5, of few

Shown when Kind Few pages. Turned on by *Page 5*. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 5 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State | Place First or Middle | Rest |
|  | Place Last | Current |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Page 6, of few

Shown when Kind Few pages. Turned on by *Page 6*. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 6 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State |  | Rest |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Page 7, of few

Shown when Kind Few pages. Turned on by *Page 7*. A [Page button](../page-button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Number |  | 7 |
| Its Size | Size M | M |
|  | Size S | S |
| Its State |  | Rest |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |

#### Words

Shown when Kind Compact.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/4` |
| Padding |  | 0, `space/6` |
| Align |  | centre, centre |

#### Words > Current page

Shown when Kind Compact.

|  | When | Value |
| --- | --- | --- |
| Words |  | the page, such as 6 |
| Width |  | hug |
| Least width |  | 14 |
| Height |  | hug |
| Text style |  | `text/label/m-medium` |
| Text sits |  | at the end |
| Colour |  | `ink/primary` |

#### Words > Of all pages

Shown when Kind Compact.

|  | When | Value |
| --- | --- | --- |
| Words |  | how many there are, such as of 12 |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/secondary` |

#### Next

A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Ghost |
| Its Size | Size M | M |
|  | Size S | S |
| Its Shape |  | Rounded |
| Its State | Place First or Middle | Default |
|  | Place Last | Disabled |
| Icon |  | chevron-right |
| Width |  | hug |
| Height | Size M | `size/button-m` |
|  | Size S | `size/button-s` |
