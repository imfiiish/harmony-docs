---
title: "ChipGroupV2"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroupv2
fileName: ohos-arkui-advanced-chipgroupv2
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:57:08"
---
# ChipGroupV2

The **ChipGroupV2** component provides a chip group container that supports single or multiple selection, custom styles and spacing, and custom suffix content. It is suitable for scenarios such as file or resource content categorization, tag selection, and filtering, helping you quickly build visually appealing and interactive chip group UIs.

This component is implemented based on [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2). Compared with [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1), state management V2 delivers enhanced capabilities for deep observation and management of data objects, and is no longer limited to the component level. With state management V2, you can control component data and state more flexibly, achieving more efficient UI refresh.

The APIs of this module can be used only in the stage model.

**Since:** 26.0.0

#### Modules to Import

```
import { ChipV2Size, ChipGroupV2 } from '@kit.ArkUI';
```

#### Child Components

None

#### ChipGroupV2

```
ChipGroupV2({
  items: ChipGroupV2Items,
  $items?: Callback<ChipGroupV2Items>,
  itemStyle?: ChipGroupV2ItemStyle,
  selectedIndexes?: Array<number>,
  $selectedIndexes?: Callback<Array<number>>,
  multiple?: boolean,
  chipGroupSpace?: ChipGroupV2Space,
  chipGroupPadding?: ChipGroupV2Padding,
  onChange?: Callback<Array<number>>,
  suffix?: Callback<void>
})
```

**Since:** 26.0.0

**Decorator:** @ComponentV2

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| items | [ChipGroupV2Items](#chipgroupv2items) | Yes | @Require @Param | Specific attributes of a **ChipV2**. For details, see [ChipGroupV2ItemConfig](#chipgroupv2itemconfig). When the value is **undefined** or an empty array, **ChipGroupV2** does not render the internal [ChipV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2). |
| $items | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[ChipGroupV2Items](#chipgroupv2items)> | No | @Event | Bidirectional binding callback for the **ChipV2** item. Pass in this callback when you need to listen for or modify the **ChipV2** item list. Default value: **undefined**, meaning no callback is triggered. |
| itemStyle | [ChipGroupV2ItemStyle](#chipgroupv2itemstyle) | No | @Param | Style of **ChipV2**, such as color and size. For details, see [ChipGroupV2ItemStyle](#chipgroupv2itemstyle). Default value: **{ size: ChipV2Size.NORMAL, backgroundColor: $r('sys.color.ohos_id_color_button_normal'), fontColor: $r('sys.color.ohos_id_color_text_primary'), selectedFontColor: $r('sys.color.ohos_id_color_text_primary_contrary'), selectedBackgroundColor: $r('sys.color.ohos_id_color_emphasize') }** When the value is **undefined**, the default value is used. The icon fill colors ([fillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2imageiconconfig) and [activatedFillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2imageiconconfig)) are consistent with the corresponding font colors: in the unselected state, **fillColor** is consistent with [fontColor](#chipgroupv2itemstyleconfig); in the selected state, **activatedFillColor** is consistent with [selectedFontColor](#chipgroupv2itemstyleconfig). To set different colors, use [prefixSymbolIcon](#chipgroupv2itemconfig) and [suffixSymbolIcon](#chipgroupv2itemconfig) when passing in **items**. |
| selectedIndexes | Array<number> | No | @Param | Indexes of the selected **ChipV2** items. Value range: the index value must be an integer greater than or equal to 0 and less than the length of the items array. Indexes outside this range do not take effect. Default value: **[0]** When the value is **undefined**, the default value is used. When **multiple** is **false**, if **selectedIndexes** is not passed in, the first **ChipV2** is selected by default; if the passed in **selectedIndexes** has multiple elements, the **ChipV2** of the first index is selected by default. When **multiple** is **true**, if **selectedIndexes** is not passed in, the first **ChipV2** is selected by default; if the passed in **selectedIndexes** has multiple elements, all **ChipV2** items of the corresponding indexes are selected. |
| $selectedIndexes | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<Array<number>> | No | @Event | Bidirectional binding callback for the selected **ChipV2** indexes. Pass in this callback when you need to listen for or modify the selected **ChipV2** indexes. Default value: **undefined**, meaning no callback is triggered. |
| multiple | boolean | No | @Param | Whether to select multiple **ChipV2** items. **true**: multiple **ChipV2** items can be selected; **false**: only a single **ChipV2** can be selected. Default value: **false** When the value is **undefined**, the default value is used. |
| chipGroupSpace | [ChipGroupV2Space](#chipgroupv2space) | No | @Param | Left and right padding and spacing between ChipV2 items. After setting, you can adjust the left and right padding of **ChipGroupV2** and the spacing between **ChipV2** items. Increasing the spacing makes the layout looser, while decreasing it makes the layout more compact. For details, see [ChipGroupV2Space](#chipgroupv2space). Default value: **{ itemSpace: 8, startSpace: 16, endSpace: 16 }** Unit: vp When the value is **undefined**, the default value is used. |
| chipGroupPadding | [ChipGroupV2Padding](#chipgroupv2padding) | No | @Param | Top and bottom padding of **ChipGroupV2**, used to control the overall height. The type is [ChipGroupV2Padding](#chipgroupv2padding). Default value: **{ top: 14, bottom: 14 }** Unit: vp When the value is **undefined**, the default value is used. |
| onChange | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<Array<number>> | No | @Event | Callback invoked when the **ChipV2** state changes, used to respond to changes in the **ChipV2** selection state. Pass in this callback when you need to listen for **ChipV2** selection state changes. Trigger scenario: triggered when the user taps a **ChipV2** to change its selection state, returning the array of indexes of the currently selected **ChipV2** items. Default value: **undefined**, meaning no event is triggered. |
| suffix | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | @BuilderParam | Custom builder. To display custom content on the far right of the component, configure the **suffix** attribute. When using the **suffix** attribute, reference the [ChipGroupV2IconGroupSuffix](#chipgroupv2icongroupsuffix) API. Default value: **undefined**, meaning no custom content is displayed on the far right. |

#### build

build(): void

Constructs an advanced **ChipGroupV2** component.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

#### ChipGroupV2Item

Defines a single chip item in the **ChipGroupV2** component.

**Since:** 26.0.0

**Decorator:** @ObservedV2

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearable devices, the app runs abnormally with an error message indicating that the API is undefined. This API is supported on other device types.

#### Attributes

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearable devices, this API causes the app to run abnormally with an error message indicating that the API is undefined. On other device types, it can be called normally.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| prefixIcon | [ChipV2PrefixImageIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2prefiximageicon) | No | Yes | Prefix icon, used to display an image icon before the **ChipV2** text. Set this attribute when an icon identifier needs to be displayed on the left side of the **ChipV2**. Default value: no prefix image icon. When the value is **undefined**, the default value is used. Decorator: **@Trace** |
| prefixSymbolIcon | [ChipV2PrefixSymbolIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2prefixsymbolicon) | No | Yes | Prefix symbol icon, used to display a symbol icon before the **ChipV2** text. Set this attribute when a symbol icon identifier needs to be displayed on the left side of the **ChipV2**. Default value: no prefix symbol icon. When the value is **undefined**, the default value is used. Decorator: **@Trace** |
| label | [ChipV2Label](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2label) | No | No | **ChipV2** text. Decorator: **@Trace** |
| suffixIcon | [ChipV2SuffixImageIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2suffiximageicon) | No | Yes | Suffix icon, used to display an image icon after the **ChipV2** text. When this attribute is set, the **allowClose** attribute does not take effect. Default value: no suffix image icon displayed. When the value is **undefined**, the default value is used. Decorator: **@Trace** |
| suffixSymbolIcon | [ChipV2SuffixSymbolIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2suffixsymbolicon) | No | Yes | Suffix symbol icon, used to display a symbol icon after the **ChipV2** text. When this attribute is set, the **allowClose** attribute does not take effect. Default value: no suffix symbol icon displayed. When the value is **undefined**, the default value is used. Decorator: **@Trace** |
| allowClose | boolean | No | Yes | Whether to display the close icon. The value **true** means the close icon is displayed, and **false** means the opposite. When **suffixIcon** or **suffixSymbolIcon** is passed in, **allowClose** does not take effect. When neither **suffixIcon** nor **suffixSymbolIcon** is passed in, **allowClose** determines whether the close icon is displayed. Default value: **false** When the value is **undefined**, the default value is used. Decorator: **@Trace** |
| closeIcon | [ChipV2CloseConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2closeconfig) | No | Yes | Configuration of the close icon, including accessibility attribute configuration. Set this attribute when you need to customize the size or accessibility attributes of the close icon. Default value: - **fontSize**: when **size** is **ChipV2Size.SMALL**, the default value is $r('sys.float.chip_small_font_size'); in other cases, the default value is $r('sys.float.chip_normal_font_size'). - Accessibility: no accessibility description. When the value is **undefined**, the default value is used. Decorator: **@Trace** |
| accessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description. This attribute is used to explain the component to users in detail. You should provide a thorough text description for this attribute to help users understand the operation and its possible results, especially when these results cannot be directly inferred from the component's attributes and accessibility text alone. When a component has both a text attribute and an accessibility description attribute and it is selected, the system first reads out the component's text attribute, followed by the content of the accessibility description attribute. Default value: empty string. When the value is **undefined**, the default value is used. Decorator: **@Trace** |
| accessibilityLevel | string | No | Yes | Accessibility level. This attribute is used to control whether the component can be recognized by accessibility services. Supported values: **"auto"**: the attribute value of the component is converted to **"yes"**. **"yes"**: the component can be recognized by accessibility services. **"no"**: the component cannot be recognized by accessibility services. **"no-hide-descendants"**: the component and all its child components cannot be recognized by accessibility services. When a value outside the supported range is passed in, the default value is used. Default value: **"auto"** When the value is **undefined**, the default value is used. Decorator: **@Trace** |

1. If you need to support the close function while displaying a suffix icon (suffixIcon or suffixSymbolIcon), it is recommended to implement the deletion logic in the click event of suffixIcon or suffixSymbolIcon, or use other interaction methods as alternatives.

#### constructor

constructor(config: ChipGroupV2ItemConfig)

A constructor used to create a **ChipGroupV2Item** object.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [ChipGroupV2ItemConfig](#chipgroupv2itemconfig) | Yes | Configuration of the **ChipGroupV2** item. |

#### ChipGroupV2ItemConfig

Defines the non-common attribute configuration of a **ChipV2**.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| prefixIcon | [ChipV2PrefixImageIconConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2prefiximageiconconfig) | No | Yes | Prefix image icon, which is used to display an image icon before the **ChipV2** text. Set this attribute when an icon identifier needs to be displayed on the left side of **ChipV2**. Default value: no prefix image icon. If the value is **undefined**, the default value is used. |
| prefixSymbolIcon | [ChipV2PrefixSymbolIconConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2prefixsymboliconconfig) | No | Yes | Prefix symbol icon, which is used to display a symbol icon before the **ChipV2** text. Set this attribute when a symbol icon identifier needs to be displayed on the left side of **ChipV2**. Default value: no prefix symbol icon. If the value is **undefined**, the default value is used. |
| label | [ChipV2LabelConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2labelconfig) | No | No | Text attribute. |
| suffixIcon | [ChipV2SuffixImageIconConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2suffiximageiconconfig) | No | Yes | Suffix image icon, which is used to display an image icon after the **ChipV2** text. When this attribute is set, the **allowClose** attribute does not take effect. Default value: no suffix image icon is displayed. If the value is **undefined**, the default value is used. |
| suffixSymbolIcon | [ChipV2SuffixSymbolIconConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2suffixsymboliconconfig) | No | Yes | Suffix symbol icon, which is used to display a symbol icon after the **ChipV2** text. When this attribute is set, the **allowClose** attribute does not take effect. Default value: no suffix symbol icon is displayed. If the value is **undefined**, the default value is used. |
| allowClose | boolean | No | Yes | Whether to display the close icon. Value rules: **true** means to display the close icon, and **false** means the opposite. When **suffixIcon** or **suffixSymbolIcon** is passed in, **allowClose** does not take effect. When neither **suffixIcon** nor **suffixSymbolIcon** is passed in, **allowClose** determines whether the close icon is displayed. Default value: **false** If the value is **undefined**, the default value is used. |
| closeIcon | [ChipV2CloseConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2closeconfig) | No | Yes | Configuration of the close icon, including accessibility attribute configuration. Set this attribute when you need to customize the size or accessibility attributes of the close icon. Default value: - **fontSize**: when **size** is **ChipV2Size.SMALL**, the default value is $r('sys.float.chip_small_font_size'); in other cases, the default value is $r('sys.float.chip_normal_font_size'). - Accessibility: no accessibility description. If the value is **undefined**, the default value is used. |
| accessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of the **ChipV2** item in **ChipGroupV2**. This description is used to explain the **ChipV2** item in **ChipGroupV2** to users in detail. You should provide a relatively detailed text description for the attributes of the **ChipV2** item in **ChipGroupV2** to help users understand the operation to be performed and its possible results, especially when these results cannot be directly learned from the attributes and accessibility text of the **ChipV2** item in **ChipGroupV2** alone. If the **ChipV2** item in **ChipGroupV2** has both a text attribute and an accessibility description attribute and the item is selected, the system first announces the item's text attribute, and then announces the content of the accessibility description attribute. Default value: empty string. If the value is **undefined**, the default value is used. |
| accessibilityLevel | string | No | Yes | Accessibility level of the **ChipV2** item in **ChipGroupV2**. This attribute is used to control whether the **ChipV2** item in **ChipGroupV2** can be recognized by accessibility services. Supported values: **"auto"**: The attribute value of the **ChipV2** item in **ChipGroupV2** is converted to **"yes"**. **"yes"**: The **ChipV2** item in **ChipGroupV2** can be recognized by accessibility services. "no": The **ChipV2** item in **ChipGroupV2** cannot be recognized by accessibility services. **"no-hide-descendants"**: The **ChipV2** item in **ChipGroupV2** and all its child components cannot be recognized by accessibility services. If a value outside the supported range is passed in, the default value is used. Default value: **"auto"** If the value is **undefined**, the default value is used. |

#### ChipGroupV2Items

Defines the array class of the **ChipGroupV2** item, which inherits from Array<[ChipGroupV2Item](#chipgroupv2item)>.

**Since:** 26.0.0

**Decorator:** @ObservedV2

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

#### constructor

constructor(items: ChipGroupV2ItemConfig[])

A constructor used to create a **ChipGroupV2Items** object.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| items | [ChipGroupV2ItemConfig](#chipgroupv2itemconfig)[] | Yes | Array of **ChipGroupV2** item configurations. |

#### ChipGroupV2ItemStyle

Defines the common attribute class of **ChipV2**.

**Since:** 26.0.0

**Decorator:** @ObservedV2

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

#### Attributes

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| size | [ChipV2Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2size) \| [SizeT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#sizett12)<[LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12)> | No | Yes | Size of **ChipV2**. Default value: **ChipV2Size.NORMAL** If the value is **undefined**, the default value is used. Decorator: **@Trace** |
| backgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background color of **ChipV2**. Default value: **$r('sys.color.ohos_id_color_button_normal')** If the value is **undefined**, the default value is used. Decorator: **@Trace** |
| fontColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Font color of **ChipV2**. Default value: **$r('sys.color.ohos_id_color_text_primary')** If the value is **undefined**, the default value is used. Decorator: **@Trace** |
| selectedFontColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Font color of **ChipV2** when selected. After this attribute is set, when the **ChipV2** is selected, the label text is displayed in this color, replacing the **fontColor** in the unselected state. Default value: **$r('sys.color.ohos_id_color_text_primary_contrary')** If the value is **undefined**, the default value is used. Decorator: **@Trace** |
| selectedBackgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background color of **ChipV2** when selected. After this attribute is set, when the **ChipV2** is selected, the background is filled with this color, replacing the **backgroundColor** in the unselected state. Default value: **$r('sys.color.ohos_id_color_emphasize')** If the value is **undefined**, the default value is used. Decorator: **@Trace** |
| backgroundSystemMaterial | uiMaterial.[Material](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#material) | No | Yes | System material style of the component. Different materials have different effects, which can affect the component's [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) effect, and [materialFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23) effect. Default value: **undefined**, no material style is applied. Decorator: **@Trace** |
| selectedBackgroundSystemMaterial | uiMaterial.[Material](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#material) | No | Yes | System material style of the component in the selected state. After this attribute is set, when the **ChipV2** is selected, this material style is applied, replacing the **backgroundSystemMaterial** in the unselected state. Different materials have different effects, which can affect the component's [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) effect, and [materialFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23) effect. Default value: **undefined**, no material style is applied. Decorator: **@Trace** |

#### constructor

constructor(config: ChipGroupV2ItemStyleConfig)

A constructor used to create a **ChipGroupV2ItemStyle** object.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [ChipGroupV2ItemStyleConfig](#chipgroupv2itemstyleconfig) | Yes | Style configuration of the **ChipGroupV2** item. |

#### ChipGroupV2ItemStyleConfig

Defines the common attribute configuration of **ChipV2**.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| size | [ChipV2Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2size) \| [SizeT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#sizett12)<[LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12)> | No | Yes | Size of **ChipV2**. When using this attribute, import the **ChipV2Size** type from the **ChipV2** component. Default value: **ChipV2Size.NORMAL** If the value is **undefined**, the default value is used. |
| backgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background color of **ChipV2**. Default value: **$r('sys.color.ohos_id_color_button_normal')** If the value is **undefined**, the default value is used. |
| fontColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Font color of **ChipV2**. Default value: **$r('sys.color.ohos_id_color_text_primary')** If the value is **undefined**, the default value is used. |
| selectedFontColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Font color of **ChipV2** when selected. After this attribute is set, when the **ChipV2** is selected, the label text is displayed in this color, replacing the **fontColor** in the unselected state. Default value: **$r('sys.color.ohos_id_color_text_primary_contrary')** If the value is **undefined**, the default value is used. |
| selectedBackgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background color of **ChipV2** when selected. After this attribute is set, when the **ChipV2** is selected, the background is filled with this color, replacing the **backgroundColor** in the unselected state. Default value: **$r('sys.color.ohos_id_color_emphasize')** If the value is **undefined**, the default value is used. |
| backgroundSystemMaterial | uiMaterial.[Material](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#material) | No | Yes | System material style of the component. Different materials have different effects, which can affect the component's [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) effect, and [materialFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23) effect. Default value: **undefined**, no material style is applied. |
| selectedBackgroundSystemMaterial | uiMaterial.[Material](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#material) | No | Yes | System material style of the component in the selected state. After this attribute is set, when the **ChipV2** is selected, this material style is applied, replacing the **backgroundSystemMaterial** in the unselected state. Different materials have different effects, which can affect the component's [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) effect, and [materialFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23) effect. Default value: **undefined**, no material style is applied. |

#### ChipGroupV2Space

Defines the left and right padding of **ChipGroupV2** and the spacing between **ChipV2** components.

**Since:** 26.0.0

**Decorator:** @ObservedV2

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

#### Attributes

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| itemSpace | string \| number | No | Yes | Spacing between **ChipV2** components (percentage not supported). Increasing the spacing makes adjacent **ChipV2** components more dispersed and the overall layout looser; decreasing the spacing makes **ChipV2** components more compact. Value range: - number type: [0, +∞), for example, 0, 8, 16, 24.5. - string type: a string in fp \| vp \| px \| lpx units with a numeric value greater than or equal to 0, for example, "8vp", "16fp", "12px", "10lpx". - Not supported: negative numbers, percentage units, invalid string formats. If a value outside the valid range or in an unsupported format is passed, the default value is used. Default value: **8** Unit: vp If the value is **undefined**, the default value is used. Decorator: **@Trace** |
| startSpace | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Left padding (percentage not supported). Default value: **16** Unit: vp If the value is **undefined**, the default value is used. Decorator: **@Trace** |
| endSpace | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Right padding (percentage not supported). Default value: **16** Unit: vp If the value is **undefined**, the default value is used. Decorator: **@Trace** |

#### constructor

constructor(config: ChipGroupV2SpaceConfig)

A constructor used to create a **ChipGroupV2Space** object.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [ChipGroupV2SpaceConfig](#chipgroupv2spaceconfig) | Yes | Spacing configuration of **ChipGroupV2**. |

#### ChipGroupV2SpaceConfig

Defines the left and right padding of **ChipGroupV2** and the spacing configuration between **ChipV2** components.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| itemSpace | string \| number | No | Yes | Spacing between **ChipV2** components (percentage not supported). Value range: - number type: [0, +∞), for example, 0, 8, 16, 24.5. - string type: a string in fp \| vp \| px \| lpx units with a numeric value greater than or equal to 0, for example, "8vp", "16fp", "12px", "10lpx". - Not supported: negative numbers, percentage units, invalid string formats. If a value outside the valid range or in an unsupported format is passed, the default value is used. Default value: **8** Unit: vp If the value is undefined, the default value is used. |
| startSpace | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Left padding (percentage not supported). Default value: **16** Unit: vp If the value is **undefined**, the default value is used. |
| endSpace | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Right padding (percentage not supported). Default value: **16** Unit: vp If the value is **undefined**, the default value is used. |

#### ChipGroupV2Padding

Defines the top and bottom padding of **ChipGroupV2**, which is used to control its overall height.

**Since:** 26.0.0

**Decorator:** @ObservedV2

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

#### Attributes

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| top | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | No | Top padding of **ChipGroupV2** (percentage not supported). Default value: **14** Unit: vp If the value is **undefined**, the default value is used. Decorator: **@Trace** |
| bottom | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | No | Bottom padding of **ChipGroupV2** (percentage not supported). Default value: **14** Unit: vp If the value is **undefined**, the default value is used. Decorator: **@Trace** |

#### constructor

constructor(config: ChipGroupV2PaddingConfig)

A constructor used to create a **ChipGroupV2Padding** object.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [ChipGroupV2PaddingConfig](#chipgroupv2paddingconfig) | Yes | Padding configuration of **ChipGroupV2**. |

#### ChipGroupV2PaddingConfig

Defines the top and bottom padding configuration of **ChipGroupV2**, which is used to control its overall height.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| top | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | No | Top padding of **ChipGroupV2** (percentage not supported). Default value: **14** Unit: vp If the value is **undefined**, the default value is used. |
| bottom | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | No | Bottom padding of **ChipGroupV2** (percentage not supported). Default value: **14** Unit: vp If the value is **undefined**, the default value is used. |

#### ChipGroupV2IconGroupSuffix

Display custom content on the far right of the **ChipGroupV2** component. It supports configuring image icons, symbol icons, symbol icon configuration items, and icon background material styles. It is suitable for scenarios where an additional operation entry needs to be added at the end of a chip group.

```
ChipGroupV2IconGroupSuffix({
  items: Array<ChipGroupV2IconItemConfig | SymbolGlyphModifier | ChipGroupV2SymbolItemConfig>,
  iconBackgroundSystemMaterial?: uiMaterial.Material
})
```

**Since:** 26.0.0

**Decorator:** @ComponentV2

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| items | Array<[ChipGroupV2IconItemConfig](#chipgroupv2iconitemconfig) \| [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) \| [ChipGroupV2SymbolItemConfig](#chipgroupv2symbolitemconfig)> | Yes | @Require @Param | Array of custom items displayed in the suffix area, supporting **ChipGroupV2IconItemConfig** (image icon), **SymbolGlyphModifier** (symbol icon), or **ChipGroupV2SymbolItemConfig** (symbol icon configuration) types. When **SymbolGlyphModifier** is passed, using **symbolEffect** to modify the animation type and [effectStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#effectstrategy) to set the animation is not supported. |
| iconBackgroundSystemMaterial | uiMaterial.[Material](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#material) | No | @Param | System material style of the component. Different materials have different effects, which can affect the component's [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) effect, and [materialFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23) effect. Default value: **undefined**, meaning no material style is applied. |

#### build

build(): void

Constructs a **ChipGroupV2IconGroupSuffix** component.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

#### ChipGroupV2IconItemConfig

Defines the configuration of the suffix icon item, which is used to set the style, interaction, and accessibility attributes of the suffix icon.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | [ChipV2ImageIconConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2#chipv2imageiconconfig) | No | No | Custom suffix icon. After being set, the specified icon is displayed in the suffix area of the **ChipGroupV2**. To dynamically change the icon size, you must use the [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) type when introducing [ChipGroupV2IconGroupSuffix](#chipgroupv2icongroupsuffix), and set the icon size attribute through the methods provided by this type. For example, dynamically adjusting the size value through the **fontSize** or **size** method. |
| action | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | No | Response event of the custom suffix icon. |
| accessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text attribute of the suffix icon. It is used to further explain the suffix icon to users. You can set a relatively detailed explanatory text for this attribute of the suffix icon to help users understand the operation to be performed. For example, it helps users understand the possible consequences of the operation to be performed, especially when these consequences cannot be learned from the suffix icon's attributes and accessibility text. When the suffix icon has both a text attribute and an accessibility description attribute and the icon is selected, the text attribute of the icon is announced first, followed by the content of the accessibility description attribute. Default value: empty string. If the value is **undefined**, the default value is used. |
| accessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of the suffix icon. This description is used to explain the suffix icon to users in detail. You should provide a relatively detailed text description for this attribute of the suffix icon to help users understand the operation to be performed and its possible consequences, especially when these consequences cannot be directly learned from the suffix icon's attributes and accessibility text. When the suffix icon has both a text attribute and an accessibility description attribute and the icon is selected, the system announces the text attribute of the icon first, followed by the content of the accessibility description attribute. Default value: empty string. If the value is **undefined**, the default value is used. |
| accessibilityLevel | string | No | Yes | Accessibility level of the suffix icon. It is used to control whether the suffix icon can be recognized by accessibility services. Supported values: **"auto"**: The attribute value of the suffix icon is converted to **"yes"**. **"yes"**: The suffix icon can be recognized by accessibility services. **"no"**: The suffix icon cannot be recognized by accessibility services. **"no-hide-descendants"**: The suffix icon and all its child components cannot be recognized by accessibility services. If a value outside the supported range is passed in, the default value is used. Default value: **"auto"** If the value is **undefined**, the default value is used. |

#### ChipGroupV2SymbolItemConfig

Defines the configuration type of the suffix symbol icon.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences:** On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| symbol | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) | No | No | **SymbolGlyphModifier** configuration object for the suffix icon. After being set, the specified symbol icon is displayed in the suffix area of the **ChipGroupV2**, with support for configuring display style, rendering mode, color, and other attributes. **Note:** When **SymbolGlyphModifier** is passed in, using **symbolEffect** to modify the animation type and [effectStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#effectstrategy) to set the animation is not supported. |
| action | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | No | Response event for the suffix icon. |
| accessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text attribute of the suffix icon. It is used to provide further explanation of the trailing icon for users. You can set a relatively detailed description text for this attribute of the suffix icon to help users understand the operation to be performed. For example, it helps users understand the possible consequences of the operation to be performed, especially when these consequences cannot be learned from the suffix icon's attributes and accessibility text. When the suffix icon has both a text attribute and an accessibility description attribute and the icon is selected, the text attribute of the icon is announced first, followed by the content of the accessibility description attribute. Default value: empty string. If the value is **undefined**, the default value is used. |
| accessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of the suffix icon. This description is used to explain the suffix icon in detail to users. You should provide a relatively detailed text description for this attribute of the suffix icon to help users understand the operation to be performed and its possible consequences, especially when these consequences cannot be directly learned from the trailing icon's attributes and accessibility text. When the suffix icon has both a text attribute and an accessibility description attribute and the icon is selected, the system announces the text attribute of the icon first, followed by the content of the accessibility description attribute. Default value: empty string. If the value is **undefined**, the default value is used. |
| accessibilityLevel | string | No | Yes | Accessibility level of the suffix icon. It is used to control whether the trailing icon can be recognized by accessibility services. Supported values: **"auto"**: The attribute value of the suffix icon is converted to **"yes"**. **"yes"**: The suffix icon can be recognized by accessibility services. **"no"**: The suffix icon cannot be recognized by accessibility services. **"no-hide-descendants"**: The suffix icon and all its child components cannot be recognized by accessibility services. If a value outside the supported range is passed in, the default value is used. Default value: **"auto"** If the value is **undefined**, the default value is used. |

#### Examples

#### Example 1: Implementing ChipGroupV2 Without the Rightmost Custom Component

This example implements the effect of [ChipGroupV2](#chipgroupv2-1) without the rightmost custom component by not setting the **suffix** parameter.

```
import { ChipV2Size, ChipGroupV2, ChipGroupV2Items, ChipGroupV2ItemStyle, ChipGroupV2Space, ChipGroupV2Padding, ColorMetrics } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local selectedIndex: Array<number> = [0];

  build() {
    Column() {
      ChipGroupV2({
        // Each object in items sets the specific attributes of each ChipV2.
        items: new ChipGroupV2Items([
          {
            // Replace $r('app.media.icon') with the image resource file as required.
            prefixIcon: { src: $r('app.media.icon') },
            label: { text: 'Chip 1' },
            suffixIcon: { src: $r('sys.media.ohos_ic_public_cut') },
            allowClose: false
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_copy') },
            label: { text: 'Chip 2' },
            allowClose: true
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_clock') },
            label: { text: 'Chip 3' },
            allowClose: true
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_stream') },
            label: { text: 'Chip 4' },
            allowClose: true
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_mirror') },
            label: { text: 'Chip 5' },
            allowClose: true
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_stream') },
            label: { text: 'Chip 6' },
            allowClose: true
          },
        ]),
        // Set the style attribute of ChipV2.
        itemStyle: new ChipGroupV2ItemStyle({
          size: ChipV2Size.SMALL,
          backgroundColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_button_normal')),
          fontColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_text_primary')),
          selectedBackgroundColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_emphasize')),
          selectedFontColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_text_primary_contrary')),
        }),
        selectedIndexes: this.selectedIndex,
        multiple: false,
        chipGroupSpace: new ChipGroupV2Space({ itemSpace: 8, endSpace: 0 }),
        chipGroupPadding: new ChipGroupV2Padding({ top: 10, bottom: 10 }),
        onChange: (activatedChipsIndex: Array<number>) => {
          console.info('chips on clicked, activated index ' + activatedChipsIndex);
        },
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/3OIv4QGsR2WxnVRJR4ApiA/en-us_image_0000002800271490.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF03FADBEECCCF340512B94F46B62C0883C40C188E62B837077081544E46EB9A)

#### Example 2: Setting the Rightmost Custom Component of ChipGroupV2

This example implements the rightmost custom component effect of [ChipGroupV2](#chipgroupv2-1) by setting the **suffix** parameter.

Since API version 26.0.0, **ChipGroupV2** supports the **suffix** attribute.

```
import { ChipV2Size, ChipGroupV2, ChipGroupV2Items, ChipGroupV2IconGroupSuffix, ChipGroupV2ItemStyle, ChipGroupV2Space, ChipGroupV2Padding, ColorMetrics, LengthMetrics } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local selectedIndex: Array<number> = [0, 1, 2, 3, 4, 5];
  @Local selectedState: boolean = true;

  @Builder
  ChipGroupSuffix(): void {
    // Implement the rightmost custom component effect by referencing ChipGroupV2IconGroupSuffix.
    ChipGroupV2IconGroupSuffix({
      items: [{
        icon: { src: $r('sys.media.ohos_ic_public_search_filled'), size: { width: LengthMetrics.fp(36), height: LengthMetrics.fp(36) } },
        action: () => {
          if (this.selectedState === false) {
            this.selectedIndex = [0, 1, 2, 3, 4, 5];
            this.selectedState = true;
          } else {
            this.selectedIndex = [];
            this.selectedState = false;
          }
        }
      }
      ]
    })
  }

  build() {
    Column() {
      ChipGroupV2({
        // Each object in items sets the specific attributes of each ChipV2.
        items: new ChipGroupV2Items([
          {
            // Replace $r('app.media.icon') with the image resource file as required.
            prefixIcon: { src: $r('app.media.icon') },
            label: { text: 'Chip 1' },
            suffixIcon: { src: $r('sys.media.ohos_ic_public_cut') },
            allowClose: false
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_copy') },
            label: { text: 'Chip 2' },
            allowClose: true
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_clock') },
            label: { text: 'Chip 3' },
            allowClose: true
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_stream') },
            label: { text: 'Chip 4' },
            allowClose: true
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_mirror') },
            label: { text: 'Chip 5' },
            allowClose: true
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_stream') },
            label: { text: 'Chip 6' },
            allowClose: true
          },
        ]),
        // Set the style attribute of ChipV2.
        itemStyle: new ChipGroupV2ItemStyle({
          size: ChipV2Size.NORMAL,
          backgroundColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_button_normal')),
          fontColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_text_primary')),
          selectedBackgroundColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_emphasize')),
          selectedFontColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_text_primary_contrary')),
        }),
        selectedIndexes: this.selectedIndex,
        multiple: true,
        chipGroupSpace: new ChipGroupV2Space({ itemSpace: 8, endSpace: 0 }),
        chipGroupPadding: new ChipGroupV2Padding({ top: 10, bottom: 10 }),
        onChange: (activatedChipsIndex: Array<number>) => {
          console.info('chips on clicked, activated index ' + activatedChipsIndex);
        },
        // Rightmost custom component of ChipGroupV2.
        suffix: this.ChipGroupSuffix
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/Q160OH2eS3CoXD6xtmjcNQ/en-us_image_0000002800111558.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA846ECE435B453234BF7470176F72A5E7ABFE569C1506921A5B169943C32EF7)

#### Example 3: Setting Symbol Icons

This example uses [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) to set symbol icons for [ChipGroupV2IconGroupSuffix](#chipgroupv2icongroupsuffix) and [ChipGroupV2](#chipgroupv2-1).

Since API version 26.0.0, **ChipGroupV2IconGroupSuffix** and **ChipGroupV2** are added.

```
import { ChipV2Size, ChipGroupV2, ChipGroupV2Items, ChipGroupV2IconGroupSuffix, SymbolGlyphModifier, ChipGroupV2ItemStyle, ChipGroupV2Space, ChipGroupV2Padding, ColorMetrics } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local selectedIndex: Array<number> = [0, 1, 2, 3, 4, 5];
  @Local selectedState: boolean = true;
  @Local prefixModifierNormal: SymbolGlyphModifier = new SymbolGlyphModifier($r('sys.symbol.ohos_star'));
  @Local prefixModifierActivated: SymbolGlyphModifier =
    new SymbolGlyphModifier($r('sys.symbol.ohos_star')).fontColor([Color.Red]);
  @Local suffixModifierNormal: SymbolGlyphModifier = new SymbolGlyphModifier($r('sys.symbol.ohos_wifi'));
  @Local suffixModifierActivated: SymbolGlyphModifier =
    new SymbolGlyphModifier($r('sys.symbol.ohos_wifi')).fontColor([Color.Red]);

  @Builder
  ChipGroupSuffix(): void {
    // Implement a rightmost custom component of the component by referencing ChipGroupV2IconGroupSuffix.
    ChipGroupV2IconGroupSuffix({
      items: [
        new SymbolGlyphModifier($r('sys.symbol.magnifyingglass'))
          .onClick(() => {
            if (this.selectedState === false) {
              this.selectedIndex = [0, 1, 2, 3, 4, 5];
              this.selectedState = true;
            } else {
              this.selectedIndex = [];
              this.selectedState = false;
            }
          })
      ]
    })
  }

  build() {
    Column() {
      ChipGroupV2({
        // Each object in items sets the specific attributes of each ChipV2.
        items: new ChipGroupV2Items([
          {
            prefixSymbolIcon: { normal: this.prefixModifierNormal, activated: this.prefixModifierActivated },
            label: { text: 'Chip 1' },
            suffixSymbolIcon: { normal: this.suffixModifierNormal, activated: this.suffixModifierActivated },
            allowClose: false,
          },
          {
            prefixSymbolIcon: { normal: this.prefixModifierNormal, activated: this.prefixModifierActivated },
            label: { text: 'Chip 2' },
            allowClose: true,
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_clock') },
            label: { text: 'Chip 3' },
            allowClose: true,
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_stream') },
            label: { text: 'Chip 4' },
            allowClose: true,
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_mirror') },
            label: { text: 'Chip 5' },
            allowClose: true,
          },
          {
            prefixIcon: { src: $r('sys.media.ohos_ic_public_cast_stream') },
            label: { text: 'Chip 6' },
            allowClose: true,
          },
        ]),
        // Set the style attribute of ChipV2.
        itemStyle: new ChipGroupV2ItemStyle({
          size: ChipV2Size.NORMAL,
          backgroundColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_button_normal')),
          fontColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_text_primary')),
          selectedBackgroundColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_emphasize')),
          selectedFontColor: ColorMetrics.resourceColor($r('sys.color.ohos_id_color_text_primary_contrary')),
        }),
        selectedIndexes: this.selectedIndex,
        multiple: true,
        chipGroupSpace: new ChipGroupV2Space({ itemSpace: 8, endSpace: 0 }),
        chipGroupPadding: new ChipGroupV2Padding({ top: 10, bottom: 10 }),
        onChange: (activatedChipsIndex: Array<number>) => {
          console.info('chips on clicked, activated index ' + activatedChipsIndex);
        },
        // Rightmost custom component of ChipGroupV2.
        suffix: this.ChipGroupSuffix
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/uTStiozZQz26Gb5BYFzOog/en-us_image_0000002828551447.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=978BBE32805563E545121FAC30B34C848305DFC556699E92E6FA3C053E9893A4)

#### Example 4: Listening for Internal Attribute Changes of Object-Type Attributes in ChipGroupV2

Classes such as [ChipGroupV2Items](#chipgroupv2items), [ChipGroupV2Item](#chipgroupv2item), and [ChipGroupV2ItemStyle](#chipgroupv2itemstyle) are decorated with **@ObservedV2**, and the **ChipGroupV2** component receives attribute parameters through **@Param**. For primitive-type attributes decorated with **@Trace** (such as **itemSpace** of **ChipGroupV2Space**), **@Param** can already observe attribute changes and trigger UI refresh without additional processing. However, for internal attributes of object-type attributes in these classes (such as the **size** of **prefixIcon** in **ChipGroupV2Item**), the object types themselves are not decorated with **@ObservedV2**, so their internal attribute changes cannot be perceived by **@Param**, causing the UI not to refresh automatically when internal attributes are modified. Using the [makeObserved](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-statemanagement#makeobserved) API to wrap object-type attributes can supplement deep observation capability for the internal attributes of the object. For details about the **makeObserved** API, see [makeObserved API: Changing Unobservable Data to Observable Data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-makeobserved).

The following example compares two scenarios: when the **Change itemSpace** button is tapped to modify the **itemSpace** attribute of **chipGroupSpace** (a primitive-type attribute decorated with **@Trace**, which already supports observation), the UI refreshes automatically; when the **Change icon size** button is tapped to modify the internal attribute for **size** of **prefixIcon** in **ChipGroupV2Item** (an internal attribute of an object-type attribute, which is observable when **size** is wrapped with **UIUtils.makeObserved**), the UI also refreshes automatically.

```
import {
  ChipGroupV2,
  ChipGroupV2Items,
  ChipGroupV2ItemStyle,
  ChipGroupV2Space,
  ChipGroupV2Padding,
  LengthMetrics,
  UIUtils
} from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local items: ChipGroupV2Items = new ChipGroupV2Items([
    {
      // Use UIUtils.makeObserved to wrap size so that the internal attributes width and height can be observed.
      prefixIcon: {
        src: $r('sys.media.ohos_ic_public_clock'),
        size: UIUtils.makeObserved({ width: LengthMetrics.fp(16), height: LengthMetrics.fp(16) })
      },
      label: { text: 'Chip 1' }
    },
    {
      label: { text: 'Chip 2' }
    },
    {
      label: { text: 'Chip 3' }
    }
  ]);
  // The internal attributes of ChipGroupV2Space are already decorated by @Trace, so makeObserved is not required.
  @Local chipGroupSpace: ChipGroupV2Space = new ChipGroupV2Space({ itemSpace: 8 });
  @Local chipGroupPadding: ChipGroupV2Padding = new ChipGroupV2Padding({ top: 10, bottom: 10 });
  @Local itemStyle: ChipGroupV2ItemStyle = new ChipGroupV2ItemStyle({});
  @Local selectedIndexes: number[] = [];
  @Local currentIconSize: number = 16;
  @Local currentItemSpace: number = 8;

  build() {
    Column({ space: 10 }) {
      ChipGroupV2({
        items: this.items,
        $items: (items: ChipGroupV2Items) => { this.items = items; },
        itemStyle: this.itemStyle,
        chipGroupSpace: this.chipGroupSpace,
        chipGroupPadding: this.chipGroupPadding,
        selectedIndexes: this.selectedIndexes,
        $selectedIndexes: (indexes: number[]) => { this.selectedIndexes = indexes; },
      })
      // When a primitive attribute decorated by @Trace is changed, the UI is automatically refreshed.
      Button('Change itemSpace')
        .onClick(() => {
          this.currentItemSpace = this.currentItemSpace === 8 ? 16 : 8;
          this.chipGroupSpace.itemSpace = this.currentItemSpace;
        })
      // When the internal attributes of an object-type attribute is changed, the UI is also automatically refreshed because it is wrapped by makeObserved.
      Button('Change icon size')
        .onClick(() => {
          if (this.items.length >= 1 && this.items[0] && this.items[0].prefixIcon && this.items[0].prefixIcon.size) {
            this.currentIconSize = this.currentIconSize === 16 ? 30 : 16;
            this.items[0].prefixIcon.size.width = LengthMetrics.fp(this.currentIconSize);
            this.items[0].prefixIcon.size.height = LengthMetrics.fp(this.currentIconSize);
          }
        })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/ltvfNIoASjqQTmB0pNgRsA/en-us_image_0000002828671381.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F6CF600FFC193431CAA6CDD6F218518A14BDABCD5FFA1E96DA7484174786D6F)
