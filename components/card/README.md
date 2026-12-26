<!-- Made by tools/build.py from card.json. Change that, not this. -->

# Card

A card for one thing to open: a picture, its name and a line about it.

![Options](options.png)

## When to use it

- For a set of things to browse, each opened with a press: projects, folders, places.
- To hold a form, with its buttons in the foot: see [Forms](../forms/README.md).

## When to use something else

- For many things compared by the same facts, use a [Table](../table/README.md).

## Anatomy

One and a half times the size.

![Anatomy](anatomy.png)

- Padding, shaded: 6 round the picture, 16 either side of the words and at the foot.
- Card Image: fills the height the words leave, never under 96 (size/card-image-min). 16 by 9 at the default 370 by 268.
- Card Image corners: 6 at the top, the card’s 12 less the 6 between them, so they follow the card’s. 8 at the foot.
- Card Header: 14 under the picture. Card Title in Label M Medium, on one line.
- Card Action: at the right end of the title, a word badge.
- Card Description: Label S, 2 under the title.
- Card Content: 6 under the header. Card Footer: 12 under what is above it.

What is inside what:

```text
Card
├─ Card Image
├─ Card Header
│  ├─ Card Title
│  ├─ Card Description
│  └─ Card Action
├─ Card Content
└─ Card Footer
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Title | Any words | Card title | Its name, on one line. |
| Description | Any words | Folder · 9 Dec 2026 | A line about it. |
| Has image | On, off | On | Shows the picture. |
| Has description | On, off | On | Shows the line. |
| Has action | On, off | Off | Shows a word badge at the right of the title. |
| Has content | On, off | Off | Shows the content. |
| Has footer | On, off | Off | Shows the foot. |
| Content | Anything |  | A few words by default, or anything else, 16 apart. A form puts its fields here. |
| Has dividers | On, off | Off | Adds a [Divider](../divider/README.md) across the whole card under the header and above the foot, with 16 on each side. |
| Actions | Anything |  | Two small buttons in a row by default, or any buttons. |
| Kind | Elevated, Filled, Outlined | Elevated | Elevated, the main one, is raised with a shadow. Filled is sunk into the page. Outlined has only a line. |
| State | Rest, Hover, Selected | Rest | What is happening to it now. A card that only holds things stays at Rest. |

## How it looks and behaves

- 370 by 268 to start with; both can be set. The card keeps the height it is given, and the picture takes what the other parts leave, never under 96 (size/card-image-min), so a picture in it is cropped to fit.
- A card with no picture takes the height of what is in it, or it would keep empty room at the foot.
- Hover lays `fill/highlight` over the whole card.
- Selected adds a 1.5 ring in `border/focus`, 3 outside in all.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Card

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width |  | 370 |
| Height |  | 268 |
| Layout |  | column |
| Padding |  | `space/6`, `space/6`, `space/16`, `space/6` |
| Align |  | start, start |
| Fill | Kind Elevated | `surface/elevated` |
|  | Kind Filled | `surface/sunken` |
|  | Kind Outlined | `surface/ground` |
| Line | Kind Elevated | `border/hairline` |
|  | Kind Filled | none |
|  | Kind Outlined | `border/control` |
| Line width | Kind Elevated or Outlined | 0.5 |
|  | Kind Filled | none |
| Line sits | Kind Elevated or Outlined | inside |
|  | Kind Filled | none |
| Radius |  | `radius/card` |
| Shadow | Kind Elevated | `shadow/card` |
|  | Kind Filled or Outlined | none |

#### Card Image

Turned on by *Has image*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | fill |
| Least height |  | `size/card-image-min` |
| Fill |  | `fill/highlight` |
| Line |  | `border/hairline` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius |  | `radius/card-inner`, `radius/card-inner`, `radius/well`, `radius/well` |
| Clips |  | yes |

#### Card Header

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | grid |
| Gap |  | `space/2`, `space/6` |
| Padding |  | `space/14`, `space/10`, 0, `space/10` |

#### Card Header > Card Title

Its words are *Title*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m-medium` |
| Colour |  | `ink/primary` |

#### Card Header > Card Description

Turned on by *Has description*. Its words are *Description*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/s` |
| Colour |  | `ink/secondary` |

#### Card Header > Card Action

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Align |  | start, start |

#### Card Header > Card Action > Tag

Turned on by *Has action*. A [Badge](../badge/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Form |  | Word |
| Its Tone |  | Neutral |
| Width |  | hug |
| Height |  | `size/badge` |
| Least width |  | `size/badge` |

#### Divider

Turned on by *Has dividers*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | 26.5 |

#### Divider > Line

A [Divider](../divider/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Direction |  | Horizontal |
| Placed |  | left -6, right -6, top 16 |
| Height |  | `line/hairline` |

#### Card Content

Turned on by *Has content*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Padding |  | `space/6`, `space/10`, 0, `space/10` |
| Align |  | start, start |

#### Card Content > Content

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap |  | `space/16` |
| Align |  | start, start |

#### Card Content > Content > Words

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/label/m` |
| Colour |  | `ink/secondary-strong` |

#### Divider 2

Turned on by *Has dividers*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | 20.5 |

#### Divider 2 > Line

A [Divider](../divider/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Direction |  | Horizontal |
| Placed |  | left -6, right -6, top 16 |
| Height |  | `line/hairline` |

#### Card Footer

Turned on by *Has footer*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding |  | `space/12`, `space/10`, 0, `space/10` |
| Align |  | start, start |

#### Card Footer > Actions

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/8` |
| Align |  | start, centre |

#### Card Footer > Actions > Primary

A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Primary dark |
| Its Size |  | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-s` |

#### Card Footer > Actions > Secondary

A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Outline |
| Its Size |  | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-s` |

#### Hover

Shown when State Hover.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left 0, right 0, top 0, bottom 0 |
| Fill |  | `fill/highlight` |
| Radius |  | `radius/card` |

#### Selection

Shown when State Selected.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left -3, right -3, top -3, bottom -3 |
| Line |  | `border/focus` |
| Line width |  | 1.5 |
| Line sits |  | inside |
| Radius |  | 15 |
