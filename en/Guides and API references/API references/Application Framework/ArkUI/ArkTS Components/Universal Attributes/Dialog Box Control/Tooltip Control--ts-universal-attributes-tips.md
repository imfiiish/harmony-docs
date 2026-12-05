---
title: "Tooltip Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-tips
fileName: ts-universal-attributes-tips
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Dialog Box Control"
updated: "2026-12-02 11:59:26"
---
# Tooltip Control

You can bind a floating tooltip to a component. The tooltip automatically appears when a pointer hovers over the component and disappears when the pointer moves away.

- This API is supported since API version 19. Newly added content in later versions is marked with a superscript to indicate the version in which it was introduced.
- The APIs of this module can be used only in the stage model.
- Tips control depends on the device being able to trigger [hover events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover). Tips control cannot be used on hardware devices that cannot trigger [hover events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover).

#### bindTips

bindTips(message: TipsMessageType, options?: TipsOptions): T

Binds a tooltip to the component.

When the [enabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-enable#enabled) universal attribute of the component bound with **bindTips** is set to **false**, the tooltip can still be displayed.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | [TipsMessageType](#tipsmessagetype) | Mandatory | Content of the tooltip. |
| options | [TipsOptions](#tipsoptions) | No | Parameters of the tooltip. Default value: { appearingTime: 700, disappearingTime: 300, appearingTimeWithContinuousOperation: 300, disappearingTimeWithContinuousOperation: 0, enableArrow: true, arrowPointPosition: ArrowPointPosition.CENTER, arrowWidth: 16,arrowHeight: 8, showAtAnchor: TipsAnchorType.TARGET } |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### TipsOptions

Defines the parameters of the tooltip.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| appearingTime | number | No | Yes | Delay before the tooltip appears. The maximum delay is 4000 ms. Values exceeding 4000 ms are capped at 4000 ms. Default value: **700**. Unit: ms. **Atomic service API**: This API can be used in atomic services since API version 19. |
| disappearingTime | number | No | Yes | Delay before the tooltip disappears. The maximum delay is 4000 ms. Values exceeding 4000 ms are capped at 4000 ms. Default value: **300**. Unit: ms. **Atomic service API**: This API can be used in atomic services since API version 19. |
| appearingTimeWithContinuousOperation | number | No | Yes | Delay before the tooltip appears when multiple tooltips are displayed consecutively. The maximum delay is 4000 ms. Values exceeding 4000 ms are capped at 4000 ms. Default value: **300**. Unit: ms. **Atomic service API**: This API can be used in atomic services since API version 19. |
| disappearingTimeWithContinuousOperation | number | No | Yes | Delay before the tooltip disappears when multiple tooltips are displayed consecutively. The maximum delay is 4000 ms. Values exceeding 4000 ms are capped at 4000 ms. Default value: **0**. Unit: ms. **Atomic service API**: This API can be used in atomic services since API version 19. |
| enableArrow | boolean | No | Yes | Whether to display the tooltip arrow. Default value: **true**. **true**: yes. **false**: no. **NOTE** If the available space on the screen is insufficient, the tooltip will cover part of the component and the arrow will not be displayed. **Atomic service API**: This API can be used in atomic services since API version 19. |
| arrowPointPosition | [ArrowPointPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#arrowpointposition11) | No | Yes | Position of the tooltip arrow relative to the parent component. The bubble arrow has three optional positions in the vertical and horizontal directions: **Start**, **Center**, and **End**. All positions are within the parent component area, and do not exceed the boundary of the parent component or cover the rounded corner area. Default value: **ArrowPointPosition.CENTER** **Atomic service API:** This API can be used in atomic services since API version 19. |
| arrowWidth | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Width of the tooltip arrow. If the set width exceeds the length of the edge minus twice the tooltip's corner radius, the arrow is not drawn. Default value: **16**. Unit: vp. **NOTE** Percentage values are not supported. **Atomic service API**: This API can be used in atomic services since API version 19. |
| arrowHeight | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Height of the tooltip arrow. Default value: **8**. Unit: vp. **NOTE** Percentage values are not supported. **Atomic service API**: This API can be used in atomic services since API version 19. |
| showAtAnchor20+ | [TipsAnchorType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#tipsanchortype20) | No | Yes | Anchor type of the tooltip. Default value: **TipsAnchorType.TARGET**. **NOTE** If the anchor type of the tooltip is **TipsAnchorType.CURSOR**, the tooltip does not display an arrow. **Atomic service API**: This API can be used in atomic services since API version 20. |
| systemMaterial | [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) | No | Yes | System material of the tooltip. Default value: undefined, which clears the material effect set by this API. **NOTE** Different system materials have different effects on attributes. This API affects background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), border color [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), border width [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and shadow [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow). When a system material is set, the preceding APIs do not take effect. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. |

#### TipsMessageType

type TipsMessageType = ResourceStr | StyledString

Defines the type of the tooltip message.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | Type used to represent the types that can be used by input parameters of the string type. |
| [StyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#styledstring) | Styled string. |

#### Example

You can preview how this component looks on a real device, but not in DevEco Studio Previewer.

#### Example 1: Binding a Tooltip

This example shows how to bind a tooltip to a button using **bindTips**.

```
// xxx.ets
@Entry
@Component
struct TipsExample {
  build() {
    Flex({ direction: FlexDirection.Column }) {
      Button('Hover Tips')
        .bindTips("Tips", {
          appearingTime: 700,
          disappearingTime: 300,
          appearingTimeWithContinuousOperation: 300,
          disappearingTimeWithContinuousOperation: 0,
          enableArrow: true,
        })
        .position({ x: 100, y: 250 })
    }.width('100%').padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/0qFLnd8RQraIC6fPm6JJVA/en-us_image_0000002800111004.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF6B42A33183B496737AB5752D06799D5214630F82E892BF964B4022A69F119D)

#### Example 2: Displaying and Hiding Multiple Tooltips

This example demonstrates how to configure multiple tooltips to appear and disappear in sequence using **bindTips**.

```
// xxx.ets

@Entry
@Component
struct TipsExample {
  build() {
    Flex({ direction: FlexDirection.Column }) {
      Button('Hover Tips')
        .bindTips("Tips", {
          appearingTime: 700,
          disappearingTime: 300,
          appearingTimeWithContinuousOperation: 300,
          disappearingTimeWithContinuousOperation: 0,
          enableArrow: true,
        })
        .position({ x: 100, y: 250 })

      Button('Hover Tips')
        .bindTips("Tips", {
          appearingTime: 700,
          disappearingTime: 300,
          appearingTimeWithContinuousOperation: 300,
          disappearingTimeWithContinuousOperation: 0,
          enableArrow: true,
        })
        .position({ x: 100, y: 350 })

    }.width('100%').padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/eBl6ILPOScGRi7RvZJAm4g/en-us_image_0000002828550895.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=C765BE92B2AB1586BFDFE1D8BAB1B1A46A0FABE47FB38D57A77214C1DA07041B)

#### Example 3: Setting the System Material Effect of a Tooltip

This example implements the system material effect of **bindTips** by setting the **systemMaterial** attribute in [TipsOptions](#tipsoptions).

Since API version 26.0.0, the **systemMaterial** attribute is added to **TipsOptions**.

```
// xxx.ets
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct TipsExample {
  build() {
    Flex({ direction: FlexDirection.Column }) {
      Button('Hover Tips')
        .bindTips("Tooltip Test", {
          // Control whether to set the system material.
          systemMaterial: new uiMaterial.ImmersiveMaterial({
            style: uiMaterial.ImmersiveStyle.THIN
          })
        })
        .position({ x: 100, y: 300 })
    }.width('100%').padding({ top: 5 })
    // Replace it with the actual resource file.
    .backgroundImage($r("app.media.img"))
    .backgroundImageSize({width: '100%', height: '100%'})
  }
}
```

When the system material is not set:

After the system material is set:
