---
title: "Attribute Modifier (AttributeModifier)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-extension-attributemodifier
fileName: arkts-user-defined-extension-attributemodifier
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Customization Capabilities > Modifier"
updated: "2026-12-02 11:51:44"
---
# Attribute Modifier (AttributeModifier)

#### Overview

The introduction of the [@Styles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-style) and [@Extend](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-extend) decorators in declarative syntax helps with reuse of custom styles, but they encounter limitations in certain scenarios:

- Both @Styles and @Extend are processed at compile time and do not support cross-file exports for reuse.
- @Styles only supports universal attributes and events, not component-specific attributes.
- While @Styles allows for polymorphic styles, it does not support parameter passing, which means it cannot expose certain properties externally.
- @Extend supports private attributes and events of specific components, but it does not support cross-file exports for reuse either.
- Neither @Styles nor @Extend supports service logic for dynamically determining whether to set certain attributes. They only allow setting all possible attributes using ternary expressions, which is inefficient when dealing with a large number of attributes.

To address the above issues, ArkUI introduces the **AttributeModifier** mechanism, which allows for dynamic modification of attributes through **Modifier** objects. The table below is a comparison of the capabilities between the **AttributeModifier** mechanism and the @Styles and @Extend decorators.

| Capability | @Styles | @Extend | AttributeModifier |
| --- | --- | --- | --- |
| Cross-file export | Not supported | Not supported | Supported |
| Universal attribute setting | Supported | Supported | Supported |
| Universal event setting | Supported | Supported | Partially supported |
| Component-specific attribute setting | Not supported | Supported | Partially supported |
| Component-specific event setting | Not supported | Supported | Partially supported |
| Parameter passing | Not supported | Supported | Supported |
| Polymorphic styles | Supported | Not supported | Supported |
| Service logic | Not supported | Not supported | Supported |

Clearly, when compared to @Styles and @Extend, **AttributeModifier** provides superior capabilities and flexibility. As it continues to evolve to encompass a full spectrum of attribute and event settings, **AttributeModifier** is the preferred choice for implementation.

#### API Definition

```
declare interface AttributeModifier<T> {

  applyNormalAttribute?(instance: T): void;

  applyPressedAttribute?(instance: T): void;

  applyFocusedAttribute?(instance: T): void;

  applyDisabledAttribute?(instance: T): void;

  applySelectedAttribute?(instance: T): void;

}
```

**AttributeModifier** is an API that requires you to implement methods in the form of **applyXxxAttribute**. Xxx signifies various states of polymorphism and can be in the following: **Normal**, **Pressed**, **Focused**, **Disabled**, and **Selected**. **T** represents the attribute type of the component. Within the callback, you can access the attribute object and use it to set the attributes.

```
declare class CommonMethod<T> {
  attributeModifier(modifier: AttributeModifier<T>): T;
}
```

**attributeModifier** is a universal component method that allows you to pass in a custom modifier. Since the type **T** is explicitly defined when a component is instantiated, the type **T** passed to the method must be the corresponding attribute type for that component, or it must be **CommonAttribute**.

#### How to Use

- The component universal method attributeModifier supports passing an instance that implements the AttributeModifier<T> interface, where T must be specified as the corresponding Attribute type of the component, or as Universal Attribute (CommonAttribute).
- When a component is initialized for the first time or when its associated state variable changes, if the passed instance implements the corresponding API, the applyNormalAttribute callback will be invoked.
- When the applyNormalAttribute callback is invoked, the component attribute object is passed in, through which you can set the attributes/events of the current component.
- If an attempt is made to execute attributes or events that are not yet supported, an exception will be thrown during execution.
- When an attribute change triggers the applyXxxAttribute API, any attributes that were previously set on the component but not included in the current change will revert to their default values.
- This API can be used to leverage polymorphic styling capabilities. For example, if you need to set certain attributes when the component enters a pressed state, you can implement the applyPressedAttribute method to achieve this.
- Avoid setting the same attributes in attributeModifier as those set through other methods, to prevent attributeModifier from not taking effect during page refresh.
- A single Modifier instance object can be used across multiple components.
- If applyNormalAttribute is used multiple times on a single component with different Modifier instances, each time the state variables are updated, the attribute settings of these instances will be executed in the order they were applied, which also follows the principle of property override.

#### Setting and Modifying Component Attributes

