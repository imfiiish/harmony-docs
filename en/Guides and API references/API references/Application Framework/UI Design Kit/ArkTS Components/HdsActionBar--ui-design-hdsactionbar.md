---
title: "HdsActionBar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsactionbar
fileName: ui-design-hdsactionbar
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:48"
---
# HdsActionBar

This module enables multi-button actions. If there is a primary button, other buttons can expand and collapse from the primary button. This module includes 0 or 1 primary button, 0 or multiple non-primary buttons, and a background. You can use **CustomBuilder** to customize the primary button.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { HdsActionBar } from '@kit.UIDesignKit';
```

#### API

HdsActionBar({ primaryButton?: ActionBarButton, primaryButtonBuilder?: CustomBuilder, primaryButtonBuilderWidth?: LengthMetrics, startButtons?: Array<ActionBarButton>, endButtons?: Array<ActionBarButton>, actionBarStyle?: ActionBarStyle, isExpand?: boolean, $isExpand?: Callback<boolean>, blurStrategy?: BlurStrategy})

Key operation component of **HdsActionBar**.

**Decorator:** @ComponentV2

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| primaryButton | [ActionBarButton](#actionbarbutton) | No | @Param | Primary button. |
| primaryButtonBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | @BuilderParam | Custom primary button. **Note**: The priority of primaryButtonBuilder is higher than that of primaryButton. |
| primaryButtonBuilderWidth | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | @Param | Width of the primary button, which is set when the primary button is a custom one. |
| startButtons | Array<[ActionBarButton](#actionbarbutton)> | No | @Param | Button array preceding the primary button of the **HdsActionBar** component. |
| endButtons | Array<[ActionBarButton](#actionbarbutton)> | No | @Param | Button array following the primary button of the **HdsActionBar** component. |
| actionBarStyle | [ActionBarStyle](#actionbarstyle) | No | @Param | Style of the **HdsActionBar** component. |
| isExpand | boolean | No | @Param | Indicates whether the buttons of the **HdsActionBar** component are expanded or collapsed. The value **true** indicates expanded and the value **false** indicates collapsed. The default value is **false**. |
| $isExpand | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12) | No | @Event | Callback that indicates whether the **HdsActionBar** component is expanded. **Note**: If the input parameter of the callback function is true, the HdsActionBar is expanded. If the input parameter is false, the HdsActionBar is collapsed. |
| blurStrategy | [BlurStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#blurstrategy) | No | @Param | Effective strategy of the **HdsActionBar** component. The default value is **BlurStrategy.ADAPTIVE**. |

#### ActionBarButton

Defines buttons for the **HdsActionBar** component.

**Decorator**: @ObservedV2

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

#### Attributes

Defines attributes for **ActionBarButton**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Read-Only | Optional | Decorator Type | Description |
| --- | --- | --- | --- | --- | --- |
| width | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | @Trace | Width of the round button. **Note**: The unit can be px, vp, fp, or lpx. The unit percent is not supported. |
| backgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | @Trace | Background color of the round button. |
| shadowStyle | [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) \| [ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowtype10) | No | Yes | @Trace | Shadow of the round button. The default value is **ShadowStyle.OUTER_DEFAULT_LG**. |
| enabled | boolean | No | Yes | @Trace | Indicates whether the round button is enabled. The default value is **true**. **Note**: If enabled is set to true, the round button is enabled. If enabled is set to false, the round button is disabled. |
| baseIcon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | @Trace | Icon of the primary button in the initial state. **Note**: For a non-primary button, baseIcon is the icon of the non-primary button. |
| altIcon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | @Trace | Icon of the primary button after the expansion animation. **Note**: For a non-primary button, altIcon does not take effect. |
| iconFillColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | @Trace | Icon color of the round button. |
| iconSize | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | @Trace | Icon size of the round button. |
| baseIconSymbolGlyphModifier | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | @Trace | Modifier style of the round button icon before the expansion animation. |
| altIconSymbolGlyphModifier | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | @Trace | Modifier style of the round button icon after the expansion animation. |
| accessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | @Trace | Accessibility text of the round button. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. The default value is **""**. |
| accessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | @Trace | Accessibility description of the round button. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. Default value: **"Double-tap to activate"** |
| accessibilityLevel | string | No | Yes | @Trace | Accessibility level of the round button, which is used to set whether this component can be recognized by accessibility services. The options are as follows: **"auto"**: This option is treated as "yes" by the system for this component. **"yes"**: The component can be recognized by accessibility services. **"no"**: The component cannot be recognized by accessibility services. **"no-hide-descendants"**: Neither the component nor its child components can be recognized by accessibility services. Default value: **"auto"** |
| id | string | No | Yes | @Trace | ID of the round button, which is used for [openPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#openpopup18) binding. |
| hoverTips | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | @Trace | Floating message of the round button. |
| buttonModifier | [ButtonModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | @Trace | Modifier of the round button. |

#### constructor

constructor(options: ActionBarButtonOptions)

Constructor for **ActionBarButton**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ActionBarButtonOptions](#actionbarbuttonoptions) | Yes | Button parameters of the **HdsActionBar** component. |

#### ActionBarButtonOptions

Defines the constructor parameters of the **ActionBarButton** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Width of the round button. **Note**: The unit can be px, vp, fp, or lpx. The unit percent is not supported. |
| backgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background color of the round button. |
| shadowStyle | [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) \| [ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowstyle10) | No | Yes | Shadow of the round button. The default value is **ShadowStyle.OUTER_DEFAULT_LG**. |
| enabled | boolean | No | Yes | Indicates whether the round button is enabled. The default value is **true**. **Note**: If enabled is set to true, the round button is enabled. If enabled is set to false, the round button is disabled. |
| onClick | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | Yes | Tap event of the round button. |
| baseIcon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Icon of the primary button in the initial state. **Note**: For a non-primary button, baseIcon is the icon of the non-primary button. |
| altIcon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Icon of the primary button after the expansion animation. **Note**: For a non-primary button, altIcon does not take effect. |
| iconFillColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Icon color of the round button. |
| iconSize | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Icon size of the round button. |
| baseIconSymbolGlyphModifier | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Modifier style of the round button icon before the expansion animation. |
| altIconSymbolGlyphModifier | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Modifier style of the round button icon after the expansion animation. |
| accessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text of the round button. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. The default value is **""**. |
| accessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of the round button. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. Default value: **"Double-tap to activate"** |
| accessibilityLevel | string | No | Yes | Accessibility level of the round button, which is used to set whether this component can be recognized by accessibility services. The options are as follows: **"auto"**: This option is treated as "yes" by the system for this component. **"yes"**: The component can be recognized by accessibility services. **"no"**: The component cannot be recognized by accessibility services. **"no-hide-descendants"**: Neither the component nor its child components can be recognized by accessibility services. Default value: **"auto"** |
| id | string | No | Yes | ID of the round button, which is used for [openPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#openpopup18) binding. |
| hoverTips | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Floating message of the round button. |
| buttonModifier | [ButtonModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Modifier of the round button. |

#### ActionBarStyle

Defines the style of the **HdsActionBar** component.

**Decorator**: @ObservedV2

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

#### Attributes

Defines attributes for **ActionBarStyle**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Read-Only | Optional | Decorator Type | Description |
| --- | --- | --- | --- | --- | --- |
| height | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | @Trace | Background height of the **HdsActionBar** component. |
| backgroundBlurStyle | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | @Trace | Background blur effect of the **HdsActionBar** component. The default value is **BlurStyle.COMPONENT_REGULAR**. |
| backgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | @Trace | Background color of the **HdsActionBar** component. |
| innerSpace | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | @Trace | Distance between the primary button and the start button of the **HdsActionBar** component in the main axis direction, or distance between the primary button and the end button of the **HdsActionBar** component in the main axis direction. |
| startSpace | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | @Trace | Distance between the start button of the HdsActionBar in the main axis direction and the backplane frame (left frame when the buttons are arranged horizontally, or top frame when the buttons are arranged vertically). |
| endSpace | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | @Trace | Distance between the end button of the HdsActionBar in the main axis direction and the backplane frame (right frame when the buttons are arranged horizontally, or bottom frame when the buttons are arranged vertically). |
| enabled | boolean | No | Yes | @Trace | Indicates whether to enable the **HdsActionBar** component. The default value is **true**. **Note**: If enabled is set to false, the backplane and all buttons are disabled. If enabled is set to true, you can enable or disable each button separately. |
| isHorizontal | boolean | No | Yes | @Trace | Indicates whether the **HdsActionBar** component is horizontally or vertically arranged. The options are **true** (horizontal) and **false** (vertical). The default value is **true**. |
| isPrimaryIconChanged | boolean | No | Yes | @Trace | Indicates whether to change the primary button after the animation. The options are **true** (change the icon to **altIcon**) and **false** (keep the **baseIcon**). The default value is **false**. |
| margin | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | @Trace | Top and bottom margins of HdsActionBar. **Since:** 6.1.0(23) |

#### constructor

constructor(options: ActionBarStyleOptions)

Constructor for **ActionBarStyle**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ActionBarStyleOptions](#actionbarstyleoptions) | Yes | Style parameters of the **HdsActionBar** component. |

#### ActionBarStyleOptions

Defines the constructor parameters of the **ActionBarStyle** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| height | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Background height of the **HdsActionBar** component. |
| backgroundBlurStyle | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Background blur effect of the **HdsActionBar** component. The default value is **BlurStyle.COMPONENT_REGULAR**. |
| backgroundColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background color of the **HdsActionBar** component. |
| innerSpace | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Distance between the primary button and the start button of the **HdsActionBar** component in the main axis direction, or distance between the primary button and the end button of the **HdsActionBar** component in the main axis direction. |
| startSpace | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Distance from the start button of the HdsActionBar in the main axis direction to the background board border (left border when the buttons are arranged horizontally, or top border when the buttons are arranged vertically). |
| endSpace | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Distance from the end button of the HdsActionBar in the main axis direction to the background board border (right border when the buttons are arranged horizontally, or bottom border when the buttons are arranged vertically). |
| enabled | boolean | No | Yes | Indicates whether to enable the **HdsActionBar** component. The default value is **true**. **Note**: If enabled is set to false, the backplane and all buttons are disabled. If enabled is set to true, you can enable or disable each button separately. |
| isHorizontal | boolean | No | Yes | Indicates whether the **HdsActionBar** component is horizontally or vertically arranged. The options are **true** (horizontal) and **false** (vertical). The default value is **true**. |
| isPrimaryIconChanged | boolean | No | Yes | Indicates whether to change the primary button after the animation. The options are **true** (change the icon to **altIcon**) and **false** (keep the **baseIcon**). The default value is **false**. |
| margin | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Top and bottom margins of the HdsActionBar. **Since:** 6.1.0(23) |

#### Example

The following is a multi-button example of the **HdsActionBar** component:

```
import { HdsActionBar, ActionBarButton, ActionBarStyle } from '@kit.UIDesignKit'

