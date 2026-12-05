---
title: "Common Canvas Rendering Methods"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-method
fileName: ts-components-canvas-common-method
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Canvas Drawing"
updated: "2026-12-02 11:58:20"
---
# Common Canvas Rendering Methods

Provides common drawing methods for the canvas drawing components [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d) and [OffscreenCanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-offscreencanvasrenderingcontext2d).

- The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The following methods, when called in hidden pages, will generate caches. Avoid frequently refreshing the canvas in hidden pages.

#### fillRect

fillRect(x: number, y: number, w: number, h: number): void

Fills a rectangle.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the upper left corner of the rectangle. Abnormal values **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and no drawing is performed. Default unit: vp |
| y | number | Yes | Y coordinate of the upper left corner of the rectangle. Abnormal values **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and no drawing is performed. Default unit: vp |
| w | number | Yes | Width of the rectangle. Abnormal values **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and no drawing is performed. Default unit: vp |
| h | number | Yes | Height of the rectangle. Abnormal values **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and no drawing is performed. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct FillRect {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.fillRect(30, 30, 100, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
       })
      }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/_xq6XXMLSoWNrMIkLuLPZw/en-us_image_0000002800111400.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA1F6429344EA50390BDC737814A9242712FB426DF0801307E35D06911A59AD9)

#### strokeRect

strokeRect(x: number, y: number, w: number, h: number): void

Draws a rectangle with a border, without filling the interior.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the upper left corner of the rectangle. Abnormal values such as **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and will not be drawn. Default unit: vp |
| y | number | Yes | Y coordinate of the upper left corner of the rectangle. Abnormal values such as **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and will not be drawn. Default unit: vp |
| w | number | Yes | Width of the rectangle. Abnormal values such as **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and will not be drawn. Default unit: vp |
| h | number | Yes | Height of the rectangle. Abnormal values such as **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and will not be drawn. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct StrokeRect {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.strokeRect(30, 30, 200, 150)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
      })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/fiYZbwPCSzeCJcq-9ggGOA/en-us_image_0000002828551291.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=686FD3E57A78262CE13C837D94B6B6DCDDCD91CC1CD82E583947352ED5693D3C)

#### clearRect

clearRect(x: number, y: number, w: number, h: number): void

Clears the drawn content in the specified area.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the upper left corner of the rectangle. Abnormal values **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and no drawing is performed. Default unit: vp |
| y | number | Yes | Y coordinate of the upper left corner of the rectangle. Abnormal values **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and no drawing is performed. Default unit: vp |
| w | number | Yes | Width of the rectangle. Abnormal values **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and no drawing is performed. Default unit: vp |
| h | number | Yes | Height of the rectangle. Abnormal values **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values and no drawing is performed. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct ClearRect {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.fillStyle = 'rgb(0,0,255)'
          offContext.fillRect(20, 20, 200, 200)
          offContext.clearRect(30, 30, 150, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/N3gni6KrSUGMSAlh8FKkeQ/en-us_image_0000002828671227.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=152F62A8AB427BF7AC0F91D8B00DB5C029DBEEC45F6ACED81857DFB93D76EAAB)

#### fillText

fillText(text: string, x: number, y: number, maxWidth?: number): void

Draws filled text.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text content to draw. Anomalous values such as **undefined** or **null** are treated as invalid values, and no drawing is performed. |
| x | number | Yes | X-coordinate of the starting point for drawing the text. Anomalous values such as **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values, and no drawing is performed. Default unit: vp |
| y | number | Yes | Y-coordinate of the starting point for drawing the text. Anomalous values such as **undefined**, **null**, **NaN**, or **Infinity** are treated as invalid values, and no drawing is performed. Default unit: vp |
| maxWidth | number | No | Maximum width allowed for the text. Anomalous value **null** is treated as an invalid value, and no drawing is performed. **undefined**, **NaN**, or **Infinity** are processed as default values. Default unit: vp Default value: no width limit. |

**Example**

```
// xxx.ets
@Entry
@Component
struct FillText {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.font = '30px sans-serif'
          offContext.fillText("Hello World!", 20, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
      })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/qe3U3aYLS6-hauWw-z9sJA/en-us_image_0000002800271338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A9E34321DC7455BF6F1430A06DC817A4E69BC645387782A60C837B1B1304B2D)

#### strokeText

strokeText(text: string, x: number, y: number, maxWidth?: number): void

Draws stroked text.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text content to draw. If the value is **undefined** or **null**, it is treated as an invalid value and no drawing is performed. |
| x | number | Yes | X-coordinate of the starting point for text rendering. If the value is **undefined**, **null**, **NaN**, or **Infinity**, it is treated as an invalid value and no drawing is performed. Default unit: vp |
| y | number | Yes | Y-coordinate of the starting point for text rendering. If the value is **undefined**, **null**, **NaN**, or **Infinity**, it is treated as an invalid value and no drawing is performed. Default unit: vp |
| maxWidth | number | No | Maximum width of the text to draw. If the value is null, it is treated as an invalid value and no drawing is performed. If the value is **undefined**, **NaN**, or **Infinity**, the default value is used. Default unit: vp Default value: no width limit |

**Example**

```
// xxx.ets
@Entry
@Component
struct StrokeText {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.font = '55px sans-serif'
          offContext.strokeText("Hello World!", 20, 60)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
      })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/jg0xXp_dRxylCZ-KaavGKg/en-us_image_0000002828671269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=232579137C459FE11D84EC0B2C84F81E714B9DAD28CB9992E815D407B67C953E)

#### measureText

measureText(text: string): TextMetrics

Returns a text measurement object, through which the width of the specified text can be obtained.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text to be measured. |

**Return value**

