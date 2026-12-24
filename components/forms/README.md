<!-- Made by tools/build.py from forms.json. Change that, not this. -->

# Forms

Fields put together in a card: how far apart they stand, where the buttons go, and nine forms to start from.

## When to use it

- Simple forms, one column of fields with full-width buttons, for a page or a card of its own: signing up, writing in.
- Longer forms, with the buttons small in the card’s foot, for settings and tools.

## When to use something else

- For one or two fields asked in the middle of something else, use a Form [Dialog](../dialog/README.md).

## How it looks and behaves

- A form is a [Card](../card/README.md) with Has image off, and Has content, Has footer and Has dividers on.
- Each field is a [Form field](../form-field/README.md), 16 from the next.
- A form sent with a button uses checkboxes, never switches, as nothing takes effect until it is sent.

## Simple forms

One column of fields, with full-width buttons in the card’s foot.

### Anatomy

One and a half times the size.

![Anatomy](simple-anatomy.png)

- Gaps, shaded: 16 on each side of a divider, and 16 between fields.
- Dividers: a 0.5 `border/hairline` line across the whole card, under the header and above the foot. Has dividers turns them on.
- Fields: one Form field each, stacked: its name, the control, help when needed.
- Buttons: in the card’s foot, in its Actions. Medium, as wide as the form, 8 apart; the main one first.

What is inside what:

```text
Card
├─ Card Header
│  ├─ Card Title
│  └─ Card Description
├─ Divider
├─ Card Content
│  └─ Content
│     ├─ Name
│     ├─ Email
│     ├─ Topic
│     └─ Message
├─ Divider
└─ Card Footer
   └─ Actions
      └─ Buttons
         └─ Send message
```

### The forms

| Form | What it shows |
| --- | --- |
| Contact us | Stacked fields, a menu field, a text area with help, one full-width button. |
| Get the newsletter | One field and a full-width button. |
| Create an account | Fields, help under the password, a checkbox, two full-width buttons. |
| Reset your password | One field, a full-width button and a quiet one under it. |

![Simple forms](simple-every-form.png)

## Longer forms

Fields in a card, with the buttons in the card’s foot. Some put the names beside the controls.

### Anatomy

One and a half times the size.

![Anatomy](longer-anatomy.png)

- Name column, shaded: 58 wide, 8 from the controls.
- Every row is 28 high and 16 from the next, whatever its control.
- A control without a name of its own still starts in the controls column.
- Dividers: under the header and above the foot, across the whole card.
- Buttons: small, in the card’s foot, starting where the fields start.
- Forms sent with a button use checkboxes, never switches.

What is inside what:

```text
Card
├─ Card Header
│  ├─ Card Title
│  └─ Card Description
├─ Divider
├─ Card Content
│  └─ Content
│     ├─ Format
│     ├─ Size
│     │  ├─ Label
│     │  ├─ Width
│     │  └─ Height
│     ├─ Frame rate
│     ├─ Quality
│     │  ├─ Label
│     │  └─ Slider
│     └─ Sound
│        ├─ Label
│        └─ Include sound
├─ Divider
└─ Card Footer
   └─ Actions
      ├─ Primary
      └─ Secondary
```

### The forms

| Form | What it shows |
| --- | --- |
| New project | Stacked fields: text, a text area with help, a menu field, a combo box. |
| Export | Names beside the controls: a menu field, number fields with units, a slider, a checkbox. The buttons start where the fields start. |
| Invite people | A search field, a field in its error state, a menu field, a text area. |
| Notifications | Radio buttons and checkboxes in named groups. |
| Sign in | A placeholder, help under a field, a checkbox. |

![Longer forms](longer-every-form.png)