@Entry
@ComponentV2
struct TestActionBar {
  @Local isExpand: boolean = true;
  @Local isPrimaryIconChanged: boolean = false;
  @Local primaryHoverTips: ResourceStr = 'Start';

  build() {
    Column() {
      HdsActionBar({
        startButtons: [new ActionBarButton({
          baseIcon: $r('sys.symbol.stopwatch_fill')
        })],
        endButtons: [new ActionBarButton({
          baseIcon: $r('sys.symbol.mic_fill')
        })],
        primaryButton: new ActionBarButton({
          baseIcon: $r('sys.symbol.plus'),
          altIcon: $r('sys.symbol.play_fill'),
          onClick: () => {
            this.isExpand = !this.isExpand;
            this.isPrimaryIconChanged = !this.isPrimaryIconChanged;
            if (this.isPrimaryIconChanged) {
              this.primaryHoverTips = 'Pause';
            } else {
              this.primaryHoverTips = 'Start';
            }
          },
          hoverTips: this.primaryHoverTips
        }),
        actionBarStyle: new ActionBarStyle({
          isPrimaryIconChanged: this.isPrimaryIconChanged
        }),
        isExpand: this.isExpand!!
      })
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xF1F3F5)
    .justifyContent(FlexAlign.Center)
    .alignItems(HorizontalAlign.Center)
  }
}
```

The display effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/7QKQUHkeS4uwG8ijIG3uIQ/en-us_image_0000002800271928.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FC82F77E18BAFB7170A18DBBD0A75D4107FD6485BB3F2CABB13F79492525B98)