| Type | Description |
| --- | --- |
| [TextMetrics](#textmetrics) | Text metrics. If an invalid value (**undefined** or **null**) is passed in, the text is processed as "undefined" or "null". |

**Example**

```
// xxx.ets
@Entry
@Component
struct MeasureText {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.font = '50px sans-serif'
          offContext.fillText("Hello World!", 20, 100)
          offContext.fillText("width:" + offContext.measureText("Hello World!").width, 20, 200)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
      })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/bvjGcHshQ6uSDgiFGEXxSA/en-us_image_0000002800271380.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEDC634A6613FCBF296959DE70981AD43D391B2689E4427F53F45FDDFEF96FC9)

#### stroke

stroke(): void

Performs a stroke operation based on the current path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
// xxx.ets
@Entry
@Component
struct Stroke {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.moveTo(125, 25)
          offContext.lineTo(125, 105)
          offContext.lineTo(175, 105)
          offContext.lineTo(175, 25)
          offContext.strokeStyle = 'rgb(255,0,0)'
          offContext.stroke()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/BkXLNHGoRt6Ek_jAmdUorQ/en-us_image_0000002800111444.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=2797E72530005DBD2A0B417BEBDF21393132C7785F3BDF030710C431ADA41530)

#### stroke

stroke(path: Path2D): void

Performs stroke drawing based on the specified path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | [Path2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-path2d) | Yes | Path2D to draw. If an invalid value (**undefined** or **null**) is passed, no drawing will be performed. |

**Example**

```
// xxx.ets
@Entry
@Component
struct Stroke {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  private path2Da: Path2D = new Path2D();

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          this.path2Da.moveTo(25, 25)
          this.path2Da.lineTo(25, 105)
          this.path2Da.lineTo(75, 105)
          this.path2Da.lineTo(75, 25)
          offContext.strokeStyle = 'rgb(0,0,255)'
          offContext.stroke(this.path2Da)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/lf73sdpAQVuuAJDq35ybkQ/en-us_image_0000002828551335.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=3708DA48F45CAE10B5DBDC6BB93BFAE2A77F40675A4009DB380E62C5FBD6227C)

#### beginPath

beginPath(): void

Creates a new drawing path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
// xxx.ets
@Entry
@Component
struct BeginPath {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.beginPath()
          offContext.lineWidth = 6
          offContext.strokeStyle = '#0000ff'
          offContext.moveTo(15, 80)
          offContext.lineTo(280, 160)
          offContext.stroke()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/-qybqaILRX-8SqdPQrfVWg/en-us_image_0000002828671271.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7398EF0CC66668E7AD64F83D092A166487059572AABFC30A1AAC46724B8CC49)

#### moveTo

moveTo(x: number, y: number): void

Moves the path from the current point to a specified point.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the target position. In versions earlier than API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. In API version 18 and later, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y | number | Yes | Y coordinate of the target position. In versions earlier than API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. In API version 18 and later, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |

In versions earlier than API version 18, if the **moveTo** API is not executed or the **moveTo** API passes invalid parameters, the path starts with (0,0).

In API version 18 and later, if the **moveTo** API is not executed or the **moveTo** API passes invalid parameters, the path starts from the start point of the **lineTo**, **arcTo**, **bezierCurveTo**, or **quadraticCurveTo** API that is called for the first time.

**Example**

```
// xxx.ets
@Entry
@Component
struct MoveTo {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.beginPath()
          offContext.moveTo(10, 10)
          offContext.lineTo(280, 160)
          offContext.stroke()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/IpUFLfUDTcuVwSlvATO0qg/en-us_image_0000002800271396.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=98388EB0904054C8429B346AED60A424AF8435B777989C8896F717C07D094329)

#### lineTo

lineTo(x: number, y: number): void

Connects the current point to a specified point by a path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the target position. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when it is set to **null** or **undefined**, the current API does not take effect. From API version 18 onward, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y | number | Yes | Y coordinate of the target position. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when it is set to **null** or **undefined**, the current API does not take effect. From API version 18 onward, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct LineTo {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.beginPath()
          offContext.moveTo(10, 10)
          offContext.lineTo(280, 160)
          offContext.stroke()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/5ycG6ulhRj-DK5loE25-uQ/en-us_image_0000002800111446.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EC1C355C1B9065626B3B9225B3C81512FE74DF63779955514090FA908B8D9AC)

#### closePath

closePath(): void

Closes the current path to form a closed path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
// xxx.ets
@Entry
@Component
struct ClosePath {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
            let offContext = this.offCanvas.getContext("2d", this.settings)
            offContext.beginPath()
            offContext.moveTo(30, 30)
            offContext.lineTo(110, 30)
            offContext.lineTo(70, 90)
            offContext.closePath()
            offContext.stroke()
            let image = this.offCanvas.transferToImageBitmap()
            this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/RFNeZT6NTlqZEAoeKPiNYg/en-us_image_0000002828671285.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F18BDFF4E060BA42150D4EC80405B71F1ADC50E6403CDDE776D084E4DFC291C)

#### createPattern

createPattern(image: ImageBitmap, repetition: string | null): CanvasPattern | null

Creates a pattern for image filling based on a specified image and repetition mode.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| image | [ImageBitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagebitmap) | Yes | Image source object. For details, see **ImageBitmap**. An invalid value, such as **undefined** or **null**, is processed as an invalid value. |
| repetition | string \| **null** | Yes | Image repetition mode: 'repeat': repeats the image along both the x-axis and y-axis; 'repeat-x': repeats the image along the x-axis; 'repeat-y': repeats the image along the y-axis; 'no-repeat': does not repeat the image; 'clamp': uses the edge color for the part that exceeds the original boundary when drawing outside it; 'mirror': repeats and flips the image along both the x-axis and y-axis. An invalid value, such as **undefined** or **null**, is processed as an invalid value. |

**Return value**

| Type | Description |
| --- | --- |
| [CanvasPattern](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvaspattern) \| **null** | Pattern object created by specifying an image and repetition mode. |

**Example**

The resources used in this example are not located in the **src** > **main** > **resource** directory. Starting from DevEco Studio 6.0.0 Beta2, the resources that are located outside the **resources** directory are not packaged by default when a project or module is created. To package these resources, go to **buildOption** > **resOptions** > **copyCodeResource** in the module's **build-profile.json5** file, and set **enable** to **true**. For details, see the description of [copyCodeResource](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section754823013348) in **resOptions**.

```
// xxx.ets
@Entry
@Component
struct CreatePattern {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  // Replace "common/images/example.jpg" with the image resource file required by the developer.
  private img:ImageBitmap = new ImageBitmap("common/images/example.jpg");
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          let pattern = offContext.createPattern(this.img, 'repeat')
          offContext.fillStyle = pattern as CanvasPattern
          offContext.fillRect(0, 0, 200, 200)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/IPg94F21TaqU_mZxCL5yew/en-us_image_0000002828671273.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6520FC3A084E11B71B4F23E14C7D7BBFD67FEB39AD55937D1C134C2E1E5CEC0)

#### bezierCurveTo

bezierCurveTo(cp1x: number, cp1y: number, cp2x: number, cp2y: number, x: number, y: number): void

Creates a cubic Bezier curve path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cp1x | number | Yes | X-coordinate of the first Bezier parameter. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, this API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, this API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| cp1y | number | Yes | Y-coordinate of the first Bezier parameter. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, this API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, this API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| cp2x | number | Yes | X-coordinate of the second Bezier parameter. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, this API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, this API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| cp2y | number | Yes | Y-coordinate of the second Bezier parameter. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, this API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, this API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| x | number | Yes | X-coordinate of the end point of the path. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, this API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, this API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y | number | Yes | Y-coordinate of the end point of the path. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, this API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, this API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |

**Example**

```
// xxx.ets
import { Point } from '@kit.TestKit';

@Entry
@Component
struct BezierCurveTo {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  private start: Point = { x: 50, y: 50 };
  private end: Point = { x: 250, y: 100 };
  private cp1: Point = { x: 200, y: 30 };
  private cp2: Point = { x: 130, y: 80 };

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          // Cubic Bezier curve
          offContext.beginPath();
          offContext.moveTo(this.start.x, this.start.y);
          offContext.bezierCurveTo(this.cp1.x, this.cp1.y, this.cp2.x, this.cp2.y, this.end.x, this.end.y);
          offContext.stroke();

          // Start point and end point
          offContext.fillStyle = 'rgb(39,135,217)';
          offContext.beginPath();
          offContext.arc(this.start.x, this.start.y, 5, 0, 2 * Math.PI); // Start point
          offContext.arc(this.end.x, this.end.y, 5, 0, 2 * Math.PI); // End point
          offContext.fill();

          // Control points
          offContext.fillStyle = 'rgb(23,169,141)';
          offContext.beginPath();
          offContext.arc(this.cp1.x, this.cp1.y, 5, 0, 2 * Math.PI); // Control point 1.
          offContext.arc(this.cp2.x, this.cp2.y, 5, 0, 2 * Math.PI); // Control point 2.
          offContext.fill();
          let image = this.offCanvas.transferToImageBitmap();
          this.context.transferFromImageBitmap(image);
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/6R00ZcqyRneLikbBiQyO1Q/en-us_image_0000002800271384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=117D3FA4C3EB1938C2B8C1A265D70E1F20CD9DABD1653D4932FABE3CD74A4DE7)

#### quadraticCurveTo

quadraticCurveTo(cpx: number, cpy: number, x: number, y: number): void

Creates a quadratic Bezier curve path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cpx | number | Yes | X-coordinate of the Bezier parameter. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, the current API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| cpy | number | Yes | Y-coordinate of the Bezier parameter. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, the current API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| x | number | Yes | X-coordinate of the end point of the path. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, the current API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y | number | Yes | Y-coordinate of the end point of the path. Before API version 18, if **NaN** or **Infinity** is set, the entire path is not displayed; if **null** or **undefined** is set, the current API does not take effect. Since API version 18, if **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |

**Example**

```
// xxx.ets
import { Point } from '@kit.TestKit';

@Entry
@Component
struct QuadraticCurveTo {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  private start: Point = { x: 50, y: 20 };
  private end: Point = { x: 50, y: 100 };
  private cp: Point = { x: 230, y: 30 };

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings);
          // Quadratic Bezier curve
          offContext.beginPath();
          offContext.moveTo(this.start.x, this.start.y);
          offContext.quadraticCurveTo(this.cp.x, this.cp.y, this.end.x, this.end.y);
          offContext.stroke();

          // Start point and end point
          offContext.fillStyle = 'rgb(39,135,217)';
          offContext.beginPath();
          offContext.arc(this.start.x, this.start.y, 5, 0, 2 * Math.PI); // Start point
          offContext.arc(this.end.x, this.end.y, 5, 0, 2 * Math.PI); // End point
          offContext.fill();

          // Control point
          offContext.fillStyle = 'rgb(23,169,141)';
          offContext.beginPath();
          offContext.arc(this.cp.x, this.cp.y, 5, 0, 2 * Math.PI);
          offContext.fill();

          let image = this.offCanvas.transferToImageBitmap();
          this.context.transferFromImageBitmap(image);
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/GmsIU6iFTI-uWZ1Tui3apg/en-us_image_0000002800111448.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8A770C64A2589195FEE42C9089088F816B7031F2352B3411D59B11E61F3E90A)

#### arc

arc(x: number, y: number, radius: number, startAngle: number, endAngle: number, counterclockwise?: boolean): void

Draws an arc path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X-coordinate of the arc center. Before API version 18, if this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; if it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y | number | Yes | Y-coordinate of the arc center. Before API version 18, if this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; if it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| radius | number | Yes | Radius of the arc. Before API version 18, if this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; if it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| startAngle | number | Yes | Start angle of the arc. Before API version 18, if this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; if it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: radian |
| endAngle | number | Yes | End angle of the arc. Before API version 18, if this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; if it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: radian |
| counterclockwise | boolean | No | Whether to draw the arc counterclockwise. The value **true** means to draw the arc counterclockwise, and **false** means to draw the arc clockwise. Default value: **false**. If this parameter is set to **null** or **undefined**, the default value is used. |

**Example**

