---
title: "SubHeader"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader
fileName: ohos-arkui-advanced-subheader
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:58:53"
---
# SubHeader

The **SubHeader** component is positioned at the top of list items or content sections, organizing lists or content into distinct groups. The subheader text summarizes the content within each respective section.

- This component is supported since API version 10. Updates will be marked with a superscript to indicate their earliest API version.
- This component can be used only in the stage model.
- If the **SubHeader** component has [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) configured, the compiler toolchain automatically generates an additional __Common__ node and mounts the universal attributes and universal events on this node rather than the **SubHeader** component itself. As a result, the configured universal attributes and universal events may fail to take effect or behave as intended. For this reason, avoid using universal attributes and events with the **SubHeader** component.

#### Modules to Import

```
import { SubHeader } from '@kit.ArkUI';
```

#### Child Components

Not supported

Text-related settings are not supported.

#### SubHeader

SubHeader({icon?: ResourceStr, iconSymbolOptions?: SymbolOptions, endIcon?: ResourceStr, endIconSymbolOptions?: SymbolOptions, primaryTitle?: ResourceStr, secondaryTitle?: ResourceStr, select?: SelectOptions, operationType?: OperationType, operationItem?: Array<OperationOption>, operationSymbolOptions?: Array<SymbolOptions>, primaryTitleModifier?: TextModifier, secondaryTitleModifier?: TextModifier, titleBuilder?: () => void, contentMargin?: LocalizedMargin, contentPadding?: LocalizedPadding, titleAccessibilityText?: ResourceStr, titleId?: string })

**Decorator**: @Component

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| icon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Prop | Icon setting item. Default value: **undefined**, indicating that no icon is displayed. The **icon** attribute takes effect only when the **secondaryTitle** attribute is used. **Atomic service API:** This API supports use in atomic services since API version 11. |
| iconSymbolOptions12+ | [SymbolOptions](#symboloptions12) | No | - | Settings when **icon** is [SymbolGlyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph). Default value: **undefined**, indicating that no icon is displayed. **Atomic service API:** This API can be used in atomic services since API version 12. |
| endIcon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Prop | Icon resource at the title end. This attribute takes effect only when the **primaryTitle** or **secondaryTitle** attribute is used. Default value: **undefined**, indicating that the icon at the title end is not displayed. **Since:** 26.0.1 **Atomic service API:** This API is supported in atomic services since API version 26.0.1. **Model restriction:** This API can be used only in the stage model. |
| endIconSymbolOptions | [SymbolOptions](#symboloptions12) | No | - | Settings for **endIcon** when it is a [SymbolGlyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph). Default value: **undefined**, indicating that the style of the Symbol icon at the title end is not set. **Since:** 26.0.1 **Atomic service API:** This API is supported in atomic services since API version 26.0.1. **Model restriction:** This API can be used only in the stage model. |
| primaryTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Prop | Primary title content. Default value: **undefined**, indicating that no title is displayed. When the **primaryTitle**, **secondaryTitle**, and **icon** attributes are used together, the **primaryTitle** attribute does not take effect. **Atomic service API:** This API can be used in atomic services since API version 11. |
| secondaryTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Prop | Secondary title content. Default value: **undefined**, indicating that no secondary title is displayed. When the **primaryTitle**, **secondaryTitle**, and **icon** attributes are used together, the **primaryTitle** attribute does not take effect. **Atomic service API:** This API can be used in atomic services since API version 11. |
| select | [SelectOptions](#selectoptions) | No | - | Dropdown box content and events. Default value: **undefined**, indicating that no dropdown box is displayed. **Atomic service API:** This API can be used in atomic services since API version 11. |
| operationType | [OperationType](#operationtype) | No | @Prop | Element style of the operation area (right side). Default value: **OperationType.BUTTON** **Atomic service API:** This API can be used in atomic services since API version 11. |
| operationItem | Array<[OperationOption](#operationoption)> | No | - | Setting item of the operation area (right side). Default value: **undefined**, indicating that no operation area is displayed. **Atomic service API:** This API supports use in atomic services since API version 11. |
| operationSymbolOptions12+ | Array<[SymbolOptions](#symboloptions12)> | No | - | Settings when **operationType** is **OperationType.ICON_GROUP**, **operationItem** is set with multiple icons, and the icons are [SymbolGlyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph). Default value: **undefined**, indicating that no symbol icon is set. **Atomic service API:** This API can be used in atomic services since API version 12. |
| primaryTitleModifier12+ | [TextModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | - | Used to set the title text attributes, such as title color, font size, font weight, etc. Default value: **undefined**, indicating that the system default style is used. **Atomic service API:** This API supports use in atomic services since API version 12. |
| secondaryTitleModifier12+ | [TextModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | - | Used to set the secondary title text attributes, such as title color, font size, font weight, etc. Default value: **undefined**, indicating that the system default style is used. **Atomic service API:** This API can be used in atomic services since API version 12. |
| titleBuilder12+ | () => void | No | @BuilderParam | Custom title area content. Default value: **undefined**, indicating that no custom title definition is adopted for the title. **Atomic service API:** This API supports use in atomic services since API version 12. |
| contentMargin12+ | [LocalizedMargin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedmargin12) | No | @Prop | Margin of the subheader. Negative values are not supported. Default value: {start: LengthMetrics.resource( $r('sys.float.margin_left')), end: LengthMetrics.resource( $r('sys.float.margin_right'))} **Atomic service API:** This API can be used in atomic services since API version 12. |
| contentPadding12+ | [LocalizedPadding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedpadding12) | No | @Prop | Padding of the subheader. Default value: When the left side contains a secondary title or a secondary title with an icon: {start: LengthMetrics.vp(12), end: LengthMetrics.vp(12)}. **Atomic service API:** This API supports use in atomic services since API version 12. |
| titleAccessibilityText23+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Prop | Custom spoken content of the title. Default value: **undefined** When the value is **undefined**, the title content displayed by the component is read aloud by default. **Atomic service API:** This API supports use in atomic services since API version 23. |
| titleId24+ | string | No | @Prop | Title ID. Set this parameter when an ID needs to be set for the title. When omitted, this parameter is not set. Default value: **undefined**, indicating that no title ID is set. **Atomic service API:** This API supports use in atomic services since API version 24. |

#### OperationType

Defines the style of elements in the subheader operation area.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Value | Description |
| --- | --- | --- |
| TEXT_ARROW | 0 | Text button with a right arrow. |
| BUTTON | 1 | Text button without a right arrow. |
| ICON_GROUP | 2 | Icon-attached button (A maximum of three icons can be configured.) |
| LOADING | 3 | Loading animation. |

#### SelectOptions

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | Array<[SelectOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#selectoption)> | No | No | Options of an item in the drop-down list box. **Atomic service API**: This API can be used in atomic services since API version 11. |
| selected | number | No | Yes | Index of the initially selected item in the drop-down list box. The value must be greater than or equal to -1. The index of the first item is 0. If this attribute is not set, the default value **-1** is used, indicating that the option is not selected. Values less than -1 are treated as no selection. **Atomic service API**: This API can be used in atomic services since API version 11. |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text content of the drop-down list button itself. The default value is an empty string. Note: If the text length exceeds the column width, it will be truncated. The Resource type is supported since API version 20. **Atomic service API**: This API can be used in atomic services since API version 11. |
| onSelect | (index: number, value?: string) => void | No | Yes | Callback invoked when an item in the drop-down list box is selected. - **index**: index of the selected option. - **value**: value of the selected option. **Atomic service API**: This API can be used in atomic services since API version 11. |
| defaultFocus18+ | boolean | No | Yes | Whether the drop-down button is the default focus. **true**: The drop-down button is the default focus. **false**: The drop-down button is not the default focus. Default value: **false** **Atomic service API**: This API can be used in atomic services since API version 18. |

#### OperationOption

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Operation area element content. When **operationType** is **TEXT_ARROW** or **BUTTON**, **value** is the text content; when **operationType** is **ICON_GROUP**, **value** is the icon resource. **Atomic service API:** This API can be used in atomic services since API version 11. |
| action | ()=>void | No | Yes | Click event of the subheader end button. **Atomic service API**: This API can be used in atomic services since API version 11. |
| accessibilityLevel18+ | string | No | Yes | Accessibility level of the subheader end button. It is used to control whether the current item can be recognized by accessibility services. Supported values: **"auto"**: The current component is converted to **"yes"**. **"yes"**: The current component can be recognized by accessibility services. **"no"**: The current component cannot be recognized by accessibility services. **"no-hide-descendants"**: The current component and all its child components cannot be recognized by accessibility services. Default value: **"auto"** **Atomic service API**: This API can be used in atomic services since API version 18. |
| accessibilityText18+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text of the subheader end button. When a component does not contain a text attribute, the screen reader does not announce anything when this component is selected, and the user cannot clearly know which component is currently selected. To address this scenario, developers can set accessibility text for components that do not contain text information. When the screen reader selects this component, it announces the content of the accessibility text, helping screen reader users clearly know which component they have selected. Default value: When the type is **TEXT_ARROW** or **BUTTON**, the default value is the content of the value attribute of the current item; for other types, the default value is " ". **Atomic service API**: This API can be used in atomic services since API version 18. |
| accessibilityDescription18+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of the subheader end button. This description is used to explain the current component to the user in detail. You should provide a relatively detailed text description for this attribute of the component to help users understand the operation to be performed and its possible consequences, especially when these consequences cannot be directly learned from the component's attributes and accessibility text alone. If a component has both a text attribute and an accessibility description attribute, when the component is selected, the system first announces the component's text attribute and then announces the content of the accessibility description attribute. Default value: When the type is **LOADING**, the default value is "Loading"; for other types, the default value is "Double-tap with one finger to execute". **Atomic service API**: This API can be used in atomic services since API version 18. |
| defaultFocus18+ | boolean | No | Yes | Whether the subheader end button is the default focus. **true**: The subheader end button is the default focus. **false**: The subheader end button is not the default focus. Default value: false **Atomic service API**: This API can be used in atomic services since API version 18. |
| id24+ | string | No | Yes | ID of the subheader end button. Set this parameter when an ID needs to be set for the subheader end button. By default, this parameter is not set. Default value: **undefined**, indicating that the ID of the subheader end button is not set. **Atomic service API**: This API can be used in atomic services since API version 24. |

#### SymbolOptions12+

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fontColor | Array<[ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor)> | No | Yes | Color of the [symbol glyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph). Default value: depending on the rendering strategy |
| fontSize | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Size of the [symbol glyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph). For the number type, the value must be greater than or equal to 0. For the string type, numeric string values with optional units, for example, **"10"** or **"10fp"**, are supported. Default value: system default value |
| fontWeight | number \| [FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontweight) \| string | No | Yes | Weight of the [symbol glyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph). For the number type, the value ranges from 100 to 900, at an interval of 100. A larger value indicates a heavier font weight. The default value is **400**. For the string type, only strings of the number type are supported, for example, **"400"**, **"bold"**, **"bolder"**, **"lighter"**, **"regular"**, and **"medium"**, which correspond to the enumerated values in **FontWeight**. Default value: **FontWeight.Normal**. |
| renderingStrategy | [SymbolRenderingStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#symbolrenderingstrategy11) | No | Yes | Rendering strategy of the [symbol glyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph). Default value: **SymbolRenderingStrategy.SINGLE**. **NOTE** For the resources referenced in **$r('sys.symbol.ohos_*')**, only **ohos_trash_circle**, **ohos_folder_badge_plus**, and **ohos_lungs** support the **MULTIPLE_COLOR** modes. |
| effectStrategy | [SymbolEffectStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#symboleffectstrategy11) | No | Yes | Effect strategy of the [symbol glyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph). Default value: **SymbolEffectStrategy.NONE**. **NOTE** For the resources referenced in **$r('sys.symbol.ohos_*')**, only **ohos_wifi** supports the hierarchical effect. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### Example

#### Example 1: Implementing an Efficiency-oriented Subheader

This example demonstrates how to implement a subheader where the left side contains an icon and a secondary title, and the right side has a text button.

```
import { Prompt, OperationType, SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  build() {
    Column() {
      SubHeader({
        icon: $r('sys.media.ohos_ic_public_email'),
        secondaryTitle: 'Secondary title',
        operationType: OperationType.BUTTON,
        operationItem: [{
          value: 'Operation',
          action: () => {
            Prompt.showToast({ message: 'demo' });
          }
        }]
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/kYzRrKGYR0iE9ttJQKes1g/en-us_image_0000002828551481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=496D844AC269BF9062B34273D96DE415366E9CC1DAD6141562CEE5355B3B5C1E)

#### Example 2: Implementing a Double-Line Text Content-Rich Subheader

This example showcases a subheader with a primary title and a secondary title on the left, and a text button with a right arrow on the right.

```
import { Prompt, OperationType, SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  build() {
    Column() {
      SubHeader({
        primaryTitle: 'Primary title',
        secondaryTitle: 'Secondary title',
        operationType: OperationType.TEXT_ARROW,
        operationItem: [{
          value: 'More',
          action: () => {
            Prompt.showToast({ message: 'demo' });
          }
        }]
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/rhk_9dA1QDaxjJYu2A6rSw/en-us_image_0000002828671415.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=740B9F4A76A73C5466FB6B6C0686A8E20442242E9A7F797D91B37E74718D0B20)

#### Example 3: Implementing a Spinner Content-Rich Subheader

This example showcases a subheader with content and events for selection on the left, and an icon-attached button on the right.

```
import { Prompt, OperationType, SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  build() {
    Column() {
      SubHeader({
        // The left side is a drop-down box for selection.
        select: {
          options: [{ value: 'aaa' }, { value: 'bbb' }, { value: 'ccc' }],
          value: 'selectDemo',
          selected: 2,
          onSelect: () => {
            Prompt.showToast({ message: 'demo' });
          }
        },
        operationType: OperationType.ICON_GROUP,
        // The right side has three icons.
        operationItem: [{
          value: $r('sys.media.ohos_ic_public_email'),
          action: () => {
            Prompt.showToast({ message: 'demo' })
          }
        }, {
          value: $r('sys.media.ohos_ic_public_email'),
          action: () => {
            Prompt.showToast({ message: 'demo' });
          }
        }, {
          value: $r('sys.media.ohos_ic_public_email'),
          action: () => {
            Prompt.showToast({ message: 'demo' });
          }
        }]
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/TSrJL0LKT2CLSzEBxGApOQ/en-us_image_0000002800271528.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=C28B99AFA94899BA691312C450D3B79BE81216E04E2A0074ABA168C07F6F0636)

#### Example 4: Setting the Icon Symbol for the Left Side

This example demonstrates how to set the icon symbol for the left side of the subheader.

```
import { Prompt, OperationType, SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  build() {
    Column() {
      SubHeader({
        // Set the icon to a symbol icon.
        icon: $r('sys.symbol.ohos_wifi'),
        iconSymbolOptions: {
          effectStrategy: SymbolEffectStrategy.HIERARCHICAL,
        },
        secondaryTitle: 'Title',
        operationType: OperationType.BUTTON,
        operationItem: [{
          value: 'Operation',
          action: () => {
            Prompt.showToast({ message: 'demo' });
          }
        }]
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/_ZzEyZEAQxmrajWa6e7iGA/en-us_image_0000002800111594.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AE10AB1F7EBC07D5722D58D8759669940E123829EDCCB87892C17C1C3A5F272)

#### Example 5: Setting the Icon Symbol for the Right Side

The following example shows how to set **operationType** to **OperationType.ICON_GROUP** for the right side of the subheader, with **operationItem** set to a symbol icon.

```
import { Prompt, OperationType, SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  build() {
    Column() {
      SubHeader({
        // Set the left side to a drop-down box for selection.
        select: {
          options: [{ value: 'aaa' }, { value: 'bbb' }, { value: 'ccc' }],
          value: 'selectDemo',
          selected: 2,
          onSelect: () => {
            Prompt.showToast({ message: 'demo' });
          }
        },
        operationType: OperationType.ICON_GROUP,
        // Set the right side to icons.
        operationItem: [{
          value: $r('sys.symbol.ohos_lungs'),
          action: () => {
            Prompt.showToast({ message: 'icon1' });
          }
        }, {
          value: $r('sys.symbol.ohos_lungs'),
          action: () => {
            Prompt.showToast({ message: 'icon2' });
          }
        }, {
          value: $r('sys.symbol.ohos_lungs'),
          action: () => {
            Prompt.showToast({ message: 'icon3' });
          }
        }],
        // Set the symbol style for the right side icons.
        operationSymbolOptions: [{
          fontWeight: FontWeight.Lighter,
        }, {
          renderingStrategy: SymbolRenderingStrategy.MULTIPLE_COLOR,
          fontColor: [Color.Blue, Color.Grey, Color.Green],
        }, {
          renderingStrategy: SymbolRenderingStrategy.MULTIPLE_OPACITY,
          fontColor: [Color.Blue, Color.Grey, Color.Green],
        }]
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/kWfy_IjqRLyWlx9GCjylmQ/en-us_image_0000002828551483.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F49A2848E709581416F50D425D5AFA072E8349A43384A7134A16D3ACA8F1124)

#### Example 6: Customizing Title Content

This example demonstrates how to customize the title content with a **titleBuilder** object for the subheader.

```
import { Prompt, OperationType, SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  // Set the custom title on the left side.
  @Builder
  TitleBuilder(): void {
    Text('Custom title')
      .fontSize(24)
      .fontColor(Color.Blue)
      .fontWeight(FontWeight.Bold)
  }

  build() {
    Column() {
      SubHeader({
        // Call the custom title builder.
        titleBuilder: () => {
          this.TitleBuilder();
        },
        primaryTitle: 'Primary title',
        secondaryTitle: 'Secondary title',
        icon: $r('sys.symbol.ohos_star'),
        operationType: OperationType.TEXT_ARROW,
        operationItem: [{
          value: 'More info',
          action: () => {
            Prompt.showToast({ message: 'demo' });
          }
        }]
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/nrMUsnsbSJywxy3FThXJSw/en-us_image_0000002828671417.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7A7D45EB286D019AC9E108C61FF58BF8F180956E249B3DF0040471ADBC88C24)

#### Example 7: Customizing the Title Style

This example demonstrates how to set the font style, margin, and padding for the primary and secondary titles in the subheader.

```
import { Prompt, OperationType, SubHeader, LengthMetrics, TextModifier } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  // Set the font color for the primary and secondary titles.
  @State primaryModifier: TextModifier = new TextModifier().fontColor(Color.Blue);
  @State secondaryModifier: TextModifier = new TextModifier().fontColor(Color.Blue);

  build() {
    Column() {
      SubHeader({
        primaryTitle: 'primaryTitle',
        secondaryTitle: 'secondaryTitle',
        primaryTitleModifier: this.primaryModifier,
        secondaryTitleModifier: this.secondaryModifier,
        operationType: OperationType.TEXT_ARROW,
        operationItem: [{
          value: 'More info',
          action: () => {
            Prompt.showToast({ message: 'demo' });
          }
        }],
        // Set the margin and padding for the subheader.
        contentMargin: { start: LengthMetrics.vp(20), end: LengthMetrics.vp(20) },
        contentPadding: { start: LengthMetrics.vp(20), end: LengthMetrics.vp(20) }
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/JMPiB_JtTfyqnvqRXOOATw/en-us_image_0000002800271530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAA4D6FD6052F6D2AFE1740A74C8CC5C1882D4131A7A6553E77DC95C978BC95D)

#### Example 8: Implementing Announcement for the Button on the Right Side

This example customizes the screen reader announcement text by setting the **accessibilityText**, **accessibilityDescription**, and **accessibilityLevel** properties of the button on the right side of the **SubHeader** component. This functionality is supported since API version 18.

```
import { Prompt, OperationType, SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  build() {
    Column() {
      Divider().color('grey').width('100%').height('2vp')
      SubHeader({
        // Icon + secondary title, with a button on the right
        icon: $r('sys.media.ohos_ic_public_email'),
        secondaryTitle: 'Secondary title',
        operationType: OperationType.BUTTON,
        operationItem: [{
          value: 'Operation',
          action: () => {
            Prompt.showToast({ message: 'demo' })
          }
        }]
      })
      Divider().color('grey').width('100%').height('2vp')
      SubHeader({
        // Text button with a right-side arrow
        primaryTitle: 'Primary title',
        secondaryTitle: 'Secondary title',
        operationType: OperationType.TEXT_ARROW,
        operationItem: [{
          value: 'More',
          action: () => {
            Prompt.showToast({ message: 'demo' })
          }
        }]
      })
      Divider().color('grey').width('100%').height('2vp')
      SubHeader({
        // Selection on the left and icons (focused in sequence) on the right
        select: {
          options: [{ value: 'aaa' }, { value: 'bbb' }, { value: 'ccc' }],
          value: 'selectDemo',
          selected: 0,
          onSelect: (index: number, value?: string) => {
            console.info(`SubHeader onSelect index : ${index}, value: ${value}`);
          }
        },
        operationType: OperationType.ICON_GROUP,
        operationItem: [{
          value: $r('sys.media.ohos_ic_public_email'),
          accessibilityText: 'Icon 1',
          accessibilityLevel: 'yes',
        }, {
          value: $r('sys.media.ohos_ic_public_email'),
          accessibilityText: 'Icon 2',
          accessibilityLevel: 'no',
        }, {
          value: $r('sys.media.ohos_ic_public_email'),
          accessibilityText: 'Icon 3',
          accessibilityDescription: 'Tap to operate icon 3',
        }]
      })
      Divider().color('grey').width('100%').height('2vp')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/Mmb4PyqGSqqpZjijOjjjMA/en-us_image_0000002800111596.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=80001F101C351DD018F100D5D464DB8BDB2E44DC28960AB18660A921B67E70B1)

#### Example 9: Setting the Right-Side Button to Obtain Focus by Default

This example demonstrates how to set the **defaultFocus** attribute in **SubHeader** to ensure the right-side button obtains focus by default in the focused state.

The **defaultFocus** API is added to [OperationOption](#operationoption) since API version 18.

```
import { Prompt, OperationType, SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  build() {
    Column() {
      SubHeader({
        // Icon + secondary title, with a button on the right
        icon: $r('sys.media.ohos_ic_public_email'),
        secondaryTitle: 'Secondary title',
        operationType: OperationType.BUTTON,
        operationItem: [{
          value: 'Operation',
          defaultFocus: true,
          action: () => {
            Prompt.showToast({ message: 'demo' })
          }
        }]
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/q8HFFmg5RKWP586Vv7IXaA/en-us_image_0000002828551485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=654B4D8E190332D4292AC2EE6892CD9A3BF8CF43C710CBDACEDDC48F136920A5)

#### Example 10: Setting the Subheader End Icon

This example demonstrates how to set the **endIcon** for the subheader, in two forms: a common image resource and a Symbol icon.

Since API version 26.0.1, [SubHeader](#subheader-1) adds the **endIcon** and **endIconSymbolOptions** attributes.

```
import { SubHeader } from '@kit.ArkUI';

@Entry
@Component
struct SubHeaderExample {
  build() {
    Column() {
      SubHeader({
        // Icon + secondary title + end icon (Image)
        // $r('app.media.startIcon') needs to be replaced with the image resource file required by the developer.
        icon: $r('app.media.startIcon'),
        secondaryTitle: 'Secondary title',
        endIcon: $r('app.media.startIcon')
      })
      SubHeader({
        // Icon + secondary title + end icon (Symbol)
        icon: $r('sys.media.ohos_ic_public_email'),
        secondaryTitle: 'Secondary title',
        endIcon: $r('sys.symbol.ohos_lungs'),
        endIconSymbolOptions: {
          renderingStrategy: SymbolRenderingStrategy.MULTIPLE_COLOR,
          fontColor: [Color.Blue, Color.Grey, Color.Green]
        }
      })
    }
  }
}
```
