<!-- Made by tools/build.py from the .json file of each component. Change that, not this. -->

# Dependencies

Which components are built from which others. A change to one reaches everything built from it.

![Which components are built from which others](dependencies.png)

The picture is taken now and then, so it can be a little behind. The links below are made from the components themselves and are always up to date. A name in the picture with no link below has no page here yet. Icons are in the picture only: they are all on [their own page](../icons/README.md).

## What each is built from, and what it reaches

| Component | Built from | Used in | And through those |
| --- | --- | --- | --- |
| [Badge](../components/badge/README.md) |  | [Card](../components/card/README.md) |  |
| [Banner](../components/banner/README.md) | [Button](../components/button/README.md) |  |  |
| [Button](../components/button/README.md) |  | [Banner](../components/banner/README.md), [Button group](../components/button-group/README.md), [Card](../components/card/README.md), [Dialog](../components/dialog/README.md), [Pagination](../components/pagination/README.md), [Popover](../components/popover/README.md), [Popover with button](../components/popover/README.md#popover-with-button), [Table cell](../components/table/README.md#table-cell) | [Celled table](../components/table/README.md#celled-table), [List table](../components/table/README.md#list-table), [Table row](../components/table/README.md#table-row) |
| [Button group](../components/button-group/README.md) | [Button](../components/button/README.md) |  |  |
| [Card](../components/card/README.md) | [Badge](../components/badge/README.md), [Button](../components/button/README.md), [Divider](../components/divider/README.md) |  |  |
| [Celled table](../components/table/README.md#celled-table) | [Table header row](../components/table/README.md#table-header-row), [Table row](../components/table/README.md#table-row) |  |  |
| [Checkbox](../components/checkbox/README.md) |  | [Dialog](../components/dialog/README.md), [Table cell](../components/table/README.md#table-cell), [Table header cell](../components/table/README.md#table-header-cell) | [Celled table](../components/table/README.md#celled-table), [List table](../components/table/README.md#list-table), [Table header row](../components/table/README.md#table-header-row), [Table row](../components/table/README.md#table-row) |
| [Combo box](../components/combo-box/README.md) | [Menu](../components/menu/README.md), [Menu item](../components/menu/README.md#menu-item) |  |  |
| [Dialog](../components/dialog/README.md) | [Button](../components/button/README.md), [Checkbox](../components/checkbox/README.md), [Divider](../components/divider/README.md), [Form field](../components/form-field/README.md) |  |  |
| [Divider](../components/divider/README.md) |  | [Card](../components/card/README.md), [Dialog](../components/dialog/README.md), [Popover](../components/popover/README.md), [Toolbar divider](../components/floating-toolbar/README.md#toolbar-divider) | [Popover with button](../components/popover/README.md#popover-with-button) |
| [Docked toolbar](../components/docked-toolbar/README.md) | [Tool](../components/tool/README.md) |  |  |
| [Floating toolbar](../components/floating-toolbar/README.md) | [Tool](../components/tool/README.md) |  |  |
| [Form field](../components/form-field/README.md) | [Text field](../components/text-field/README.md) | [Dialog](../components/dialog/README.md), [Popover](../components/popover/README.md) | [Popover with button](../components/popover/README.md#popover-with-button) |
| [Key cap](../components/key-cap/README.md) |  | [Key hint](../components/key-hint/README.md), [Menu item](../components/menu/README.md#menu-item), [Tooltip](../components/tooltip/README.md) | [Combo box](../components/combo-box/README.md), [Menu](../components/menu/README.md) |
| [Key hint](../components/key-hint/README.md) | [Key cap](../components/key-cap/README.md) |  |  |
| [List](../components/list/README.md) | [List row](../components/list/README.md#list-row) |  |  |
| [List row](../components/list/README.md#list-row) |  | [List](../components/list/README.md) |  |
| [List table](../components/table/README.md#list-table) | [Table header row](../components/table/README.md#table-header-row), [Table row](../components/table/README.md#table-row) |  |  |
| [Menu](../components/menu/README.md) | [Menu divider](../components/menu/README.md#menu-divider), [Menu item](../components/menu/README.md#menu-item) | [Combo box](../components/combo-box/README.md) |  |
| [Menu divider](../components/menu/README.md#menu-divider) |  | [Menu](../components/menu/README.md) | [Combo box](../components/combo-box/README.md) |
| [Menu item](../components/menu/README.md#menu-item) | [Key cap](../components/key-cap/README.md) | [Combo box](../components/combo-box/README.md), [Menu](../components/menu/README.md) |  |
| [Page button](../components/page-button/README.md) |  | [Pagination](../components/pagination/README.md) |  |
| [Pagination](../components/pagination/README.md) | [Button](../components/button/README.md), [Page button](../components/page-button/README.md) |  |  |
| [Popover](../components/popover/README.md) | [Button](../components/button/README.md), [Divider](../components/divider/README.md), [Form field](../components/form-field/README.md) | [Popover with button](../components/popover/README.md#popover-with-button) |  |
| [Popover with button](../components/popover/README.md#popover-with-button) | [Button](../components/button/README.md), [Popover](../components/popover/README.md) |  |  |
| [Segment](../components/segmented-button/README.md#segment) |  | [Segmented button](../components/segmented-button/README.md) |  |
| [Segmented button](../components/segmented-button/README.md) | [Segment](../components/segmented-button/README.md#segment) |  |  |
| [Status dot](../components/table/README.md#status-dot) |  | [Table cell](../components/table/README.md#table-cell) | [Celled table](../components/table/README.md#celled-table), [List table](../components/table/README.md#list-table), [Table row](../components/table/README.md#table-row) |
| [Table cell](../components/table/README.md#table-cell) | [Button](../components/button/README.md), [Checkbox](../components/checkbox/README.md), [Status dot](../components/table/README.md#status-dot) | [Table row](../components/table/README.md#table-row) | [Celled table](../components/table/README.md#celled-table), [List table](../components/table/README.md#list-table) |
| [Table header cell](../components/table/README.md#table-header-cell) | [Checkbox](../components/checkbox/README.md) | [Table header row](../components/table/README.md#table-header-row) | [Celled table](../components/table/README.md#celled-table), [List table](../components/table/README.md#list-table) |
| [Table header row](../components/table/README.md#table-header-row) | [Table header cell](../components/table/README.md#table-header-cell) | [Celled table](../components/table/README.md#celled-table), [List table](../components/table/README.md#list-table) |  |
| [Table row](../components/table/README.md#table-row) | [Table cell](../components/table/README.md#table-cell) | [Celled table](../components/table/README.md#celled-table), [List table](../components/table/README.md#list-table) |  |
| [Text field](../components/text-field/README.md) |  | [Form field](../components/form-field/README.md) | [Dialog](../components/dialog/README.md), [Popover](../components/popover/README.md), [Popover with button](../components/popover/README.md#popover-with-button) |
| [Tool](../components/tool/README.md) |  | [Docked toolbar](../components/docked-toolbar/README.md), [Floating toolbar](../components/floating-toolbar/README.md) |  |
| [Toolbar divider](../components/floating-toolbar/README.md#toolbar-divider) | [Divider](../components/divider/README.md) |  |  |
| [Tooltip](../components/tooltip/README.md) | [Key cap](../components/key-cap/README.md) |  |  |

## On their own

Built from no other component, and used in none: [Field](../components/field/README.md), [Filter chip](../components/filter-chip/README.md), [Input chip](../components/input-chip/README.md), [List heading](../components/list/README.md#list-heading), [Menu field](../components/menu-field/README.md), [Menu heading](../components/menu/README.md#menu-heading), [Radio](../components/radio/README.md), [Search field](../components/search-field/README.md), [Slider](../components/slider/README.md), [Split button](../components/split-button/README.md), [Switch](../components/switch/README.md), [Text area](../components/text-area/README.md).