```
// xxx.ets
@Entry
@Component
struct Arc {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.beginPath()
          offContext.arc(100, 75, 50, 0, 6.28)
          offContext.stroke()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/VF2kZjGgS8OYrK5oEv1Ffw/en-us_image_0000002828551339.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F9FBBE3AE746ABF126D85305DBCD81128B86A8DDCCE83D52801C7E32A5578D4)

#### arcTo

arcTo(x1: number, y1: number, x2: number, y2: number, radius: number): void

Creates an arc path based on the given control points and arc radius.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x1 | number | Yes | X coordinate of the first control point. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when set to **null** or **undefined**, the current API does not take effect. From API version 18 onward, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y1 | number | Yes | Y coordinate of the first control point. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when set to **null** or **undefined**, the current API does not take effect. From API version 18 onward, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| x2 | number | Yes | X coordinate of the second control point. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when set to **null** or **undefined**, the current API does not take effect. From API version 18 onward, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y2 | number | Yes | Y coordinate of the second control point. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when set to **null** or **undefined**, the current API does not take effect. From API version 18 onward, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| radius | number | Yes | Radius of the arc. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when set to **null** or **undefined**, the current API does not take effect. From API version 18 onward, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct ArcTo {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)

          // Tangent line
          offContext.beginPath()
          offContext.strokeStyle = '#808080'
          offContext.lineWidth = 1.5;
          offContext.moveTo(360, 20);
          offContext.lineTo(360, 170);
          offContext.lineTo(110, 170);
          offContext.stroke();

          // Arc
          offContext.beginPath()
          offContext.strokeStyle = '#000000'
          offContext.lineWidth = 3;
          offContext.moveTo(360, 20)
          offContext.arcTo(360, 170, 110, 170, 150)
          offContext.stroke()

          // Start point
          offContext.beginPath();
          offContext.fillStyle = '#00ff00';
          offContext.arc(360, 20, 4, 0, 2 * Math.PI);
          offContext.fill();

          // Control point
          offContext.beginPath();
          offContext.fillStyle = '#ff0000';
          offContext.arc(360, 170, 4, 0, 2 * Math.PI);
          offContext.arc(110, 170, 4, 0, 2 * Math.PI);
          offContext.fill();

          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/oTmnfpU5SmqV-iI5p4thbw/en-us_image_0000002828671275.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=852D3A6D5DC38F547A26C1E5B97E8C79E3EB7448EE1ADBB62A2FACA3A5A03515)

In this example, the arc created by **arcTo()** is black, and the two tangents of the arc are gray. The control point is red, and the start point is green.

Imagine two tangents: one from the start point to the first control point, and the other from the first control point to the second control point. **arcTo()** creates an arc between these two tangents, and the arc is tangent to both.

#### ellipse

ellipse(x: number, y: number, radiusX: number, radiusY: number, rotation: number, startAngle: number, endAngle: number, counterclockwise?: boolean): void

Draws an ellipse in the specified rectangular area.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X-coordinate of the ellipse center. Before API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y | number | Yes | Y-coordinate of the ellipse center. Before API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| radiusX | number | Yes | Radius of the ellipse on the x-axis. Before API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| radiusY | number | Yes | Radius of the ellipse on the y-axis. Before API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| rotation | number | Yes | Rotation angle of the ellipse. Before API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Unit: radian. |
| startAngle | number | Yes | Start angle of the ellipse. Before API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Unit: radian. |
| endAngle | number | Yes | End angle of the ellipse. Before API version 18, when **NaN** or **Infinity** is set, the entire path is not displayed; when **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other path methods with valid parameters are drawn normally. Unit: radian. |
| counterclockwise | boolean | No | Whether to draw the ellipse in the counterclockwise direction. **true**: draws the ellipse in the counterclockwise direction. **false**: draws the ellipse in the clockwise direction. Default value: **false**. If **null** or **undefined** is set, the default value is used. |

**Example**

```
// xxx.ets
@Entry
@Component
struct CanvasExample {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.beginPath()
          offContext.ellipse(200, 200, 50, 100, Math.PI * 0.25, Math.PI * 0.5, Math.PI * 2, false)
          offContext.stroke()
          offContext.beginPath()
          offContext.ellipse(200, 300, 50, 100, Math.PI * 0.25, Math.PI * 0.5, Math.PI * 2, true)
          offContext.stroke()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/fQw2NHdYSDmh0QqCTwuroQ/en-us_image_0000002828551299.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CAE9E2A4FAEDC0D81114AFF65DFC6C533F2ABF1ECBB902BB4FF9D71B86F8547)

#### rect

rect(x: number, y: number, w: number, h: number): void

Creates a rectangle path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the upper left corner of the rectangle. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| y | number | Yes | Y coordinate of the upper left corner of the rectangle. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| w | number | Yes | Width of the rectangle. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |
| h | number | Yes | Height of the rectangle. Before API version 18, when this parameter is set to **NaN** or **Infinity**, the entire path is not displayed; when it is set to **null** or **undefined**, the current API does not take effect. Since API version 18, when this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, the current API does not take effect, and other path methods with valid parameters are drawn normally. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct CanvasExample {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.rect(20, 20, 100, 100) // Create a 100*100 rectangle at (20, 20)
          offContext.stroke()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/yt3p1fWmQRS0ZlyxYJyWaA/en-us_image_0000002800271386.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AE1CFA66B35729B078E166675F63DB7B65C832F6283FDFFBD92CE0F1E1E7125)

#### roundRect20+

roundRect(x: number, y: number, w: number, h: number, radii?: number | Array<number>): void

Creates a rounded rectangle path. This method does not directly draw the content. To draw a rounded rectangle on the canvas, use the **fill** or **stroke** method.

**Widget capability:** This API can be used in ArkTS widgets since API version 20.

**Atomic service API:** This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X-coordinate of the upper left corner of the rectangle. **null** is processed as **0**, and **undefined** is processed as an invalid value, in which case nothing is drawn. To draw a complete rectangle, the value range is [0, Canvas width). Default unit: vp |
| y | number | Yes | Y-coordinate of the upper left corner of the rectangle. **null** is processed as **0**, and **undefined** is processed as an invalid value, in which case nothing is drawn. To draw a complete rectangle, the value range is [0, Canvas height). Default unit: vp |
| w | number | Yes | Width of the rectangle. A negative value means drawing to the left. **null** is processed as **0**, and **undefined** is processed as an invalid value, in which case nothing is drawn. To draw a complete rectangle, the value range is [-x, Canvas width - x]. Default unit: vp |
| h | number | Yes | Height of the rectangle. A negative value means drawing upward. **null** is processed as **0**, and **undefined** is processed as an invalid value, in which case nothing is drawn. To draw a complete rectangle, the value range is [-y, Canvas height - y]. Default unit: vp |
| radii | number \| Array<number> | No | Number or a list of numbers for the arc radii of the rectangle corners. When the parameter type is number, the arc radius of all rectangle corners follows this number. When the parameter type is **Array<number>**, the number of elements ranges from 1 to 4, processed as follows: 1. [arc radius of all rectangle corners] 2. [arc radius of the upper left and lower right corners, arc radius of the upper right and lower left corners] 3. [arc radius of the upper left corner, arc radius of the upper right and lower left corners, arc radius of the lower right corner] 4. [arc radius of the upper left corner, arc radius of the upper right corner, arc radius of the lower right corner, arc radius of the lower left corner] An exception is thrown if **radii** contains a negative value or the number of elements in the list is not within [1, 4]. Error code: 103701. Default value: **0**. **null** and **undefined** are processed as the default value. If the arc radius exceeds the width or height of the rectangle, it is scaled down proportionally to the length of the width or height. Default unit: vp |

**Error codes**

For details about the error codes, see [Canvas Component Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-canvas).

| ID | Error Message | Possible Cause |
| --- | --- | --- |
| 103701 | Parameter error. | 1. The param radii is a list that has zero or more than four elements; 2. The param radii contains negative value. |

**Example**

This example shows how to draw the following rounded rectangles.

1. Create a rounded rectangle with the start point (10 vp, 10 vp), width and height of 100 vp, and arc radius of 10 vp for the four rectangle corners, and fill the rounded rectangle.
2. Create a rounded rectangle with the start point (120 vp, 10 vp), width and height of 100 vp, and arc radius of 10 vp for the four rectangle corners, and fill the rounded rectangle.
3. Create a rounded rectangle with the start point (10 vp, 120 vp), width and height of 100 vp, and the radius of the upper-left and lower-right rounded corners of 10 vp, and the radius of the upper-right and lower-left rounded corners of 20 vp. The rounded rectangle is outlined.
4. Create a rounded rectangle with the start point (120 vp, 120 vp), width and height of 100 vp, and the radius of the upper-left rounded corner of 10 vp, the radius of the upper-right and lower-left rounded corners of 20 vp, and the radius of the lower-right rounded corner of 30 vp. The rounded rectangle is outlined.
5. Create a rounded rectangle with the start point (10 vp, 230 vp), width and height of 100 vp, and the radius of the upper-left rounded corner of 10 vp, the radius of the upper-right rounded corner of 20 vp, the radius of the lower-right rounded corner of 30 vp, and the radius of the lower-left rounded corner of 40 vp. The rounded rectangle is outlined.
6. Create a rounded rectangle with the start point (220 vp, 330 vp), width and height of -100 vp, and the radius of the upper-left rounded corner of 10 vp, the radius of the upper-right rounded corner of 20 vp, the radius of the lower-right rounded corner of 30 vp, and the radius of the lower-left rounded corner of 40 vp. The rounded rectangle is outlined.

```
// xxx.ets
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct CanvasExample {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#D5D5D5')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          try {
            offContext.fillStyle = '#707070'
            offContext.beginPath()
            // Create a rounded rectangle with (10 vp, 10 vp) as the starting point, a width and height of 100 vp, and a corner radius of 10 vp for all four corners.
            offContext.roundRect(10, 10, 100, 100, 10)
            // Create a rounded rectangle with (120 vp, 10 vp) as the starting point, a width and height of 100 vp, and a corner radius of 10 vp for all four corners.
            offContext.roundRect(120, 10, 100, 100, [10])
            offContext.fill()
            offContext.beginPath()
            // Create a rounded rectangle with (10 vp, 120 vp) as the starting point, a width and height of 100 vp, a top-left and bottom-right corner radius of 10 vp, and a top-right and bottom-left corner radius of 20 vp.
            offContext.roundRect(10, 120, 100, 100, [10, 20])
            // Create a rounded rectangle with (120 vp, 120 vp) as the starting point, a width and height of 100 vp, a top-left corner radius of 10 vp, a top-right and bottom-left corner radius of 20 vp, and a bottom-right corner radius of 30 vp.
            offContext.roundRect(120, 120, 100, 100, [10, 20, 30])
            // Create a rounded rectangle with (10 vp, 230 vp) as the starting point, width and height of 100 vp, top-left corner radius of 10 vp, top-right corner radius of 20 vp, bottom-right corner radius of 30 vp, and bottom-left corner radius of 40vp.
            offContext.roundRect(10, 230, 100, 100, [10, 20, 30, 40])
            // Create a rounded rectangle with (220 vp, 330 vp) as the starting point, width and height of -100 vp, top-left corner radius of 10 vp, top-right corner radius of 20 vp, bottom-right corner radius of 30 vp, and bottom-left corner radius of 40vp.
            offContext.roundRect(220, 330, -100, -100, [10, 20, 30, 40])
            offContext.stroke()
          } catch (error) {
            let e: BusinessError = error as BusinessError;
            console.error(`Failed to create roundRect. Code: ${e.code}, message: ${e.message}`);
          }
          // Create an ImageBitmap object from the most recently drawn image on the offscreen canvas.
          let image = this.offCanvas.transferToImageBitmap()
          // Display the created ImageBitmap object on the Canvas.
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/B9PoHvSyS1KGcMOvo5_ERQ/en-us_image_0000002800271346.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B7756670F870B7B049D9529CFEE9E0D872F0CBAE89E2F33F304EF612AE9A891)

#### fill

fill(fillRule?: CanvasFillRule): void

Fills the current path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fillRule | [CanvasFillRule](#canvasfillrule) | No | Rule for filling the object. The options are "nonzero" and "evenodd". Abnormal values **undefined** or **null** are processed as the default value. Default value: "nonzero" |

```
// xxx.ets
@Entry
@Component
struct Fill {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.fillStyle = '#000000'
          offContext.rect(20, 20, 100, 100) // Create a 100*100 rectangle at (20, 20)
          offContext.fill()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/IJoX5M6WRsyl1rOcuZz6Aw/en-us_image_0000002800111450.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DB0B11ED8CC5C8FCFAD7033483236AC60D2F61B5F39339E72FB863BC927BF72)

#### fill

fill(path: Path2D, fillRule?: CanvasFillRule): void

Fills the specified path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | [Path2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-path2d) | Yes | Path2D fill path. Anomalous values **undefined** or **null** are treated as invalid. |
| fillRule | [CanvasFillRule](#canvasfillrule) | No | Rule for filling the object. Optional values: "nonzero" and "evenodd". Anomalous values **undefined** or **null** are treated as the default. Default value: "nonzero" |

**Example**

```
// xxx.ets
@Entry
@Component
struct Fill {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          let region = new Path2D()
          region.moveTo(30, 90)
          region.lineTo(110, 20)
          region.lineTo(240, 130)
          region.lineTo(60, 130)
          region.lineTo(190, 20)
          region.lineTo(270, 90)
          region.closePath()
          // Fill path
          offContext.fillStyle = '#00ff00'
          offContext.fill(region, "evenodd")
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/cJCyBif-SPu97SzCM3XQIQ/en-us_image_0000002828671291.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9FF94422FBE02A242B8218C0D7F3257D9FFE82499B1B327C2B044F9173D0404)

#### clip

clip(fillRule?: CanvasFillRule): void

Sets the current path as the clipping path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fillRule | [CanvasFillRule](#canvasfillrule) | No | Rule for the object to be clipped. Optional values: "nonzero", "evenodd". Abnormal values **undefined** or **null** are processed as the default value. Default value: "nonzero" |

**Example**

```
// xxx.ets
@Entry
@Component
struct Clip {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.rect(0, 0, 100, 200)
          offContext.stroke()
          offContext.clip()
          offContext.fillStyle = "rgb(255,0,0)"
          offContext.fillRect(0, 0, 200, 200)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/iWGsoebHQBGNeZmikRJRog/en-us_image_0000002828671237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE7F57714E961695B169825355024BF12A8D2926EAD81C737075A48AEC306DA3)

#### clip

clip(path: Path2D, fillRule?: CanvasFillRule): void

Sets the specified path as the clipping path.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | [Path2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-path2d) | Yes | Path2D clipping path. Abnormal values such as **undefined** or **null** are treated as invalid values. |
| fillRule | [CanvasFillRule](#canvasfillrule) | No | Rule for clipping objects. Optional values: "nonzero" and "evenodd". Abnormal values such as **undefined** or **null** are processed based on the default value. Default value: "nonzero" |

**Example**

```
// xxx.ets
@Entry
@Component
struct Clip {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          let region = new Path2D()
          region.moveTo(30, 90)
          region.lineTo(110, 20)
          region.lineTo(240, 130)
          region.lineTo(60, 130)
          region.lineTo(190, 20)
          region.lineTo(270, 90)
          region.closePath()
          offContext.clip(region,"evenodd")
          offContext.fillStyle = "rgb(0,255,0)"
          offContext.fillRect(0, 0, 600, 600)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/WHIDPUJ2S-ayw7gpDKRjPA/en-us_image_0000002800271402.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=06B7F033AD596A814165DBF83C8B52AED171C705CBDCEDE7559FD105925BD376)

#### reset12+

reset(): void

Resets the **OffscreenCanvasRenderingContext2D** to its default state, clearing the back buffer, drawing state stack, drawing path, and styles.

**Atomic service API:** This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
// xxx.ets
@Entry
@Component
struct Reset {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.fillStyle = '#0000ff'
          offContext.fillRect(20, 20, 150, 100)
          offContext.reset()
          offContext.fillRect(20, 150, 150, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/nyUmpqaRRSu-Mh4zqJA-ew/en-us_image_0000002800111412.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=768979392F374CD3D31C28EED439E98ADDFDA542935C210D4888B53B683EA1D8)

#### saveLayer12+

saveLayer(): void

Creates a layer.

**Atomic service API:** This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
// xxx.ets
@Entry
@Component
struct saveLayer {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.fillStyle = "#0000ff"
          offContext.fillRect(50, 100, 300, 100)
          offContext.fillStyle = "#00ffff"
          offContext.fillRect(50, 150, 300, 100)
          offContext.globalCompositeOperation = 'destination-over'
          offContext.saveLayer()
          offContext.globalCompositeOperation = 'source-over'
          offContext.fillStyle = "#ff0000"
          offContext.fillRect(100, 50, 100, 300)
          offContext.fillStyle = "#00ff00"
          offContext.fillRect(150, 50, 100, 300)
          offContext.restoreLayer()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/zdFdGDXnTmKO_0JKsA8nKA/en-us_image_0000002828551303.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EBF90464FD2DB72D8F15142CE7AF8A41A6EBBAB37E4F29FF689C49D929789FA)

#### restoreLayer12+

restoreLayer(): void

Restores the image transform and clipping state to the state before **saveLayer**, and draws the layer on the canvas. The example for **restoreLayer** is the same as that for **saveLayer**.

**Atomic service API:** This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

#### resetTransform

resetTransform(): void

Resets the current matrix to the identity matrix.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
// xxx.ets
@Entry
@Component
struct ResetTransform {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.setTransform(1,0.5, -0.5, 1, 10, 10)
          offContext.fillStyle = 'rgb(0,0,255)'
          offContext.fillRect(0, 0, 100, 100)
          offContext.resetTransform()
          offContext.fillStyle = 'rgb(255,0,0)'
          offContext.fillRect(0, 0, 100, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/7qQhRawARsqATMeuupfuSg/en-us_image_0000002828671239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=202C22C184796CA0E9DE2B382194F66BC762F245B4704FA0128578994E1B83A9)

#### rotate

rotate(angle: number): void

Rotates the current coordinate axes clockwise.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| angle | number | Yes | Radian value for clockwise rotation. You can convert an angle to a radian value using degree × Math.PI/180. Before API version 18, when **NaN** or **Infinity** is set, drawing methods executed after this method cannot draw; when **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, when **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other drawing methods with valid parameters draw normally. Unit: radian |

**Example**

```
// xxx.ets
@Entry
@Component
struct Rotate {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.rotate(45 * Math.PI / 180)
          offContext.fillRect(70, 20, 50, 50)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/-x9DfUljRpiu0iPtWT4Fbw/en-us_image_0000002828671277.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBBD9DB12532CEB06F37A56167B8725F4934F1B7F8EC7B6D479844A8B233EB0C)

#### scale

scale(x: number, y: number): void

Sets the scaling transformation property of the canvas. Subsequent drawing operations are scaled according to the scaling ratio.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | Horizontal scale factor. Before API version 18, if **NaN** or **Infinity** is set, drawing methods executed after this method cannot draw; if **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, if **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other drawing methods with valid parameters draw normally. |
| y | number | Yes | Vertical scale factor. Before API version 18, if **NaN** or **Infinity** is set, drawing methods executed after this method cannot draw; if **null** or **undefined** is set, the current API does not take effect. From API version 18 onward, if **NaN**, **Infinity**, **null**, or **undefined** is set, the current API does not take effect, and other drawing methods with valid parameters draw normally. |

**Example**

```
// xxx.ets
@Entry
@Component
struct Scale {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.lineWidth = 3
          offContext.strokeRect(30, 30, 50, 50)
          offContext.scale(2, 2) // Scale to 200%
          offContext.strokeRect(30, 30, 50, 50)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/FsIh-vdJQhCZzF-6br6-Xw/en-us_image_0000002800111414.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E558D5EF3144C051A33BFCF4D74D9E6E8852ADC1A18FC6218542537C6CAD283)

#### transform

transform(a: number, b: number, c: number, d: number, e: number, f: number): void

Corresponds to a transformation matrix. When you want to transform a shape, simply set the corresponding parameters of this transformation matrix, multiply the coordinates of each vertex of the shape by this matrix, and you can obtain the new vertex coordinates. Matrix transformation effects can be superimposed.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

The transformed coordinates of each point in the figure can be calculated using the following coordinate calculation formulas.

The transformed coordinates are calculated as follows (where x and y are the coordinates before transformation, and x' and y' are the coordinates after transformation):

- x' = a × x + c × y + e
- y' = b × x + d × y + f

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| a | number | Yes | **scaleX**: specifies the horizontal scaling value. Negative numbers are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. |
| b | number | Yes | **skewY**: specifies the vertical skew value. Negative numbers are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. |
| c | number | Yes | **skewX**: specifies the horizontal skew value. Negative numbers are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. |
| d | number | Yes | **scaleY**: specifies the vertical scaling value. Negative numbers are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. |
| e | number | Yes | **translateX**: specifies the horizontal translation value. Negative numbers are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. Default unit: vp |
| f | number | Yes | **translateY**: specifies the vertical translation value. Negative numbers are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct Transform {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.fillStyle = 'rgb(112,112,112)'
          offContext.fillRect(0, 0, 100, 100)
          offContext.transform(1, 0.5, -0.5, 1, 10, 10)
          offContext.fillStyle = 'rgb(0,74,175)'
          offContext.fillRect(0, 0, 100, 100)
          offContext.transform(1, 0.5, -0.5, 1, 10, 10)
          offContext.fillStyle = 'rgb(39,135,217)'
          offContext.fillRect(0, 0, 100, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/CFjxufVbQQKGq2ezrBOGUg/en-us_image_0000002828551305.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBDAB3513843A97B45C7DF11BB1AB4F776A94B8077278CE04C8D17B4C474491C)

#### setTransform

setTransform(a: number, b: number, c: number, d: number, e: number, f: number): void

The **setTransform** method uses the same parameters as the **transform()** method, but the **setTransform()** method resets the existing transformation matrix and creates a new one.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

The transformed coordinates of each point in the graphic can be calculated using the following formulas.

The transformed coordinates are calculated as follows (where x and y are the original coordinates, and x' and y' are the transformed coordinates):

- x' = a × x + c × y + e
- y' = b × x + d × y + f

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| a | number | Yes | **scaleX**: specifies the horizontal scale. Negative values are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. |
| b | number | Yes | **skewY**: specifies the vertical skew. Negative values are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. |
| c | number | Yes | **skewX**: specifies the horizontal skew. Negative values are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. |
| d | number | Yes | **scaleY**: specifies the vertical scale. Negative values are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. |
| e | number | Yes | **translateX**: specifies the horizontal translation. Negative values are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. Default unit: vp |
| f | number | Yes | **translateY**: specifies the vertical translation. Negative values are supported. Before API version 18, if this parameter is set to **NaN** or **Infinity**, drawing methods executed after this method cannot draw. If it is set to **null** or **undefined**, this API does not take effect. From API version 18 onward, if this parameter is set to **NaN**, **Infinity**, **null**, or **undefined**, this API does not take effect, and other drawing methods with valid parameters can draw normally. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct SetTransform {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.fillStyle = 'rgb(255,0,0)'
          offContext.fillRect(0, 0, 100, 100)
          offContext.setTransform(1,0.5, -0.5, 1, 10, 10)
          offContext.fillStyle = 'rgb(0,0,255)'
          offContext.fillRect(0, 0, 100, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/lryi3e83SHeZc2SmexUBag/en-us_image_0000002800271388.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=E654B558572195DCC96BBF2FA1B1066A9711E2A3C18AC22E6E3630516B5A513C)

#### setTransform

setTransform(transform?: Matrix2D): void

Resets the existing transform matrix and creates a new one with the **Matrix2D** object as a template.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| transform | [Matrix2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-matrix2d) | No | Transformation matrix. Exception values **undefined** and **null** are treated as invalid values. Default value: **null** |

**Example**

```
// xxx.ets
 @Entry
 @Component
 struct TransFormDemo {
   private settings: RenderingContextSettings = new RenderingContextSettings(true);
   private context1: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
   private offcontext1: OffscreenCanvasRenderingContext2D = new OffscreenCanvasRenderingContext2D(600, 200, this.settings);
   private context2: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
   private offcontext2: OffscreenCanvasRenderingContext2D = new OffscreenCanvasRenderingContext2D(600, 200, this.settings);

   build() {
     Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
       Text('context1');
       Canvas(this.context1)
         .width('230vp')
         .height('160vp')
         .backgroundColor('#ffff00')
         .onReady(() => {
           this.offcontext1.fillRect(100, 20, 50, 50);
           this.offcontext1.setTransform(1, 0.5, -0.5, 1, 10, 10);
           this.offcontext1.fillRect(100, 20, 50, 50);
           let image = this.offcontext1.transferToImageBitmap();
           this.context1.transferFromImageBitmap(image);
         })
       Text('context2');
       Canvas(this.context2)
         .width('230vp')
         .height('160vp')
         .backgroundColor('#0ffff0')
         .onReady(() => {
           this.offcontext2.fillRect(100, 20, 50, 50);
           let storedTransform = this.offcontext1.getTransform();
           this.offcontext2.setTransform(storedTransform);
           this.offcontext2.fillRect(100, 20, 50, 50);
           let image = this.offcontext2.transferToImageBitmap();
           this.context2.transferFromImageBitmap(image);
         })
     }
     .width('100%')
     .height('100%')
   }
 }
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/37IRMHV-Q_KtCatQyAOgEA/en-us_image_0000002800111452.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=07EF40AD4BB7A5A10FF773B2A49F7AF1478EC8190743950853381DECC9F45C32)

