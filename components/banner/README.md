<!-- Made by tools/build.py from banner.json. Change that, not this. -->

# Banner

A message that stays in place until it is dealt with, about the page, the panel or the work in it. Every banner can be closed.

![Options](options.png)

## When to use it

- For something that stays true until someone acts on it: a failed sync, a plan about to end, a new way of doing something.

## When to use something else

- For a question that has to be answered before going on, use a [Dialog](../dialog/README.md).
- For a passing note that leaves by itself, a banner is too much. Weave has no part for that yet.

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Title | Any words | Title | The first line. |
| Message | Any words | A short message about what happened and what to do next. | What happened and what to do next. |
| Has title | On, off | On | Shows the title. |
| Has outline | On, off | Off | Adds a 0.5 line in the tone’s border colour (border/control on Neutral). |
| Tone | Neutral, Info, Success, Warning, Danger | Neutral | Neutral for general notes, Info for something worth knowing, Success when something worked, Warning when something needs care, Danger when something failed. |
| Placement | Inline, Page | Inline | Inline sits inside content, 12 round. Page runs across the top of a window or panel, square, with a line below. |
| Actions | Close, Action and close | Close | Close alone, or a main action before it. |

## How it looks and behaves

- The ground is the tone’s own colour, solid, so nothing behind the banner shows through.
- There is no icon: the colour alone says the tone, so the title should say it too.
- Close is an Outline small button. The action before it is a Primary dark small button.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant, inline

Each cell: Close, then Action and close.

![Every variant, inline](every-variant-inline.png)

### Every variant, page

Each cell: Close, then Action and close.

![Every variant, page](every-variant-page.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words. Its width is its place’s: 480 and 960 are only the sizes it is drawn at.

### Banner

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Placement Inline | 480 |
|  | Placement Page | 960 |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/12` |
| Padding |  | `space/14`, `space/20` |
| Align |  | start, start |
| Fill | Tone Neutral | `fill/banner-neutral` |
|  | Tone Info | `fill/banner-info` |
|  | Tone Success | `fill/banner-success` |
|  | Tone Warning | `fill/banner-warning` |
|  | Tone Danger | `fill/banner-danger` |
| Radius | Placement Inline | `radius/card` |
|  | Placement Page | none |
| Line | Placement Inline | none |
|  | Placement Page | `border/hairline` |
| Line width | Placement Inline | none |
|  | Placement Page | 0, 0, `line/hairline`, 0 |
| Line sits | Placement Inline | none |
|  | Placement Page | inside |

#### Words

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap |  | `space/2` |
| Align |  | start, start |

#### Words > Title

Turned on by *Has title*. Its words are *Title*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/body/m-strong` |
| Colour |  | `ink/primary` |

#### Words > Message

Its words are *Message*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/body/m` |
| Colour |  | `ink/secondary-strong` |

#### Words > Actions

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding |  | `space/12`, 0, 0, 0 |
| Align |  | start, start |

#### Words > Actions > Secondary

A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Outline |
| Its Size |  | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-s` |

#### Outline

Turned on by *Has outline*.

|  | When | Value |
| --- | --- | --- |
| Placed |  | left 0, right 0, top 0, bottom 0 |
| Line | Tone Neutral | `border/control` |
|  | Tone Info | `border/info` |
|  | Tone Success | `border/success` |
|  | Tone Warning | `border/warning` |
|  | Tone Danger | `border/danger` |
| Line width |  | 0.5 |
| Line sits |  | inside |
| Radius | Placement Inline | `radius/card` |
|  | Placement Page | none |

#### Words > Actions > Primary

Shown when Actions Action and close. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Primary dark |
| Its Size |  | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-s` |