**AttributeModifier** provides a mechanism to separate the UI from styling. It supports parameter passing and service logic writing, and triggers updates through state variables.

```
export class MyButtonModifier implements AttributeModifier<ButtonAttribute> {
  // A private member variable that can be dynamically modified externally
  public isDark: boolean = false

  // The constructor allows for parameter passing when creating an instance.
  constructor(dark?: boolean) {
    this.isDark = dark ?? false
  }

  applyNormalAttribute(instance: ButtonAttribute): void {
    // instance is the attribute object for the Button, which can be modified here.
    if (this.isDark) {// Service logic can be written here.
      // After attribute changes trigger the apply function, attributes that were set before but not included in the change will revert to their default values.
      instance.backgroundColor('#707070')
    } else {
      // Chaining of attribute methods is supported.
      instance.backgroundColor('#17A98D')
        .borderColor('#707070')
        .borderWidth(2)
    }
  }
}
```

```
// pages/Button1.ets
import { MyButtonModifier } from '../Common/ButtonModifier01'

@Entry
@Component
struct Button1 {
  // The modifier is decorated with @State, with behavior consistent with that of a regular object.
  @State modifier: MyButtonModifier = new MyButtonModifier(true);

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
          .onClick(() => {
            // When the level-1 attribute of the modifier is changed, a UI update is triggered, causing applyNormalAttribute to be executed again.
            this.modifier.isDark = !this.modifier.isDark
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/bROHnqeOSBmk0ihGQJ0Wow/en-us_image_0000002800109402.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=C17CAA69D8A9C6DBC6813C8ADFF7A6A956FF2901AD9BFCA81A75FBFF91F04A47)

```
export class MyButtonModifier implements AttributeModifier<ButtonAttribute> {
  // A private member variable that can be dynamically modified externally
  public isDark: boolean = false

  // The constructor allows for parameter passing when creating an instance.
  constructor(dark?: boolean) {
    this.isDark = dark ?? false
  }

  applyNormalAttribute(instance: ButtonAttribute): void {
    // instance is the attribute object for the Button, which can be modified here.
    if (this.isDark) {// Service logic can be written here.
      // After attribute changes trigger the apply function, attributes that were set before but not included in the change will revert to their default values.
      instance.backgroundColor('#707070')
    } else {
      // Chaining of attribute methods is supported.
      instance.backgroundColor('#17A98D')
        .borderColor('#707070')
        .borderWidth(2)
    }
  }
}
```

```
// pages/Button2.ets
import { MyButtonModifier } from '../Common/ButtonModifier01'

@Entry
@Component
struct Button2 {
  @State modifier: MyButtonModifier = new MyButtonModifier(true);