#### getTransform

getTransform(): Matrix2D

Obtains the transform matrix currently applied to the context.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [Matrix2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-matrix2d) | The transformation matrix currently applied to the context. |

**Example**

```
// xxx.ets
@Entry
@Component
struct TransFormDemo {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context1: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offcontext1: OffscreenCanvasRenderingContext2D =
    new OffscreenCanvasRenderingContext2D(600, 100, this.settings);
  private context2: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offcontext2: OffscreenCanvasRenderingContext2D =
    new OffscreenCanvasRenderingContext2D(600, 100, this.settings);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Text('context1');
      Canvas(this.context1)
        .width('230vp')
        .height('120vp')
        .backgroundColor('#ffff00')
        .onReady(() => {
          this.offcontext1.fillRect(50, 50, 50, 50);
          this.offcontext1.setTransform(1.2, Math.PI / 8, Math.PI / 6, 0.5, 30, -25);
          this.offcontext1.fillRect(50, 50, 50, 50);
          let image = this.offcontext1.transferToImageBitmap();
          this.context1.transferFromImageBitmap(image);
        })
      Text('context2');
      Canvas(this.context2)
        .width('230vp')
        .height('120vp')
        .backgroundColor('#0ffff0')
        .onReady(() => {
          this.offcontext2.fillRect(50, 50, 50, 50);
          let storedTransform = this.offcontext1.getTransform();
          console.info(`Matrix [scaleX = ${storedTransform.scaleX}, scaleY = ${storedTransform.scaleY}, rotateX = ${storedTransform.rotateX}, rotateY = ${storedTransform.rotateY}, translateX = ${storedTransform.translateX}, translateY = ${storedTransform.translateY}]`)
          this.offcontext2.setTransform(storedTransform);
          this.offcontext2.fillRect(50, 50, 50, 50);
          let image = this.offcontext2.transferToImageBitmap();
          this.context2.transferFromImageBitmap(image);
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/8mdvqeUEQd2lL9CFizWyNg/en-us_image_0000002800111416.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=19CDB85D5BB4FB32F1502CB57A50107B3C213CBA4DE1B9DEC11F94B5AF16E1B7)

#### translate

translate(x: number, y: number): void

Moves the origin of the current coordinate system.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | Horizontal translation amount. Before API version 18, if **NaN** or **Infinity** is set, drawing methods executed after this method cannot draw; if **null** or **undefined** is set, this API does not take effect. From API version 18 onward, if **NaN**, **Infinity**, **null**, or **undefined** is set, this API does not take effect, and other drawing methods with valid parameters draw normally. Default unit: vp |
| y | number | Yes | Vertical translation amount. Before API version 18, if **NaN** or **Infinity** is set, drawing methods executed after this method cannot draw; if **null** or **undefined** is set, this API does not take effect. From API version 18 onward, if **NaN**, **Infinity**, **null**, or **undefined** is set, this API does not take effect, and other drawing methods with valid parameters draw normally. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct Translate {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.fillRect(10, 10, 50, 50)
          offContext.translate(70, 70)
          offContext.fillRect(10, 10, 50, 50)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/YySqnJi5R22c-15K5GLBrQ/en-us_image_0000002828551343.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=630A2EECBFA02D1CB14A4255468BD95BE854A42B72BE67B5C02E56A4E3316479)

#### drawImage

drawImage(image: ImageBitmap | PixelMap, dx: number, dy: number): void

Draws an image.

**Widget capability:** This API can be used in ArkTS widgets since API version 9. PixelMap objects are not supported in widgets.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| image | [ImageBitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagebitmap) \| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Image resource. For details, see **ImageBitmap** or **PixelMap**. Anomalous values such as **undefined** or **null** are treated as invalid and no drawing is performed. |
| dx | number | Yes | X-coordinate of the upper left corner of the drawing area. Anomalous values such as **undefined** or **null** are treated as 0, and **NaN** and **Infinity** are treated as invalid, in which case no drawing is performed. Default unit: vp |
| dy | number | Yes | Y-coordinate of the upper left corner of the drawing area. Anomalous values such as **undefined** or **null** are treated as 0, and **NaN** and **Infinity** are treated as invalid, in which case no drawing is performed. Default unit: vp |

**Example**

The resources used in this example are not located in the **src** > **main** > **resource** directory. Starting from DevEco Studio 6.0.0 Beta2, the resources that are located outside the **resources** directory are not packaged by default when a project or module is created. To package these resources, go to **buildOption** > **resOptions** > **copyCodeResource** in the module's **build-profile.json5** file, and set **enable** to **true**. For details, see the description of [copyCodeResource](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section754823013348) in **resOptions**.

```
// xxx.ets
@Entry
@Component
struct DrawImage {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  // Replace "common/images/example.jpg" with the image resource file required by the developer.
  private img: ImageBitmap = new ImageBitmap("common/images/example.jpg");
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#D5D5D5')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.drawImage(this.img, 0, 0)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/bbxSrqbrRwWkneQlodEoGw/en-us_image_0000002828671279.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF450DE98FC9377458ABC3C33C717196C4367B07E30BED6AEBB3029FE78515A8)

#### drawImage

drawImage(image: ImageBitmap | PixelMap, dx: number, dy: number, dw: number, dh: number): void

Draws the image by stretching or compressing it.

**Widget capability:** This API can be used in ArkTS widgets since API version 9. PixelMap objects are not supported in widgets.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| image | [ImageBitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagebitmap) \| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Image resource. For details, see **ImageBitmap** or **PixelMap**. Abnormal values **undefined** or **null** are treated as invalid and not drawn. |
| dx | number | Yes | X-axis position of the upper left corner of the drawing area. Abnormal values **undefined** or **null** are treated as **0**. **NaN** and **Infinity** are treated as invalid and not drawn. Default unit: vp |
| dy | number | Yes | Y-axis position of the upper left corner of the drawing area. Abnormal values **undefined** or **null** are treated as **0**. **NaN** and **Infinity** are treated as invalid and not drawn. Default unit: vp |
| dw | number | Yes | Width of the drawing area. Negative values and abnormal values **undefined** or **null** are treated as **0**. **NaN** and **Infinity** are treated as invalid and not drawn. Default unit: vp |
| dh | number | Yes | Height of the drawing area. Negative values and abnormal values **undefined** or **null** are treated as **0**. **NaN** and **Infinity** are treated as invalid and not drawn. Default unit: vp |

**Example**

The resources used in this example are not located in the **src** > **main** > **resource** directory. Starting from DevEco Studio 6.0.0 Beta2, the resources that are located outside the **resources** directory are not packaged by default when a project or module is created. To package these resources, go to **buildOption** > **resOptions** > **copyCodeResource** in the module's **build-profile.json5** file, and set **enable** to **true**. For details, see the description of [copyCodeResource](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section754823013348) in **resOptions**.

```
// xxx.ets
@Entry
@Component
struct DrawImage {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  // Replace "common/images/example.jpg" with the image resource file required by the developer.
  private img: ImageBitmap = new ImageBitmap("common/images/example.jpg");
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#D5D5D5')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.drawImage(this.img, 0, 0, 300, 300)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/dl03wAFeRGSihqvDCkAKrw/en-us_image_0000002800271390.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBDB376093A52B5AFFB12BFEA976C8F448A7452920325AB44141C0D709004D17)

#### drawImage

drawImage(image: ImageBitmap | PixelMap, sx: number, sy: number, sw: number, sh: number, dx: number, dy: number, dw: number, dh: number): void

Draws the image after cropping, stretching, or compressing it.

**Widget capability:** This API can be used in ArkTS widgets since API version 9. **PixelMap** objects are not supported in widgets.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| image | [ImageBitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagebitmap) \| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Image resource. For details, see **ImageBitmap** or **PixelMap**. Abnormal values **undefined** or **null** are treated as invalid and no drawing is performed. |
| sx | number | Yes | X-coordinate relative to the upper-left corner of the source image when cropping. Abnormal values **undefined** or **null** are treated as 0; **NaN** and **Infinity** are treated as invalid and no drawing is performed. When image is of the ImageBitmap type, default unit: vp. When image is of the PixelMap type, before API version 18, default unit: px; from API version 18 onward, default unit: vp. |
| sy | number | Yes | Y-coordinate relative to the upper-left corner of the source image when cropping. Abnormal values **undefined** or **null** are treated as 0; **NaN** and **Infinity** are treated as invalid and no drawing is performed. When image is of the ImageBitmap type, default unit: vp. When image is of the PixelMap type, before API version 18, default unit: px; from API version 18 onward, default unit: vp. |
| sw | number | Yes | Width to crop from the source image. Negative values and abnormal values **undefined** or **null** are treated as 0; **NaN** and **Infinity** are treated as invalid and no drawing is performed. When image is of the ImageBitmap type, default unit: vp. When image is of the PixelMap type, before API version 18, default unit: px; from API version 18 onward, default unit: vp. |
| sh | number | Yes | Height to crop from the source image. Negative values and abnormal values **undefined** or **null** are treated as 0; **NaN** and **Infinity** are treated as invalid and no drawing is performed. When image is of the ImageBitmap type, default unit: vp. When image is of the PixelMap type, before API version 18, default unit: px; from API version 18 onward, default unit: vp. |
| dx | number | Yes | X-coordinate of the upper-left corner of the drawing area. Abnormal values **undefined** or **null** are treated as 0; **NaN** and **Infinity** are treated as invalid and no drawing is performed. Default unit: vp. |
| dy | number | Yes | Y-coordinate of the upper-left corner of the drawing area. Abnormal values **undefined** or **null** are treated as 0; **NaN** and **Infinity** are treated as invalid and no drawing is performed. Default unit: vp. |
| dw | number | Yes | Width of the drawing area. Negative values and abnormal values **undefined** or **null** are treated as 0; **NaN** and **Infinity** are treated as invalid and no drawing is performed. Default unit: vp. |
| dh | number | Yes | Height of the drawing area. Negative values and abnormal values **undefined** or **null** are treated as 0; **NaN** and **Infinity** are treated as invalid and no drawing is performed. Default unit: vp. |

**Example**

The resources used in this example are not located in the **src** > **main** > **resource** directory. Starting from DevEco Studio 6.0.0 Beta2, the resources that are located outside the **resources** directory are not packaged by default when a project or module is created. To package these resources, go to **buildOption** > **resOptions** > **copyCodeResource** in the module's **build-profile.json5** file, and set **enable** to **true**. For details, see the description of [copyCodeResource](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section754823013348) in **resOptions**.

```
// xxx.ets
@Entry
@Component
struct DrawImage {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  // Replace "common/images/example.jpg" with the image resource file required by the developer.
  private img: ImageBitmap = new ImageBitmap("common/images/example.jpg");
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#D5D5D5')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.drawImage(this.img, 0, 0, 500, 500, 0, 0, 400, 300)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/TxWknACRTuG5MpCq9H2F0A/en-us_image_0000002800111454.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=D596C9768DE5DA0D64021DEBF8F053812D894C9126C7E9275A7B6548C3C0479B)

#### createImageData

createImageData(sw: number, sh: number): ImageData

Creates a new **ImageData** object with the specified width and height based on the current **ImageData** object. For details, see [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata). This API involves memory copy and is time-consuming. Avoid frequent use. The example for **createImageData** is the same as that for **putImageData**.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sw | number | Yes | Width of the **ImageData**. The abnormal values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| sh | number | Yes | Height of the **ImageData**. The abnormal values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |

**Return value**

| Type | Description |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) | New **ImageData** object. |

#### createImageData

createImageData(imageData: ImageData): ImageData

Creates a new **ImageData** object based on an existing **ImageData** object (without copying the image data). See [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata). This API involves memory copy and is time-consuming. Avoid frequent use. For the **createImageData** example, see **putImageData**.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) | Yes | **ImageData** object to be copied. The abnormal values **undefined** and **null** are processed as an **ImageData** object with width and height being 0. |

