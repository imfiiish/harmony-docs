---
title: "$$ Syntax: Implementing Two-Way Synchronization for Built-in Components"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-two-way-sync
fileName: arkts-two-way-sync
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > Syntax Sugar"
updated: "2026-12-02 11:51:22"
---
# $$ Syntax: Implementing Two-Way Synchronization for Built-in Components

The **$$** operator provides a TypeScript variable by-reference to a built-in component so that the variable's value and the component's internal state are kept in sync.

The specific meaning of "internal state" varies by component. For example, for the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component, it refers to the **text** parameter.

#### Usage Rules

- Currently, **$$** supports variables of basic types. When such variables are decorated with state management V1 decorators such as [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state), [@Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link), [@Prop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-prop), and [@Provide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume), or state management V2 decorators such as [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local), changes in variable values will trigger UI updates.
- Components and common attributes supported by $:
  | Component | Parameter/Attribute | Initial API Version |
  | --- | --- | --- |
  | [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox) | select | 10 |
  | [CheckboxGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup) | selectAll | 10 |
  | [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker) | selected | 10 |
  | [TimePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker) | selected | 10 |
  | [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) | selected | 10 |
  | [Panel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-panel) | mode | 10 |
  | [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio) | checked | 10 |
  | [Rating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-rating) | rating | 10 |
  | [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) | value | 10 |
  | [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) | showSideBar | 10 |
  | [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) | value | 10 |
  | [Stepper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepper) | index | 10 |
  | [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) | index | 10 |
  | [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) | index | 10 |
  | [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea) | text | 10 |
  | [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) | text | 10 |
  | [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker) | selected, value | 10 |
  | [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle) | isOn | 10 |
  | [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer) | selected | 10 |
  | [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select) | selected, value | 10 |
  | [BindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) | isShow | 10 |
  | [BindContentCover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-modal-transition#bindcontentcover) | isShow | 10 |
  | [Refresh](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh) | refreshing | 8 |
  | [GridItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem) | selected | 10 |
  | [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem) | selected | 10 |

#### Example

Take the **text** parameter of the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component as an example:

```
@Entry
@Component
struct TextInputExample {
  @State text: string = '';
  controller: TextInputController = new TextInputController();

  build() {
    Column({ space: 20 }) {
      Text(this.text)
        .fontSize(20)
        .margin(10)
      // The $$ operator provides a reference to a TS variable for a system component, keeping the TS variable synchronized with the internal state of the system component.
      TextInput({ text: $$this.text, placeholder: 'input your word...', controller: this.controller })
        .placeholderColor(Color.Grey)
        .placeholderFont({ size: 14, weight: 400 })
        .caretColor(Color.Blue)
        .width(300)
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/2p6TBthcSxW-VzHLQyM51Q/en-us_image_0000002800268822.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF3EE5728C0B11C45FC7043199FBCE57E722C0F5CE44F4477E74498A2CE2BA47)
