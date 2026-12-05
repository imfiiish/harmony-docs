---
title: "!! Syntax: Enabling Two-Way Binding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding
fileName: arkts-new-binding
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > Syntax Sugar"
updated: "2026-12-02 11:51:32"
---
# !! Syntax: Enabling Two-Way Binding

In state management V1, [$$](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-two-way-sync) is recommended for implementing two-way binding for built-in components.

In state management V2, the **!!** syntax is recommended for unified two-way binding handling.

The **!!** syntax is supported since API version 12.

#### Overview

The !! two-way binding syntax is syntactic sugar that facilitates two-way data binding for developers. It is used to initialize properties decorated by [@Param](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-param) and events decorated by [@Event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-event) in child components. The @Event method name must be declared as "$" + the @Param property name. For details, see [Use Scenarios](#use-scenarios).

- When !! is used, changes in the parent component are synchronized to the child component, and vice versa, achieving two-way synchronization.
- If !! is not used, changes flow only from the parent to the child, which means one-way synchronization.

#### Use Scenarios

#### Two-Way Binding Between Custom Components

1. In the **Index** component, construct a child **Star** component and use **!!** to enable two-way binding for the **value** attribute. This automatically initializes the child component's **@Param value** and **@Event $value**.
  Two-way binding syntax sugar used with the @Param and @Event decorators.
  ```
  Star({ value: this.value, $value: (val: number) => { this.value = val; } })
  ```
  The preceding syntax can be simplified as the **!!** syntactic sugar:
  ```
  Star({ value: this.value!! })
  ```
2. Use the **@Param value** and **@Event $value** syntax to implement two-way binding of custom components.
  ```
  @Entry
  @ComponentV2
  struct Index {
    @Local value: number = 0;
  
    build() {
      Column() {
        Text(`${this.value}`)
        // Click the Button in Index to change the value. The Text components in the parent component Index and child component Star are synchronously updated.
        Button(`change value in parent component`).onClick(() => {
          this.value++;
        })
        // Use the @Param and @Event syntax to implement two-way binding of custom components.
        Star({ value: this.value, $value: (val: number) => { this.value = val; } })
        // ...
      // ...
      }
    }
  }
  
  @ComponentV2
  struct Star {
    @Param value: number = 0;
    @Event $value: (val: number) => void = (val: number) => {};
  
    build() {
      Column() {
        Text(`${this.value}`)
        // Click the Button in the child component Star to call the `this.$value(10)` method. The Text components in the parent component Index and child component Star are synchronously updated.
        Button(`change value in child component`).onClick(() => {
          this.$value(10);
        })
      }
    }
  }
  ```
3. Use the **!!** syntax sugar to implement two-way binding of custom components.
  ```
  @Entry
  @ComponentV2
  struct Index {
    @Local value: number = 0;
  
    build() {
      Column() {
        Text(`${this.value}`)
        // Clicking the button in Index (parent) increments the value of value, and the Text components in both Index and Star (child) are updated.
        Button(`change value in parent component`).onClick(() => {
          this.value++;
        })
        // Use the !! syntax sugar to implement two-way binding of custom components.
        Star({ value: this.value!! })
        // ...
      }
    }
  }
  
  @ComponentV2
  struct Star {
    @Param value: number = 0;
    @Event $value: (val: number) => void = (val: number) => {};
  
    build() {
      Column() {
        Text(`${this.value}`)
        // Clicking the button in Star (child) calls this.$value(10), and the Text components in both Index and Star are updated.
        Button(`change value in child component`).onClick(() => {
          this.$value(10);
        })
      }
    }
  }
  ```

**Constraints**

- !! does not support two-way binding across multiple layers of parent-child components.
- !! cannot be used together with @Event. Since API version 18, using !! to pass parameters to a child component's @Event method causes a compilation error.
- Using three or more exclamation marks (such as !!! and !!!!) does not enable two-way binding.

#### Two-Way Binding Between Built-in Component Parameters

The **!!** operator passes a TypeScript variable by reference to a built-in component, ensuring the variable's value and the component's internal state stay in sync. To use this operator, append it to the variable name, for example, **isShow!!**.

The meaning of the internal state is determined by the component or attribute. For example, the isShow parameter of the [bindMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindmenu11) attribute.

```
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = 'click show Menu';
const DOMAIN = 0xFF00;

@Entry
@ComponentV2
struct BindMenuInterface {
  @Local isShow: boolean = false;

  build() {
    Column() {
      Row() {
        Text('click show Menu')
          .bindMenu(this.isShow!!, // Two-way binding.
            [
              {
                value: 'Menu1',
                action: () => {
                  hilog.info(DOMAIN, TAG, 'handle Menu1 click');
                }
              },
              {
                value: 'Menu2',
                action: () => {
                  hilog.info(DOMAIN, TAG, 'handle Menu2 click');
                }
              },
            ])
      }.height('50%')
      
      Text('isShow: ' + this.isShow).fontSize(18).fontColor(Color.Red)
      Row() {
        Button('Click')
          .onClick(() => {
            this.isShow = true;
          })
          .width(100)
          .fontSize(20)
          .margin(10)
      }
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/CoDHGUcgRS6-r-1Z7xsfTg/en-us_image_0000002800108882.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=F530C0DD223E5E898F0D9E341228DD37D111D9FEC253D2FA77FC3B95B3B19AF6)

**Rules of Use**

- Currently, two-way binding with !! supports variables of basic types. When such variables are decorated with state management V1 decorators such as [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state), or state management V2 decorators such as [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local), changes in variable values will trigger UI updates.
  | Attribute | Supported Parameter | Initial API Version |
  | --- | --- | --- |
  | [bindMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindmenu11) | isShow | 18 |
  | [bindContextMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindcontextmenu12) | isShown | 18 |
  | [bindPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#bindpopup) | show | 18 |
  | [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#textinputoptions) | text | 18 |
  | [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#textareaoptions) | text | 18 |
  | [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#searchoptions18) | value | 18 |
  | [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) | isShow | 18 |
  | [bindContentCover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-modal-transition#bindcontentcover) | isShow | 18 |
  | [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) | [sideBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth) | 18 |
  | [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) | [navBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9) | 18 |
  | [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle#toggleoptions18) | isOn | 18 |
  | [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox) | [select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox#select) | 18 |
  | [CheckboxGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup) | [selectAll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup#selectall) | 18 |
  | [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio) | [checked](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio#checked) | 18 |
  | [Rating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-rating#ratingoptions18) | rating | 18 |
  | [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider#slideroptions) | value | 18 |
  | [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select) | [selected](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#selected) | 18 |
  | Select | [value](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#value) | 18 |
  | [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) | [selected](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem#selected) | 18 |