**Return value**

| Type | Description |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) | New ImageData object. |

#### getPixelMap

getPixelMap(sx: number, sy: number, sw: number, sh: number): PixelMap

Creates a [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) object from the pixels in the specified area of the current canvas. This API involves memory copy and is time-consuming. Avoid frequent use.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sx | number | Yes | X coordinate of the upper left corner of the area to output. The abnormal values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| sy | number | Yes | Y coordinate of the upper left corner of the area to output. The abnormal values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| sw | number | Yes | Width of the area to output. The abnormal values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| sh | number | Yes | Height of the area to output. The abnormal values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |

**Return value**

| Type | Description |
| --- | --- |
| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | New **PixelMap** object. |

**Example**

- The DevEco Studio previewer does not support displaying content drawn using **setPixelMap**.
- The resources in this example are not located in the **src > main > resource** directory. Starting from DevEco Studio 6.0.0 Beta2, when creating a new project or module, the default module does not package resources outside the resources directory. You need to enable the related switch: set **buildOption > resOptions > copyCodeResource > enable** to **true** in the module's **build-profile.json5**. For details, see [copyCodeResource](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section754823013348) in **resOptions**.

```
// xxx.ets
@Entry
@Component
struct GetPixelMap {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  // "common/images/example.jpg" needs to be replaced with the image resource file required by the developer.
  private img: ImageBitmap = new ImageBitmap("common/images/example.jpg");
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.drawImage(this.img, 100, 100, 130, 130)
          let pixelmap = offContext.getPixelMap(150, 150, 130, 130)
          offContext.setPixelMap(pixelmap)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/lbngVkqBTK6ThDlGPy7PiQ/en-us_image_0000002800111468.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=7622BBB26D42EF3D2CD46D6CEFACDFF040C6E525869999610FD3593622AB3A4A)

#### setPixelMap

setPixelMap(value?: PixelMap): void

Draws the currently passed-in [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) object on the canvas. For the **setPixelMap** example, see **getPixelMap**.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | **PixelMap** object that contains pixel values. Abnormal values **undefined** and **null** are treated as invalid values and will not be drawn. Default value: **null** |

#### getImageData

getImageData(sx: number, sy: number, sw: number, sh: number): ImageData

Creates an [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) object from the pixels in the specified area of the current canvas. This API involves memory copy and is time-consuming. Avoid frequent use.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sx | number | Yes | X coordinate of the upper left corner of the output area. Abnormal values **undefined**, **null**, **NaN**, and **Infinity** are processed as 0. Default unit: vp |
| sy | number | Yes | Y coordinate of the upper left corner of the output area. Abnormal values **undefined**, **null**, **NaN**, and **Infinity** are processed as 0. Default unit: vp |
| sw | number | Yes | Width of the output area. Abnormal values **undefined**, **null**, **NaN**, and **Infinity** are processed as 0. Default unit: vp |
| sh | number | Yes | Height of the output area. Abnormal values **undefined**, **null**, **NaN**, and **Infinity** are processed as 0. Default unit: vp |

**Return value**

| Type | Description |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) | New **ImageData** object. |

**Example**

The resources used in this example are not located in the **src** > **main** > **resource** directory. Starting from DevEco Studio 6.0.0 Beta2, the resources that are located outside the **resources** directory are not packaged by default when a project or module is created. To package these resources, go to **buildOption** > **resOptions** > **copyCodeResource** in the module's **build-profile.json5** file, and set **enable** to **true**. For details, see the description of [copyCodeResource](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section754823013348) in **resOptions**.

```
// xxx.ets
@Entry
@Component
struct GetImageData {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  // Replace "/common/images/1234.png" with the image resource file required by the developer.
  private img:ImageBitmap = new ImageBitmap("/common/images/1234.png");

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.drawImage(this.img, 0, 0, 130, 130)
          let imageData = offContext.getImageData(50,50,130,130)
          offContext.putImageData(imageData, 150, 150)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/cZJesqCbTUuSY5wgE9EHQw/en-us_image_0000002828671245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=4051367F09A7A81C04F135A5DD8BE7721E2D7A38828AE5B857C9EB670FE60240)

