---
title: "ImageData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata
fileName: ts-components-canvas-imagedata
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Canvas Drawing"
updated: "2026-12-02 11:57:43"
---
# ImageData

An **ImageData** object stores pixel data rendered on a canvas.

This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

A constructor used to create an **ImageData** object. To ensure successful drawing, make sure the object's area does not exceed 16000 x 16000, with its width and height not greater than 16384 px. If the created area exceeds 536870911 px, the returned width and height are both 0 px, and **data** is **undefined**.

#### constructor

constructor(width: number, height: number, data?: Uint8ClampedArray)

Creates an **ImageData** object with the specified width, height, and color. If data is not defined, it is populated with a one‑dimensional array of 0s.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| width | number | Yes | Width of the rectangle. Default unit: vp Invalid values **NaN** and **Infinity** are treated as **0**. |
| height | number | Yes | Height of the rectangle. Default unit: vp Invalid values **NaN** and **Infinity** are treated as **0**. |
| data | [Uint8ClampedArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint8clampedarray) | No | A one-dimensional array of color values. The values range from 0 to 255. If the value specified is **undefined**, **data** is **undefined**. Default value: a one-dimensional array of all 0s |

#### constructor12+

constructor(width: number, height: number, data?: Uint8ClampedArray, unit?: LengthMetricsUnit)

Creates an **ImageData** object with the specified width, height, and color. If data is not defined, it is populated with a one‑dimensional array of 0s. The unit of the **ImageData** object can be configured using **unit**.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| width | number | Yes | Width of the rectangle. Default unit: vp Invalid values **NaN** and **Infinity** are treated as **0**. |
| height | number | Yes | Height of the rectangle. Default unit: vp Invalid values **NaN** and **Infinity** are treated as **0**. |
| data | [Uint8ClampedArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint8clampedarray) | No | A one-dimensional array of color values. The values range from 0 to 255. If the value specified is **undefined**, **data** is **undefined**. Default value: a one-dimensional array of all 0s |
| unit | [LengthMetricsUnit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetricsunit12) | No | Unit mode of the **ImageData** object. The value cannot be dynamically changed once set. The configuration method is the same as that of [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d). Invalid values **undefined**, **NaN** and **Infinity** are treated as the default value. Default value: **DEFAULT**. |

#### Properties

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | number | Yes | No | Actual width of the rectangle on the canvas. The unit is px. |
| height | number | Yes | No | Actual height of the rectangle on the canvas. The unit is px. |
| data | [Uint8ClampedArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint8clampedarray) | Yes | No | A one-dimensional array of color values. The values range from 0 to 255. |

The [px2vp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#px2vp12) API can be used for unit conversion.

#### Example

This example shows how to use the **getImageData** API to obtain an **ImageData** object.

```
// xxx.ets
@Entry
@Component
struct Translate {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  // Replace "common/images/1234.png" with the image resource file you use.
  private img: ImageBitmap = new ImageBitmap("common/images/1234.png");

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          this.context.drawImage(this.img, 0, 0, 130, 130)
          let imageData = this.context.getImageData(50, 50, 130, 130)
          this.context.putImageData(imageData, 150, 150)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/qwP7ia79TFSSLtWhgn1JpA/en-us_image_0000002828671245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=01481D5195125C750D1A569C006F7D0A1A5D5C9F0C463E4F2F9B748B6DC434E7)
