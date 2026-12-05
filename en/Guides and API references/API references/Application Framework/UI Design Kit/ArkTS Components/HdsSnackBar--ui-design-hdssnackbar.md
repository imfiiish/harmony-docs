---
title: "HdsSnackBar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssnackbar
fileName: ui-design-hdssnackbar
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:38"
---
# HdsSnackBar

This module provides non-modal pop-ups that can be used for displaying short notifications. A pop-up contains the icon, content, and operation areas.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { HdsSnackBar } from '@kit.UIDesignKit';
```

#### HdsSnackBar

Defines the **HdsSnackBar** class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

#### constructor

constructor(uiContext: UIContext)

Obtains an **HdsSnackBar** object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uiContext | [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) | Yes | UI context of the app. |

#### show

show(icon: SnackBarIconOptions, message: SnackBarMessageOptions, operation: SnackBarOperationOptions, style?: SnackBarStyleOptions): void

Displays a pop-up of the **HdsSnackBar** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| icon | [SnackBarIconOptions](#snackbariconoptions) | Yes | Settings of the icon area of the **HdsSnackBar** component. |
| message | [SnackBarMessageOptions](#snackbarmessageoptions) | Yes | Settings of the message in the content area of the **HdsSnackBar** component. |
| operation | [SnackBarOperationOptions](#snackbaroperationoptions) | Yes | Settings of the operation area of the **HdsSnackBar** component. |
| style | [SnackBarStyleOptions](#snackbarstyleoptions) | No | Style settings of the **HdsSnackBar** component. |

#### dismiss

dismiss(): void

Closes the popup of the **HdsSnackBar** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

#### SnackBarIconOptions

Defines icons on the left side of the **HdsSnackBar** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Icon resource of the **HdsSnackBar** component. Both the **SymbolGlyph** and **Image** types are supported. |
| iconType | [SnackBarIconType](#snackbaricontype) | No | Yes | Icon type of the **HdsSnackBar** component. The default value is **SnackBarIconType.SMALL**. |
| iconModifier | [ImageModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Modifier of an icon of the **Image** type. |
| iconSymbolModifier | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Modifier of an icon of the **SymbolGlyph** type. |
| iconBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Custom builder of the left icon in HdsSnackBar. This parameter has a higher priority than the icon. **Since**: 26.0.0 |
| iconBuilderWidth | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Width of the custom builder of the left icon in HdsSnackBar. This parameter has a higher priority than the icon. **Since**: 26.0.0 |

#### SnackBarMessageOptions

Defines the message displayed in the content area in the middle of the **HdsSnackBar** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Title of the message displayed in the middle of the **HdsSnackBar** component. |
| titleColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Color of the message title displayed in the middle of the **HdsSnackBar** component. |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Body of the message displayed in the middle of the **HdsSnackBar** component. |
| contentColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Color of the message body displayed in the middle of the **HdsSnackBar** component. |
| titleModifier | [TextModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Title style modifier of the middle text in the HdsSnackBar. **Since**: 26.0.0 |
| contentModifier | [TextModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Modifier for the content style of the middle text in HdsSnackBar. **Since**: 26.0.0 |

#### SnackBarOperationOptions

Defines the operation area on the right of the **HdsSnackBar** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| operationType | [SnackBarOperationType](#snackbaroperationtype) | No | Yes | Element style of the operation area on the right of the **HdsSnackBar** component. |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text on the text button on the right side of the **HdsSnackBar** component. **Note**: This parameter does not take effect when the right operation area is a close button (that is, operationType is set to CLOSE_BUTTON_ONLY). |
| contentColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Color of the text on the text button on the right side of the **HdsSnackBar** component. **Note**: This parameter does not take effect when the right operation area is a close button (that is, operationType is set to CLOSE_BUTTON_ONLY). |
| onContentClick | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12) | No | Yes | Tap event of the text button on the right side of the **HdsSnackBar** component. **Note**: This parameter does not take effect when the right operation area is a close button or a text button with a right arrow (that is, operationType is set to CLOSE_BUTTON_ONLY or TEXT_WITH_ARROW). |
| contentAccessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text on the text button on the right side of the **HdsSnackBar** component. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. Default value: **""** **Note**: This parameter does not take effect when the operation type in the right area is CLOSE_BUTTON_ONLY. |
| contentAccessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of the text button on the right side of the **HdsSnackBar** component. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. Default value: **"Double-tap to activate"** **Note**: This parameter does not take effect when the operation type in the right area is CLOSE_BUTTON_ONLY. |
| onCloseButtonClick | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12) | No | Yes | Tap event of the close icon on the right side of the **HdsSnackBar** component. **Description**: This parameter does not take effect when the right operation area is a text button or a text button with a right arrow (that is, operationType is TEXT_ONLY or TEXT_WITH_ARROW). |
| closeSymbolModifier | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Icon style modifier of the close button in the right operation area of the HdsSnackBar. **Since**: 26.0.0 |
| closeButtonAccessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text on the close icon on the right side of the **HdsSnackBar** component. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. Default value: **""** **Description**: This parameter does not take effect when the right operation area is a text button or a text button with a right arrow (that is, operationType is TEXT_ONLY or TEXT_WITH_ARROW). |
| closeButtonAccessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of the close icon on the right side of the **HdsSnackBar** component. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. Default value: **"Double-tap to activate"** **Note**: This parameter does not take effect when the operation area on the right is a text button or a text button with a right arrow (that is, operationType is TEXT_ONLY or TEXT_WITH_ARROW). |
| arrowColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12)[] | No | Yes | Color of the right arrow on the right side of the **HdsSnackBar** component. **Note**: This parameter takes effect when the operation area on the right is a text button with a right arrow (that is, operationType is TEXT_WITH_ARROW). |
| onArrowClick | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12) | No | Yes | Tap event of the text button with a right arrow on the right side of the **HdsSnackBar** component. **Note**: This parameter takes effect when the operation area on the right is a text button with a right arrow (that is, operationType is TEXT_WITH_ARROW). |
| highlightBackBoardColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background color of the highlighted text button on the right side of the **HdsSnackBar** component. **Note**: This parameter takes effect when the operation area on the right is a highlighted button with a close button (that is, operationType is HIGHLIGHT_TEXT_WITH_CLOSE). |
| textButtonId | string | No | Yes | ID of the text or highlighted text button of the **HdsSnackBar** component. **Note**: This parameter does not take effect when the operation area on the right is a close button or a text button with a right arrow (that is, operationType is set to CLOSE_BUTTON_ONLY or TEXT_WITH_ARROW). |
| cancelButtonId | string | No | Yes | ID of the close icon of the **HdsSnackBar** component. **Note**: This parameter does not take effect when the operation area on the right is a text button or a text button with a right arrow (that is, operationType is set to TEXT_ONLY or TEXT_WITH_ARROW). |
| arrowButtonId | string | No | Yes | ID of the text button with a right arrow in the **HdsSnackBar** component. **Note**: This parameter takes effect when the operation area on the right is a text button with a right arrow (that is, operationType is set to TEXT_WITH_ARROW). |

**Note:**

1. When operationType is set to TEXT_WITH_ARROW, the interactive target area of onArrowClick is the entire SnackBar container. Therefore, you do not need to set onContentClick.

- textButtonId, cancelButtonId, and arrowButtonId are used as the focus traversal IDs.

#### SnackBarStyleOptions

Defines the style of the **HdsSnackBar** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Width of the **HdsSnackBar** component. |
| backgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background color of the **HdsSnackBar** component. |
| backgroundBlurStyle | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Background blur effect of the **HdsSnackBar** component. |
| duration | number | No | Yes | Duration until the **HdsSnackBar** component automatically disappears when it is configured for scheduled notification display. The default value is **5000**. Unit: ms. The value range is (-∞, +∞). If this parameter is set to a value less than or equal to 0, the pop-up will be displayed in permanent mode. |
| keyboardDownAvoidHeight | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Avoidance height for the **HdsSnackBar** component when the on-screen keyboard is collapsed. |
| keyboardUpAvoidHeight | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Avoidance height for the **HdsSnackBar** component when the on-screen keyboard is expanded. |
| nextFocusId | string | No | Yes | ID of the next component to which the focus will shift from the **HdsSnackBar** component. |
| theme | [Theme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#theme) \| [CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) | No | Yes | Theme of the **HdsSnackBar** component. |
| themeColorMode | [ThemeColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode) | No | Yes | Theme color of the **HdsSnackBar** component. |
| pressBackCallback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12) | No | Yes | Callback function customized for an app, to return to the previous page when an **HdsSnackBar** pop-up is displayed and a user swipes left. |
| blurStrategy | [BlurStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#blurstrategy) | No | Yes | Effective strategy of the **HdsSnackBar** component. The default value is **BlurStrategy.ADAPTIVE**. |
| isHeightAdaptive | boolean | No | Yes | Whether the height of the HdsSnackBar background adapts to the text content in the component. true: The height of the background adapts to the text content in the component. false: The height of the background does not adapt to the text content in the component. The default value is **false**. **Since:** 6.1.0(23) |

#### SnackBarOperationType

Defines the enumeration of **SnackBarOperationType**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| TEXT_ONLY | 0 | Text button. |
| CLOSE_BUTTON_ONLY | 1 | Close icon. |
| TEXT_WITH_ARROW | 2 | Text button with a right arrow. |
| TEXT_WITH_CLOSE | 3 | Text button with a close icon. |
| HIGHLIGHT_TEXT_WITH_CLOSE | 4 | Highlighted text button with a close icon. |

#### SnackBarIconType

Defines the enumeration of **SnackBarIconType**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| SMALL | 0 | Small icon. |
| NORMAL | 1 | Common-size icon. |

#### Example

The **HdsSnackBar** component provides pop-ups that support operation buttons.

```
import {
  HdsSnackBar,
  SnackBarIconOptions,
  SnackBarMessageOptions,
  SnackBarOperationOptions,
  SnackBarStyleOptions,
  SnackBarOperationType
} from '@kit.UIDesignKit'