#### putImageData

putImageData(imageData: ImageData, dx: number | string, dy: number | string): void

Fills a new rectangular area with [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) data.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) | Yes | **ImageData** object that contains pixel values. Abnormal values **undefined** or **null** are treated as invalid values, and no drawing is performed. |
| dx | number \| string10+ | Yes | Offset of the fill area on the x-axis. Abnormal values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| dy | number \| string10+ | Yes | Offset of the fill area on the y-axis. Abnormal values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct PutImageData {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          let imageDataNum = offContext.createImageData(100, 100)
          let imageData = offContext.createImageData(imageDataNum)
          for (let i = 0; i < imageData.data.length; i += 4) {
            imageData.data[i + 0] = 112
            imageData.data[i + 1] = 112
            imageData.data[i + 2] = 112
            imageData.data[i + 3] = 255
          }
          offContext.putImageData(imageData, 10, 10)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/IikDOF0DQt-NsyFrqzNygQ/en-us_image_0000002828671281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=EACF46B9E97D77CC1A211F0D2DC4A4FB43839F39E2E25A479654B6D9ACE1B448)

#### putImageData

putImageData(imageData: ImageData, dx: number | string, dy: number | string, dirtyX: number | string, dirtyY: number | string, dirtyWidth: number | string, dirtyHeight: number | string): void

Uses [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) data to clip and fill a new rectangular area.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagedata) | Yes | **ImageData** object containing pixel values. Invalid values **undefined** and **null** are treated as invalid and no drawing is performed. |
| dx | number \| string10+ | Yes | X-axis offset of the fill area. Invalid values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| dy | number \| string10+ | Yes | Y-axis offset of the fill area. Invalid values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| dirtyX | number \| string10+ | Yes | X-axis offset from the upper-left corner of the source image to the upper-left corner of the rectangular clipping region of the source image data. Invalid values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| dirtyY | number \| string10+ | Yes | Y-axis offset from the upper-left corner of the source image to the upper-left corner of the rectangular clipping region of the source image data. Invalid values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| dirtyWidth | number \| string10+ | Yes | Width of the rectangular clipping region of the source image data. Invalid values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |
| dirtyHeight | number \| string10+ | Yes | Height of the rectangular clipping region of the source image data. Invalid values **undefined**, **null**, **NaN**, and **Infinity** are treated as 0. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct PutImageData {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          let imageDataNum = offContext.createImageData(100, 100)
          let imageData = offContext.createImageData(imageDataNum)
          for (let i = 0; i < imageData.data.length; i += 4) {
            imageData.data[i + 0] = 112
            imageData.data[i + 1] = 112
            imageData.data[i + 2] = 112
            imageData.data[i + 3] = 255
          }
          offContext.putImageData(imageData, 10, 10, 0, 0, 100, 50)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/YR6GPet7T7mid6NJq2sstA/en-us_image_0000002800271392.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF55861A0FB8E5C8458880665143F9F143395DCF3180D15646CC62CC1D2EF688)

#### setLineDash

setLineDash(segments: number[]): void

Sets the dash line style of the canvas.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| segments | number[] | Yes | Array describing how line segments alternate and the length of the spacing between segments. Anomalous values **undefined** or **null** are treated as invalid values. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct SetLineDash {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#D5D5D5')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.arc(100, 75, 50, 0, 6.28)
          offContext.setLineDash([10, 20])
          offContext.stroke()
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/DpQBNrwfRk6AR8sJgSO3nw/en-us_image_0000002828551357.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C827A36E47D52C3773C9159538436D6599D14E7ACD99DEB62E55A3AEE22F5FA)

#### transferFromImageBitmap

transferFromImageBitmap(bitmap: ImageBitmap): void

Displays the given **ImageBitmap** object.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| bitmap | [ImageBitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-imagebitmap) | Yes | **ImageBitmap** object to be displayed. |

**Example**