  build() {
    Row() {
      Column() {
        // As the attribute is set before the modifier, the button's color changes in accordance with the value of the modifier.
        Button('Button')
          .backgroundColor('#2787D9')
          .attributeModifier(this.modifier)
          .onClick(() => {
            this.modifier.isDark = !this.modifier.isDark
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/fWTfcz9gSSeAcwg08N6bzw/en-us_image_0000002828549299.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=9099E7252F193D98DE3ECA27F914564A34F51ACA47CABC1E1F8A2E7668F31810)

If **applyNormalAttribute** is used multiple times on a single component with different **Modifier** instances, each time the state variables are updated, the attribute settings of these instances will be executed in the order they were applied, which also follows the principle of property override, meaning that the properties set later will override earlier ones.

```
export class MyButtonModifier2 implements AttributeModifier<ButtonAttribute> {
  public isDark: boolean = false

  constructor(dark?: boolean) {
    this.isDark = dark ?? false
  }

  applyNormalAttribute(instance: ButtonAttribute): void {
    if (this.isDark) {
      instance.backgroundColor(Color.Black)
        .width(200)
    } else {
      instance.backgroundColor(Color.Red)
        .width(100)
    }
  }
}
```

```
export class MyButtonModifier3 implements AttributeModifier<ButtonAttribute> {
  public isDark2: boolean = false

  constructor(dark?: boolean) {
    this.isDark2 = dark ? dark : false
  }

  applyNormalAttribute(instance: ButtonAttribute): void {
    if (this.isDark2) {
      instance.backgroundColor('#2787D9')
    } else {
      instance.backgroundColor('#707070')
    }
  }
}
```

```
// pages/Button3.ets
import { MyButtonModifier2 } from '../Common/ButtonModifier02';
import { MyButtonModifier3 } from '../Common/ButtonModifier03';

@Entry
@Component
struct Button3 {
  @State modifier: MyButtonModifier2 = new MyButtonModifier2(true);
  @State modifier2: MyButtonModifier3 = new MyButtonModifier3(true);

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
          .attributeModifier(this.modifier2)
          .onClick(() => {
            this.modifier.isDark = !this.modifier.isDark
            this.modifier2.isDark2 = !this.modifier2.isDark2
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/uEW0S1QrQDmbECY7xPKKOw/en-us_image_0000002828669225.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=791C718A1928F2FAF1CF77A3C7C01D0F7032FE91568E2EF4C9A58F6798CD5437)

#### Setting Polymorphic Styles and Events

You can use **AttributeModifier** to set polymorphic styles and events, which enables the reuse of event logic and supports various states such as **Normal**, **Pressed**, **Focused**, **Disabled**, and **Selected**. For example, if you need to set certain attributes when the component enters a pressed state, you can implement the **applyPressedAttribute** method to achieve this.

```
export class MyButtonModifier4 implements AttributeModifier<ButtonAttribute> {
  applyNormalAttribute(instance: ButtonAttribute): void {
    // instance is the attribute object for the Button, used to set attributes for the normal state.
    instance.backgroundColor('#17A98D')
      .borderColor('#707070')
      .borderWidth(2)
  }

  applyPressedAttribute(instance: ButtonAttribute): void {
    // instance is the attribute object for the Button, used to set attributes for the pressed state.
    instance.backgroundColor('#2787D9')
      .borderColor('#FFC000')
      .borderWidth(5)
  }
}
```

```
// pages/Button4.ets
import { MyButtonModifier4 } from '../Common/ButtonModifier04'

@Entry
@Component
struct Button4 {
  @State modifier: MyButtonModifier4 = new MyButtonModifier4();

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/hgCIMxs3ToCG--1sXzkAIg/en-us_image_0000002800269342.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CBB5B8DEA27BB258FD5D5399902D418EF76F34FF7D3940DB5FE406745CE5B02)

#### attributeModifier Support for Attributes and Events

Dynamic attribute and event configuration via **attributeModifier** is supported since API version 11.

#### Attributes and Events Not Supporting attributeModifier

The following table lists attributes and events that currently do not support attributeModifier. Unless otherwise specified, attributes and events support **attributeModifier** by default from their initial release.

| Component/Attribute Category | Attribute/Event Name | Error Message | Description |
| --- | --- | --- | --- |
| CommonAttribute | [accessibilityText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilitytext12) | - | - |
| CommonAttribute | [accessibilityDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilitydescription12) | - | - |
| CommonAttribute | [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty#animation) | Method not implemented. | Animation attributes are not supported. |
| CommonAttribute | [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) | - | **attributeModifier** does not take effect when nested. |
| CommonAttribute | [backgroundFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#backgroundfilter) | is not callable | - |
| CommonAttribute | [compositingFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#compositingfilter) | is not callable | - |
| CommonAttribute | [drawModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-draw-modifier#drawmodifier) | is not callable | Modifier attributes are not supported. |
| CommonAttribute | [foregroundFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#foregroundfilter) | is not callable | - |
| CommonAttribute | [freeze](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#freeze18) | is not callable | - |
| CommonAttribute | [gesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#gesture) | Method not implemented. | Gesture attributes are not supported. |
| CommonAttribute | [gestureModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-gesture-modifier#gesturemodifier) | is not callable | Modifier attributes are not supported. |
| CommonAttribute | [onAccessibilityHover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-accessibility-hover-event#onaccessibilityhover) | is not callable | - |
| CommonAttribute | [onDigitalCrown](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown#ondigitalcrown) | is not callable. | - |
| CommonAttribute | [parallelGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#parallelgesture) | Method not implemented. | Gesture attributes are not supported. |
| CommonAttribute | [priorityGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#prioritygesture) | Method not implemented. | Gesture attributes are not supported. |
| CommonAttribute | [reuseId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-reuse-id#reuseid) | Method not implemented. | - |
| CommonAttribute | [stateStyles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-polymorphic-style#statestyles) | Method not implemented. | **stateStyles** attributes are not supported. |
| CommonAttribute | [useSizeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-grid#attributes) | Method not implemented. | Deprecated attributes are not supported. |
| CommonAttribute | [visualEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#visualeffect) | is not callable | - |
| CommonAttribute | [bindContextMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindcontextmenu12) | Method not implemented. | Attributes that accept a CustomBuilder are not supported. |
| CommonAttribute | [bindContentCover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-modal-transition#bindcontentcover) | Method not implemented. | Attributes that accept a CustomBuilder are not supported. |
| CommonAttribute | [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) | Method not implemented. | Attributes that accept a CustomBuilder are not supported. |
| CommonAttribute | [dragPreview](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop#dragpreview15) | Builder is not supported. | Attributes that accept a CustomBuilder are not supported. |
| CommonAttribute | [bindPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#bindpopup) | Method not implemented. | Attributes that accept a CustomBuilder are not supported. |
| CommonAttribute | [accessibilityVirtualNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilityvirtualnode11) | is not callable | Attributes that accept a CustomBuilder are not supported. |
| CommonAttribute | [chainWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#chainweight14) | - | - |
| CheckboxGroup | [contentModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup#contentmodifier21) | - | - |
| CommonAttribute | [backgroundImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundimage18) | - | - |
| CommonAttribute | [onClick](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick12) | - | - |
| CommonAttribute | [toolbar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-toolbar#toolbar) | - | - |
| CommonAttribute | [accessibilityGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilitygroup14) | - | - |
| CommonAttribute | [reuse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-reuse#reuse) | - | - |
| CommonAttribute | [onGestureRecognizerJudgeBegin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#ongesturerecognizerjudgebegin13) | - | - |
| EmbeddedComponent | [onError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#onerror) | - | - |
| EmbeddedComponent | [onTerminated](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#onterminated) | - | - |
| NavDestination | [backButtonIcon19+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#backbuttonicon19) | - | - |
| NavDestination | [menus19+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#menus19) | - | - |
| NavDestination | [customTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#customtransition15) | - | - |
| Navigation | [backButtonIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#backbuttonicon19) | - | - |
| Navigation | [menus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#menus19) | - | - |
| Repeat | [each](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#each) | - | - |
| Repeat | [key](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#key) | - | - |
| Repeat | [virtualScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#virtualscroll) | - | - |
| Repeat | [template](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#template) | - | - |
| Repeat | [templateId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat#templateid) | - | - |
| Search | [customKeyboard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#customkeyboard10) | - | - |
| Search | [onWillAttachIME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#onwillattachime20) | - | - |
| Select | [menuItemContentModifier12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#menuitemcontentmodifier12) | - | - |
| Select | [menuItemContentModifier18+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#menuitemcontentmodifier18) | - | - |
| Select | [textModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#textmodifier20) | - | - |
| Select | [arrowModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#arrowmodifier20) | - | - |
| Select | [optionTextModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#optiontextmodifier20) | - | - |
| Select | [selectedOptionTextModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#selectedoptiontextmodifier20) | - | - |
| Slider | [digitalCrownSensitivity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider#digitalcrownsensitivity18) | - | - |
| Swiper | [prevMargin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#prevmargin10) | - | - |
| Swiper | [nextMargin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#nextmargin10) | - | - |
| TextArea | [customKeyboard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#customkeyboard10) | - | - |
| Text | [bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#bindselectionmenu11) | - | - |
| TextInput | [customKeyboard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#customkeyboard10) | - | - |
| TextInput | [onWillAttachIME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onwillattachime20) | - | - |
| TextPicker | [onEnterSelectedArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker#onenterselectedarea18) | - | - |
| TimePicker | [onEnterSelectedArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker#onenterselectedarea18) | - | - |

#### Version Differences Between Attribute/Event Initial Release and attributeModifier Support

The following table shows cases where the initial release version of an attribute or event differs from its **attributeModifier** support version. Unless otherwise specified, attributes and events support **attributeModifier** by default from their initial release.

| Component/Attribute Category | Attribute/Event Name | Initial Release Version | attributeModifier Support Version |
| --- | --- | --- | --- |
| AlphabetIndexer | [autoCollapse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer#autocollapse11) | 11 | 12 |
| Button | [buttonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonstyle11) | 11 | 12 |
| Button | [controlSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#controlsize11) | 11 | 12 |
| CalendarPicker | [onChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-calendarpicker#onchange18) | 18 | 20 |
| Canvas | [enableAnalyzer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas#enableanalyzer12) | 12 | 20 |
| CommonAttribute | [accessibilityTextHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilitytexthint12) | 12 | 20 |
| CommonAttribute | [accessibilityChecked](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilitychecked13) | 13 | 20 |
| CommonAttribute | [accessibilitySelected](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilityselected13) | 13 | 20 |
| CommonAttribute | [background](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#background10) | 10 | 20 |
| CommonAttribute | [visualEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#visualeffect) | 12 | 20 |
| CommonAttribute | [onDragStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart) | 8 | 13 |
| CommonAttribute | [onVisibleAreaApproximateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#onvisibleareaapproximatechange17) | 17 | 23 |
| CommonAttribute | [onVisibleAreaChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#onvisibleareachange) | 9 | 20 |
| CommonAttribute | [onTouchIntercept](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-on-touch-intercept#ontouchintercept) | 12 | 20 |
| CommonAttribute | [onPreDrag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#onpredrag12) | 12 | 20 |
| CommonAttribute | [onChildTouchTest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-on-child-touch-test#onchildtouchtest11) | 11 | 20 |
| CommonAttribute | [backgroundFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#backgroundfilter) | 12 | 20 |
| CommonAttribute | [foregroundFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#foregroundfilter) | 12 | 20 |
| CommonAttribute | [compositingFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#compositingfilter) | 12 | 20 |
| CommonAttribute | [foregroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#foregroundblurstyle) | 10 | 18 |
| CommonAttribute | [freeze12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#freeze12) | 12 | 20 |
| CommonAttribute | [freeze18+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#freeze18) | 18 | 20 |
| CommonAttribute | [dragPreviewOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop#dragpreviewoptions11) | 11 | 12 |
| CommonAttribute | [bindMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindmenu) | 11 | 20 |
| CommonAttribute | [transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transition12) | 12 | 20 |
| CommonAttribute | [safeAreaPadding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#safeareapadding14) | 14 | 18 |
| CommonAttribute | [pixelRound](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-pixelroundforcomponent#pixelround) | 11 | 12 |
| ContainerSpan | [textBackgroundStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-containerspan#textbackgroundstyle) | 11 | 12 |
| DatePicker | [onDateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker#ondatechange18) | 18 | 20 |
| FolderStack | [alignContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack#aligncontent) | 11 | 12 |
| FolderStack | [onFolderStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack#onfolderstatechange) | 11 | 20 |
| FolderStack | [onHoverStatusChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack#onhoverstatuschange12) | 11 | 20 |
| FolderStack | [enableAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack#enableanimation) | 11 | 12 |
| FolderStack | [autoHalfFold](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack#autohalffold) | 11 | 12 |
| Gauge | [privacySensitive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge#privacysensitive12) | 12 | 20 |
| Image | [enableAnalyzer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#enableanalyzer11) | 11 | 12 |
| Image | [resizable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#resizable11) | 11 | 20 |
| List | [OnScrollVisibleContentChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollvisiblecontentchangecallback12) | 12 | 14 |
| List | [onItemDragStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onitemdragstart8) | 8 | 14 |
| NavDestination | [title](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#title) | 9 | 12 |
| NavDestination | [mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#mode11) | 11 | 12 |
| NavDestination | [backButtonIcon11+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#backbuttonicon11) | 11 | 12 |
| NavDestination | [menus12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#menus12) | 12 | 14 |
| NavDestination | [toolbarConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#toolbarconfiguration13) | 13 | 20 |
| NavDestination | [onReady](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onready11) | 11 | 20 |
| NavDestination | [onWillAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onwillappear12) | 12 | 20 |
| NavDestination | [onWillDisappear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onwilldisappear12) | 12 | 20 |
| NavDestination | [onWillShow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onwillshow12) | 12 | 20 |
| NavDestination | [onWillHide](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onwillhide12) | 12 | 20 |
| NavDestination | [systemBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#systembarstyle12) | 12 | 20 |
| NavDestination | [onResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onresult15) | 15 | 22 |
| NavDestination | [bindToScrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#bindtoscrollable14) | 14 | 22 |
| NavDestination | [bindToNestedScrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#bindtonestedscrollable14) | 14 | 22 |
| NavDestination | [onActive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onactive17) | 17 | 22 |
| NavDestination | [onInactive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#oninactive17) | 17 | 22 |
| NavDestination | [onNewParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onnewparam19) | 19 | 22 |
| Navigation | [title](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#title) | 8 | 12 |
| Navigation | [toolbarConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#toolbarconfiguration10) | 10 | 20 |
| Navigation | [customNavContentTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#customnavcontenttransition11) | 11 | 20 |
| Navigation | [systemBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#systembarstyle12) | 12 | 20 |
| Navigation | [enableVisibilityLifecycleWithContentCover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#enablevisibilitylifecyclewithcontentcover21) | 21 | 23 |
| PatternLock | [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock#backgroundcolor) | 9 | 20 |
| PatternLock | [onDotConnect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock#ondotconnect11) | 11 | 20 |
| Progress | [privacySensitive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress#privacysensitive12) | 12 | 20 |
| Refresh | [onOffsetChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh#onoffsetchange12) | 12 | 20 |
| RichEditor | [customKeyboard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#customkeyboard) | 10 | 23 |
| RichEditor | [onDidIMEInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#ondidimeinput12) | 12 | 20 |
| RichEditor | [enablePreviewText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#enablepreviewtext12) | 12 | 18 |
| RichEditor | [placeholder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#placeholder12) | 12 | 18 |
| RichEditor | [onWillChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#onwillchange12) | 12 | 18 |
| RichEditor | [onDidChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#ondidchange12) | 12 | 18 |
| RichEditor | [editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#editmenuoptions12) | 12 | 18 |
| RichEditor | [enableKeyboardOnFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#enablekeyboardonfocus12) | 12 | 18 |
| RichEditor | [enableHapticFeedback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#enablehapticfeedback13) | 13 | 20 |
| RichEditor | [barState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#barstate13) | 13 | 18 |
| Select | [menuBackgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#menubackgroundcolor11) | 11 | 12 |
| Select | [menuBackgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#menubackgroundblurstyle11) | 11 | 12 |
| Swiper | [displayCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#displaycount8) | 8 | 12 |
| SymbolGlyph | [fontSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#fontsize) | 11 | 12 |
| SymbolGlyph | [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#fontcolor) | 11 | 12 |
| SymbolGlyph | [fontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#fontweight) | 11 | 12 |
| SymbolGlyph | [effectStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#effectstrategy) | 11 | 12 |
| SymbolGlyph | [renderingStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#renderingstrategy) | 11 | 12 |
| SymbolSpan | [fontSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#fontsize) | 11 | 12 |
| SymbolSpan | [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#fontcolor) | 11 | 12 |
| SymbolSpan | [fontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#fontweight) | 11 | 12 |
| SymbolSpan | [effectStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#effectstrategy) | 11 | 12 |
| SymbolSpan | [renderingStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#renderingstrategy) | 11 | 12 |
| ScrollableCommonAttribute | [onWillScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#onwillscroll12) | 12 | 14 |
| ScrollableCommonAttribute | [onDidScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#ondidscroll12) | 12 | 14 |
| TabContent | [onWillShow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#onwillshow12) | 12 | 20 |
| TabContent | [onWillHide](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#onwillhide12) | 12 | 20 |
| Tabs | [edgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#edgeeffect12) | 12 | 17 |
| Tabs | [customContentTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#customcontenttransition11) | 11 | 20 |
| Tabs | [onContentWillChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#oncontentwillchange12) | 12 | 20 |
| Tabs | [barBackgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barbackgroundblurstyle11) | 11 | 12 |
| TextArea | [enterKeyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#enterkeytype11) | 11 | 12 |
| Text | [enableHapticFeedback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enablehapticfeedback13) | 13 | 18 |
| TextInput | [showCounter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#showcounter11) | 11 | 12 |
| TextInput | [onSecurityStateChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#onsecuritystatechange12) | 12 | 20 |
| TextPicker | [onScrollStop18+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker#onscrollstop18) | 18 | 20 |
| TextTimer | [textShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-texttimer#textshadow11) | 11 | 12 |
| TimePicker | [enableHapticFeedback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker#enablehapticfeedback12) | 12 | 18 |
| TimePicker | [onChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker#onchange18) | 18 | 20 |
| Video | [enableAnalyzer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#enableanalyzer12) | 12 | 20 |
| Video | [analyzerConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#analyzerconfig12) | 12 | 20 |
| Video | [onError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#onerror) | 7 | 20 |
| WaterFlow | [onScrollIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#onscrollindex11) | 11 | 20 |
