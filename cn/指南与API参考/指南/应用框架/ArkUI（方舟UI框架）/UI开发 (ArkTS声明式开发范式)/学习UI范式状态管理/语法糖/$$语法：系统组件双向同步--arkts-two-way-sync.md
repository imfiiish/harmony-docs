---
title: "$$语法：系统组件双向同步"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-two-way-sync
fileName: arkts-two-way-sync
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 学习UI范式状态管理 > 语法糖"
updated: "2026-11-30 07:11:58"
---
# $$语法：系统组件双向同步

$$运算符为系统组件提供TS变量的引用，使得TS变量和系统组件的内部状态保持同步。

内部状态的具体含义取决于组件。例如，[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件的text参数。

#### 使用规则

- 当前$$支持基础类型变量，当该变量使用[@State](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-state)、[@Link](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-link)、[@Prop](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-prop)、[@Provide](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-provide-and-consume)等状态管理V1装饰器装饰，或者[@Local](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-local)等状态管理V2装饰器装饰时，变量值的变化会触发UI刷新。
- 当前$$支持的组件和通用属性：
  | 组件 | 支持的参数/属性 | 起始API版本 |
  | --- | --- | --- |
  | [Checkbox](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-checkbox) | select | 10 |
  | [CheckboxGroup](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-checkboxgroup) | selectAll | 10 |
  | [DatePicker](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-datepicker) | selected | 10 |
  | [TimePicker](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-timepicker) | selected | 10 |
  | [MenuItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-menuitem) | selected | 10 |
  | [Panel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-panel) | mode | 10 |
  | [Radio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-radio) | checked | 10 |
  | [Rating](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-rating) | rating | 10 |
  | [Search](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-search) | value | 10 |
  | [SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer) | showSideBar | 10 |
  | [Slider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-slider) | value | 10 |
  | [Stepper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-stepper) | index | 10 |
  | [Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper) | index | 10 |
  | [Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs) | index | 10 |
  | [TextArea](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textarea) | text | 10 |
  | [TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput) | text | 10 |
  | [TextPicker](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textpicker) | selected、value | 10 |
  | [Toggle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-toggle) | isOn | 10 |
  | [AlphabetIndexer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-alphabet-indexer) | selected | 10 |
  | [Select](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-select) | selected、value | 10 |
  | [BindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) | isShow | 10 |
  | [BindContentCover](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-modal-transition#bindcontentcover) | isShow | 10 |
  | [Refresh](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-refresh) | refreshing | 8 |
  | [GridItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-griditem) | selected | 10 |
  | [ListItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-listitem) | selected | 10 |

#### 使用示例

以[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件的text参数为例：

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
      // $$运算符为系统组件提供TS变量的引用，使得TS变量和系统组件的内部状态保持同步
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/i9qdG13pSAK6pXsG0rK6nA/zh-cn_image_0000002797991076.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E421D5975C296C644EAABFF38E3F822F15522B917CC83414362110F04A93AFA)
