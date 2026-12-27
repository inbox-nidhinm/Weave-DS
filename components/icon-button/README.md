<!-- Made by tools/build.py from icon-button.json. Change that, not this. -->

# Icon button

The Button with one icon and nothing else. It has every kind, size, shape and state the Button has.

![Sizes](sizes.png)

## When to use it

- Where the icon is well known and room is tight: the end of a row, the corner of a dialog.

## When to use something else

- Where the icon alone could be misread, use a [Button](../button/README.md) with words.
- In a toolbar, use a [Tool](../tool/README.md).

## Anatomy

Three times the size.

![Anatomy](anatomy.png)

- Space round the icon, shaded: 8 on every side at M, so the button is as wide as it is high.
- It is the Button with its words off and one icon on.
- Icon: 12, 14, 16, 16 and 20 from XS to XL, in a button 24, 28, 32, 40 and 48 square.
- With no words, it is named in a tooltip.

What is inside what:

```text
Icon button
└─ Start icon
```

## How it looks and behaves

- It is a [Button](../button/README.md) with Has label off and Has start icon on. Every value is the Button’s.
- It is as wide as it is high: 24, 28, 32, 40 and 48 from XS to XL.
- With no words, it is always named in a [Tooltip](../tooltip/README.md), and read out by that name.

## Pictures

Every one is drawn at twice the size: open it to see it closer.

### States

Each cell: Default, Hover, Pressed, Focus, Disabled, in M.

![States](states.png)