```
// xxx.ets
@Entry
@Component
struct TransferFromImageBitmap {
  private settings: RenderingContextSettings = new RenderingContextSettings(true)
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings)
  private offContext: OffscreenCanvasRenderingContext2D = new OffscreenCanvasRenderingContext2D(600, 600, this.settings)

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() =>{
          let imageData = this.offContext.createImageData(100, 100)
          for (let i = 0; i < imageData.data.length; i += 4) {
            imageData.data[i + 0] = 255
            imageData.data[i + 1] = 0
            imageData.data[i + 2] = 60
            imageData.data[i + 3] = 80
          }
          this.offContext.putImageData(imageData, 10, 10)
          let image = this.offContext.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/QOU0vF3hQqi9s8C1kAOJeQ/en-us_image_0000002800271358.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=B75DEE1D1E732BD33B004382861039C648A9983BCF5727BEDF7326ACD682BF9E)

#### getLineDash

getLineDash(): number[]

Obtains the dash line style of the current canvas.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| number[] | Array that describes how line segments alternate and the spacing length. The abnormal values **undefined** and **null** are treated as invalid values. Default unit: vp |

**Example**

```
// xxx.ets
@Entry
@Component
struct OffscreenCanvasGetLineDash {
  @State message: string = 'Hello World';
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
        Canvas(this.context)
          .width('100%')
          .height('100%')
          .backgroundColor('#D5D5D5')
          .onReady(() => {
            let offContext = this.offCanvas.getContext("2d", this.settings)
            offContext.arc(100, 75, 50, 0, 6.28)
            offContext.setLineDash([10, 20])
            offContext.stroke()
            let res = offContext.getLineDash()
            this.message = JSON.stringify(res)
            let image = this.offCanvas.transferToImageBitmap()
            this.context.transferFromImageBitmap(image)
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/tWs_2mQcQ7iWk2S4qA8wQQ/en-us_image_0000002828671293.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC8E928B7BB40B41C9F77DE9633E0D030E7D48EDEA5A389651E14EA0FA7D33E1)

#### restore

restore(): void

Restores the saved drawing context.

When the number of **restore()** calls does not exceed the number of **save()** calls, the stored drawing state is popped from the stack and the attributes, clipping path, and transformation matrix values of the **CanvasRenderingContext2D** object are restored.

When the number of **restore()** calls exceeds the number of **save()** calls, this method does nothing.

When no state is saved, this method does nothing.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
// xxx.ets
@Entry
@Component
struct CanvasExample {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.save() // save the default state
          offContext.fillStyle = "#00ff00"
          offContext.fillRect(20, 20, 100, 100)
          offContext.restore() // restore to the default state
          offContext.fillRect(150, 75, 100, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/eWtUdZL4Qx2DHhfsktppmQ/en-us_image_0000002800271404.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBCF387EE4B4719B8DF1D2C2577770794637F0764F64D71AF8B12A542881DA89)

#### save

save(): void

Saves the current drawing context.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
// xxx.ets
@Entry
@Component
struct CanvasExample {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.save() // save the default state
          offContext.fillStyle = "#00ff00"
          offContext.fillRect(20, 20, 100, 100)
          offContext.restore() // restore to the default state
          offContext.fillRect(150, 75, 100, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/sF7TtzX9SPqZpDHsvW6JLQ/en-us_image_0000002800271404.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DDE3A79B775B0EA5BCAE8209B69CCA1BDB31524BB88BD7E58DB5981D993FC59)

#### createLinearGradient

createLinearGradient(x0: number, y0: number, x1: number, y1: number): CanvasGradient

Creates a linear gradient.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x0 | number | Yes | X coordinate of the start point. If the value is **undefined** or **null**, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |
| y0 | number | Yes | Y coordinate of the start point. If the value is **undefined** or **null**, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |
| x1 | number | Yes | X coordinate of the end point. If the value is **undefined** or **null**, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |
| y1 | number | Yes | Y coordinate of the end point. If the value is **undefined** or **null**, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |

**Return value**

| Type | Description |
| --- | --- |
| [CanvasGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvasgradient) | New **CanvasGradient** object used to create a gradient effect on the offscreen canvas. |

**Example**

```
// xxx.ets
@Entry
@Component
struct CreateLinearGradient {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          let grad = offContext.createLinearGradient(50,0, 300,100)
          grad.addColorStop(0.0, 'rgb(39,135,217)')
          grad.addColorStop(0.5, 'rgb(255,238,240)')
          grad.addColorStop(1.0, 'rgb(23,169,141)')
          offContext.fillStyle = grad
          offContext.fillRect(0, 0, 400, 400)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/YrQRZHj9S9C_pZhRcs_I_A/en-us_image_0000002800271394.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4034F108F5E523E255D7D604A70947E3D212ADE4B3BFDB2F022E78AA3889E84)

#### createRadialGradient

createRadialGradient(x0: number, y0: number, r0: number, x1: number, y1: number, r1: number): CanvasGradient

Creates a radial gradient color.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x0 | number | Yes | X-coordinate of the start circle. If an invalid value (**undefined** or **null**) is passed, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |
| y0 | number | Yes | Y-coordinate of the start circle. If an invalid value (**undefined** or **null**) is passed, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |
| r0 | number | Yes | Radius of the start circle. Must be non-negative and finite. If an invalid value (**undefined** or **null**) is passed, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |
| x1 | number | Yes | X-coordinate of the end circle. If an invalid value (**undefined** or **null**) is passed, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |
| y1 | number | Yes | Y-coordinate of the end circle. If an invalid value (**undefined** or **null**) is passed, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |
| r1 | number | Yes | Radius of the end circle. Must be non-negative and finite. If an invalid value (**undefined** or **null**) is passed, this API returns **undefined**. **NaN** and **Infinity** are treated as invalid values. Default unit: vp |

**Return value**

| Type | Description |
| --- | --- |
| [CanvasGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvasgradient) | New **CanvasGradient** object used to create a gradient effect on the offscreen canvas. |

**Example**

```
// xxx.ets
@Entry
@Component
struct CreateRadialGradient {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);
  
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          let grad = offContext.createRadialGradient(200,200,50, 200,200,200)
          grad.addColorStop(0.0, 'rgb(39,135,217)')
          grad.addColorStop(0.5, 'rgb(255,238,240)')
          grad.addColorStop(1.0, 'rgb(112,112,112)')
          offContext.fillStyle = grad
          offContext.fillRect(0, 0, 440, 440)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/okpSVEcMTwyDcMFC2fKZQA/en-us_image_0000002828671249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=566D6AF9C91B3BE54DE105C5945ED4CF09177FB86FDB1BC708A89D5594BF4FFF)

#### createConicGradient10+

createConicGradient(startAngle: number, x: number, y: number): CanvasGradient

Creates a conic gradient.

**Atomic service API:** This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| startAngle | number | Yes | Start angle of the gradient. The angle measurement starts from the right side of the center horizontally and moves clockwise. Abnormal values **undefined** and **null** are processed as 0, and **NaN** and **Infinity** are processed as invalid values. Unit: radian |
| x | number | Yes | X-coordinate of the center of the conic gradient. Abnormal values **undefined** and **null** are processed as 0, and **NaN** and **Infinity** are processed as invalid values. Default unit: vp |
| y | number | Yes | Y-coordinate of the center of the conic gradient. Abnormal values **undefined** and **null** are processed as 0, and **NaN** and **Infinity** are processed as invalid values. Default unit: vp |

**Return value**

| Type | Description |
| --- | --- |
| [CanvasGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvasgradient) | New **CanvasGradient** object used to create a gradient effect on the offscreen canvas. |

**Example**

```
// xxx.ets
@Entry
@Component
struct OffscreenCanvasConicGradientPage {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffffff')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          let grad = offContext.createConicGradient(0, 50, 80)
          grad.addColorStop(0.0, '#ff0000')
          grad.addColorStop(0.5, '#ffffff')
          grad.addColorStop(1.0, '#00ff00')
          offContext.fillStyle = grad
          offContext.fillRect(0, 30, 100, 100)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/T9K2tn7ESTKCyqqYwbP0ZA/en-us_image_0000002800271360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCECD5E200E622AC1E35FFE7122697D865001085BB2B74721B1E99AE64E24A9D)

#### CanvasFillRule

type CanvasFillRule = "evenodd" | "nonzero"

Defines the type of the fill rule algorithm used to determine whether a point is inside or outside a path. The value is a union of the types in the following table.

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| "evenodd" | Even-odd rule. This rule determines whether a point on the canvas is inside a shape by casting a ray from the point in any direction and counting the number of intersections between the ray and the shape path. If the number of intersections is odd, the point is inside the shape; otherwise, it is outside. |
| "nonzero" | Nonzero rule. This rule determines whether a point on the canvas is inside a shape by casting a ray from the point in any direction and checking the intersections between the ray and the shape path. The initial count is 0. Each segment of the path is assigned a direction value. The count increases by 1 when the path crosses the ray from left to right, and decreases by 1 when it crosses from right to left. If the final result is 0, the point is outside the shape; otherwise, it is inside. |

**Example**

```
// xxx.ets
@Entry
@Component
struct Index {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  private offCanvas: OffscreenCanvas = new OffscreenCanvas(600, 600);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213, 213, 213)')
        .onReady(() => {
          let offContext = this.offCanvas.getContext("2d", this.settings)
          offContext.font = '60px sans-serif'
          offContext.fillStyle = 'rgb(39, 135, 217)';
          // Nonzero winding rule (nonzero)
          offContext.beginPath();
          offContext.arc(100, 100, 60, 0, Math.PI * 2);
          offContext.arc(100, 100, 20, 0, Math.PI * 2);
          offContext.fill('nonzero'); // Use the nonzero winding rule.
          offContext.fillText('nonzero', 65, 200)
          // Even-odd winding rule (evenodd)
          offContext.beginPath();
          offContext.arc(250, 100, 60, 0, Math.PI * 2);
          offContext.arc(250, 100, 20, 0, Math.PI * 2);
          offContext.fill('evenodd'); // Use the even-odd winding rule.
          offContext.fillText('evenodd', 215, 200)
          let image = this.offCanvas.transferToImageBitmap()
          this.context.transferFromImageBitmap(image)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/5MgGTpvJR3i_Md3B30W2fQ/en-us_image_0000002800271362.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=D56058692CB9050B2DF7A552BBCF2B85415241DE73E3F35B54F9F9FA842858EE)

#### TextMetrics

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | number | Yes | No | Read-only property. Width of the text block. |
| height | number | Yes | No | Read-only property. Height of the text block. |
| actualBoundingBoxAscent | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the top of the bounding rectangle of the drawn text. |
| actualBoundingBoxDescent | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the bottom of the bounding rectangle of the drawn text. |
| actualBoundingBoxLeft | number | Yes | No | Read-only property. Distance from the alignment point determined by the [textAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextalign) attribute to the left side of the text bounding rectangle, parallel to the baseline. |
| actualBoundingBoxRight | number | Yes | No | Read-only property. Distance from the alignment point determined by the [textAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextalign) attribute to the right side of the text bounding rectangle, parallel to the baseline. |
| alphabeticBaseline | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the alphabetic baseline of the line box. |
| emHeightAscent | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the top of the em square in the line box. |
| emHeightDescent | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the bottom of the em square in the line box. |
| fontBoundingBoxAscent | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the top of the highest bounding rectangle of all fonts used to draw the text. |
| fontBoundingBoxDescent | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the bottom of the bounding rectangle of all fonts used to draw the text. |
| hangingBaseline | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the hanging baseline of the line box. |
| ideographicBaseline | number | Yes | No | Read-only property. Distance from the horizontal line indicated by the [textBaseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-property#canvastextbaseline) attribute to the ideographic baseline of the line box. |
