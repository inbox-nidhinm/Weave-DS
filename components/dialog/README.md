<!-- Made by tools/build.py from dialog.json. Change that, not this. -->

# Dialog

A question or a short task that has to be dealt with before going back to the page.

![In place](dialog-in-place.png)

## When to use it

- Alert, for a question or bad news: Save changes?, Leave without saving?
- Form, for a short task: Rename, New folder, Invite people.
- Content, for reading or browsing: What’s new, terms, shortcuts.

## When to use something else

- For a message that needs no answer, use a [Banner](../banner/README.md).
- For a panel that stays open beside the page, a dialog is the wrong part. Weave has no drawer yet.

## Anatomy

One and a half times the size.

![Anatomy](anatomy.png)

- Frame: 480 wide (width/dialog-m), 16 round (radius/dialog), `surface/elevated`, solid, with the `shadow/dialog` shadow.
- Padding, shaded: 20 at every edge (space/20).
- Icon: 24, `ink/secondary-strong`; `ink/danger` on Danger. 12 above the title (space/12). Off by default; Has icon turns it on.
- Title: Title M, `ink/primary`.
- Description: Body M, `ink/secondary`, 6 under the title (space/6). On by default.
- Content: a place 16 under the header (space/16), for fields or reading. It shows at most 320 (height/dialog-body), then scrolls.
- Footer: 20 under the content. Buttons M, 8 apart (space/8), the main one last. Has check adds a checkbox at the left; Three adds a Link.
- Close: a Ghost icon button, 16 from the top and the right. Form and Content only; on by default.

What is inside what:

```text
Dialog
├─ Dialog Header
│  ├─ Icon
│  └─ Heading
│     ├─ Title row
│     │  └─ Title
│     └─ Description
├─ Dialog Body
│  └─ Content
│     └─ Field
├─ Dialog Footer
│  ├─ Check
│  ├─ Quiet
│  ├─ Cancel
│  └─ Main
└─ Close
```

## Options

| Option | Can be | Starts as | What it does |
| --- | --- | --- | --- |
| Content | Anything |  | What the middle holds: fields, or words to read. |
| Title | Any words | Save changes to Launch film? | The question, or the name of the task. |
| Description | Any words | Your edits will be lost if you don’t save them. | One line under it. |
| Has icon | On, off | Off | Shows an icon above the title. |
| Has description | On, off | On | Shows the line. |
| Has check | On, off | Off | Shows a checkbox at the foot’s left, such as Don’t ask again. |
| Has close | On, off | On | Shows the close cross. Form and Content only. |
| Type | Alert, Form, Content | Alert | What it is for. An alert has no close cross, since it has to be answered. |
| Tone | Default, Danger | Default | Danger is for what cannot be undone: the main button is a Danger button, and the icon turns ink/danger. |
| Size | S, M, L | S | 384 wide for alerts, 480 for forms, 640 for reading. |
| Actions | Two, One, Three | Two | One is the main button. Two adds Cancel before it. Three adds a Link at the left as well, such as Don’t save. |

## How it looks and behaves

- It stands over the page, which is dimmed with `overlay/scrim`.
- Its height follows what is inside. The middle shows at most 320 (height/dialog-body), then scrolls.
- Buttons stand at the right, the main one last. Name them by what they do, Save or Delete, never Yes or OK.
- Content has a line under the header and another above the foot.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### Options

![Options](options.png)

### Every variant, alert

Size S. Each cell: Default, Danger.

![Every variant, alert](every-variant-alert.png)

### Every variant, form

Size M. Each cell: Default, Danger.

![Every variant, form](every-variant-form.png)

### Every variant, content

Size L. Each cell: Default, Danger.

![Every variant, content](every-variant-content.png)

## Every value

Each part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words.

### Dialog

#### Itself

|  | When | Value |
| --- | --- | --- |
| Width | Size S | `width/dialog-s` |
|  | Size M | `width/dialog-m` |
|  | Size L | `width/dialog-l` |
| Height |  | hug |
| Layout |  | column |
| Align |  | start, start |
| Fill |  | `surface/elevated` |
| Radius |  | `radius/dialog` |
| Clips |  | yes |
| Shadow |  | `shadow/dialog` |

#### Dialog Header

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap |  | `space/12` |
| Padding | Type Alert or Form | `space/20`, `space/20`, 0, `space/20` |
|  | Type Content | `space/20`, `space/20`, `space/16`, `space/20` |
| Align |  | start, start |

#### Dialog Header > Icon

Turned on by *Has icon*.

|  | When | Value |
| --- | --- | --- |
| Icon | Tone Default | info |
|  | Tone Danger | warning |
| Size |  | 24 |
| Colour | Tone Default | `ink/secondary-strong` |
|  | Tone Danger | `ink/danger` |

#### Dialog Header > Heading

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap |  | `space/6` |
| Align |  | start, start |

#### Dialog Header > Heading > Title row

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Align |  | start, start |
| Padding | Type Alert | none |
|  | Type Form or Content | 0, `space/20`, 0, 0 |

#### Dialog Header > Heading > Title row > Title

Its words are *Title*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/title/m` |
| Colour |  | `ink/primary` |

#### Dialog Header > Heading > Description

Turned on by *Has description*. Its words are *Description*.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/body/m` |
| Colour |  | `ink/secondary` |

#### Dialog Footer

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | row |
| Gap |  | `space/8` |
| Padding | Type Alert or Form | `space/20` |
|  | Type Content | `space/16`, `space/20`, `space/20`, `space/20` |
| Align |  | start, centre |

#### Dialog Footer > Check

Turned on by *Has check*. A [Checkbox](../checkbox/README.md).

|  | When | Value |
| --- | --- | --- |
| Its On |  | No |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/panel-row` |

#### Dialog Footer > Spacer

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | 1 |
| Layout |  | row |
| Align |  | start, start |

#### Dialog Footer > Cancel

Shown when Actions Two or Three. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Secondary dark |
| Its Size |  | M |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-m` |

#### Dialog Footer > Main

A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind | Tone Default | Primary dark |
|  | Tone Danger | Danger |
| Its Size |  | M |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | `size/button-m` |

#### Dialog Footer > Quiet

Shown when Actions Three. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Link |
| Its Size |  | M |
| Its Shape |  | Pill |
| Its State |  | Default |
| Width |  | hug |
| Height |  | hug |

#### Dialog Body

Shown when Type Form or Content.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Most height |  | `height/dialog-body` |
| Layout |  | column |
| Padding | Type Form | `space/16`, `space/20`, 0, `space/20` |
|  | Type Content | `space/16`, `space/20` |
| Align |  | start, start |
| Clips |  | yes |

#### Dialog Body > Content

Shown when Type Form or Content.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Layout |  | column |
| Gap | Type Form | `space/16` |
|  | Type Content | `space/12` |
| Align |  | start, start |
| Clips |  | yes |

#### Dialog Body > Content > Field

Shown when Type Form. A [Form field](../form-field/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Layout |  | Stacked |
| Its State |  | Default |
| Width |  | fill |
| Height |  | hug |

#### Close

Shown when Type Form or Content. Turned on by *Has close*. A [Button](../button/README.md).

|  | When | Value |
| --- | --- | --- |
| Its Kind |  | Ghost |
| Its Size |  | S |
| Its Shape |  | Pill |
| Its State |  | Default |
| Placed |  | right 16, top 16 |
| Width |  | hug |
| Height |  | `size/button-s` |

#### Divider

Shown when Type Content.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `line/hairline` |
| Fill |  | `border/hairline` |

#### Dialog Body > Content > Paragraph

Shown when Type Content.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | hug |
| Text style |  | `text/body/m` |
| Colour |  | `ink/primary` |

#### Divider 2

Shown when Type Content.

|  | When | Value |
| --- | --- | --- |
| Width |  | fill |
| Height |  | `line/hairline` |
| Fill |  | `border/hairline` |
