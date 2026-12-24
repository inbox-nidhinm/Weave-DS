<!-- Made by tools/build.py from badge.json. Change that, not this. -->

# Badge

A small mark on another part: a count, a dot that says something is new, or a word beside text.

![Options](options.png)

## When to use it

- To count what is waiting: Number, which shows 99+ past 99.
- To say something is new without counting it: Dot.
- To name a state beside text, such as New or Beta: Word.

## When to use something else

- For how a row in a table stands, use the Status dot in [Table](../table/README.md).

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Count | Any words | 3 | The number shown, in the Number form. |
| Word | Any words | New | The word shown, in the Word form. |
| Form | Number, Dot, Word | Number | What kind of mark it is. |
| Tone | Notification, Accent, Neutral | Notification | Notification for what is waiting for someone, Accent for news, Neutral for quiet counts. |

## How it looks and behaves

- A number badge is as wide as it is high at the least, and grows with its number.
- On an icon, it sits at the icon’s top right corner. Beside a label, it follows the words.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Every variant

Each cell: Notification, Accent, Neutral.

![Every variant](every-variant.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Badge

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Form Number or Word | hug |
|  | Form Dot | `size/badge-dot` |
| Height | Form Number or Word | `size/badge` |
|  | Form Dot | `size/badge-dot` |
| Least width | Form Number or Word | `size/badge` |
|  | Form Dot | none |
| Layout | Form Number or Word | row |
|  | Form Dot | none |
| Padding | Form Number | 0, `space/4`, 1, `space/4` |
|  | Form Dot | none |
|  | Form Word | 0, `space/6`, 1, `space/6` |
| Align | Form Number or Word | centre, centre |
|  | Form Dot | none |
| Fill | Form Number or Dot, Tone Notification | `fill/notification` |
|  | Form Number or Dot, Tone Accent | `fill/accent` |
|  | Form Number or Dot, Tone Neutral | `fill/neutral` |
|  | Form Word, Tone Notification | `fill/notification-highlight` |
|  | Form Word, Tone Accent | `fill/accent-highlight` |
|  | Form Word, Tone Neutral | `fill/highlight-strong` |
| Radius |  | `radius/pill` |

#### Count

Shown when Form Number. Its words are *Count*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/s-medium` |
| Colour | Tone Notification | `ink/on-notification` |
|  | Tone Accent | `ink/on-accent` |
|  | Tone Neutral | `ink/primary` |
| Text align |  | centre |

#### Word

Shown when Form Word. Its words are *Word*.

|  | When | Value |
| --- | --- | --- |
| Width |  | hug |
| Height |  | hug |
| Text style |  | `text/label/s-medium` |
| Colour | Tone Notification | `ink/notification` |
|  | Tone Accent | `ink/accent-strong` |
|  | Tone Neutral | `ink/secondary-strong` |
| Text align |  | centre |