@Entry
@ComponentV2
struct TestSnackBar {
  uiContext: UIContext = this.getUIContext();
  hdsSnackBar: HdsSnackBar = new HdsSnackBar(this.uiContext);
  icon: SnackBarIconOptions = {
    icon: $r('sys.symbol.checkmark_circle')
  }
  message: SnackBarMessageOptions = {
    title: $r('sys.string.ohos_id_text_location_button_description_current_position'),
    content: $r('sys.string.ohos_id_text_save_button_description_save')
  }
  operation: SnackBarOperationOptions = {
    operationType: SnackBarOperationType.TEXT_WITH_CLOSE,
    content: $r('sys.string.ohos_id_text_save_button_description_save_image'),
    textButtonId: 'snackBarTextButton'
  }
  style: SnackBarStyleOptions = {
    nextFocusId: 'button',
    duration: -1
  }

  build() {
    Column() {
      Blank()
        .height(400)
      Button ('The snack bar in the right operation area is a text button and a close button. It is resident.')
        .onClick(() => {
          this.hdsSnackBar.show(this.icon, this.message, this.operation, this.style);
        })
        .id("button")

      Button ('follow')
        .nextFocus({
          // The ID of the forward button must be the same as the value of textButtonId passed in the SnackBarOperationOptions API.
          forward: 'snackBarTextButton'
        })
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xF1F3F5)
  }
}
```

The display effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/uz_E5M92TwOAzQ7vptCH-Q/en-us_image_0000002828551879.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5BE71377E55E15C90F3FA2622FCD48AA763F6D2250D99B1C147326427F4EC23)
