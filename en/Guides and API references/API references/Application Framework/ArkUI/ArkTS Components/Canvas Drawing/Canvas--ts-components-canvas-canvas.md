---
title: "Canvas"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas
fileName: ts-components-canvas-canvas
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Canvas Drawing"
updated: "2026-12-02 11:56:12"
---
# Canvas

The **Canvas** component can be used to customize drawings.

This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Not supported

#### APIs

#### Canvas23+

Canvas(params: CanvasParams)

Creates a **Canvas** component that does not cache commands using **CanvasParams**. Creates a **Canvas** component. The maximum allowed size cannot exceed 10000 px × 10000 px. If the size exceeds this limit, the **Canvas** component will fail to be created.

- The **Canvas** component created using this API will return a [DrawingRenderingContext12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawingrenderingcontext) object in the input parameter of the [onReady23+](#onready23) callback, which can be used for drawing on the **Canvas** component.
- The **Canvas** component created using this API will not respond to drawing commands when it is not visible.
- Scenarios where the component is not visible mainly include: the page containing the component moves to the background, the component slides outside the window, or the [visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-visibility#visibility) attribute is set to hidden. This does not include scenarios where the component is obscured by other components or windows.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [CanvasParams](#canvasparams23) | Yes | Construction parameters of the **Canvas** component. |

#### Canvas

Canvas(context?: CanvasRenderingContext2D | DrawingRenderingContext)

Creates a **Canvas** component. The maximum allowed size cannot exceed 10000 px × 10000 px. If the size exceeds this limit, the **Canvas** component will fail to be created.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d) \| [DrawingRenderingContext12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawingrenderingcontext) | No | 2D rendering context for a canvas. **CanvasRenderingContext2D**: Canvases cannot share one **CanvasRenderingContext2D** object. For details, see [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d). **DrawingRenderingContext**: Canvases cannot share one **DrawingRenderingContext** object. For details, see [DrawingRenderingContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawingrenderingcontext). If the value is **null** or **undefined**, **context** is considered unset. |

#### Canvas12+

Canvas(context: CanvasRenderingContext2D | DrawingRenderingContext, imageAIOptions: ImageAIOptions)

Creates a **Canvas** component. You can specify a **CanvasRenderingContext2D** or **DrawingRenderingContext** object, along with AI image analysis options.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d) \| [DrawingRenderingContext12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawingrenderingcontext) | Yes | 2D rendering context for a canvas. **CanvasRenderingContext2D**: Canvases cannot share one **CanvasRenderingContext2D** object. For details, see [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d). **DrawingRenderingContext**: Canvases cannot share one **DrawingRenderingContext** object. For details, see [DrawingRenderingContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawingrenderingcontext). If the value is **null** or **undefined**, **context** is considered unset. |
| imageAIOptions | [ImageAIOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-common#imageaioptions12) | Yes | AI image analysis options. You can configure the analysis type or bind an analyzer controller through this parameter. If the value is **null** or **undefined**, the default value of [ImageAIOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-common#imageaioptions12) is used. The default value is **{ type: [ImageAnalyzerType.SUBJECT, ImageAnalyzerType.TEXT], aiController: new ImageAnalyzerController() }**, indicating that subject recognition and text recognition are enabled. |

#### CanvasParams23+

Defines the parameters of the **Canvas** component.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| unit | [LengthMetricsUnit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetricsunit12) | No | Yes | Unit used for drawing on the canvas. It can only be set when creating the **Canvas** component and cannot be modified afterwards. Default value: **LengthMetricsUnit.DEFAULT** |
| imageAIOptions | [ImageAIOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-common#imageaioptions12) | No | Yes | AI image analysis options. You can configure the analysis type or bind an analyzer controller through this parameter. |

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### enableAnalyzer12+

Sets whether to enable the AI image analyzer, which supports subject recognition, text recognition, and object lookup. This attribute can be dynamically set using [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

For the settings to take effect, this attribute must be used together with [StartImageAnalyzer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d#startimageanalyzer12) and [StopImageAnalyzer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d#stopimageanalyzer12) of [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d).

This attribute cannot be used together with the [overlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-overlay#overlay) attribute. If they are set at the same time, the **CustomBuilder** attribute in **overlay** has no effect. This feature depends on device capabilities.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enable | boolean | Yes | Whether to enable the AI image analyzer for subject recognition, text recognition, and object lookup within the component content. **true**: Enable the AI image analyzer. **false**: Disable the AI analyzer. The **null** and **undefined** values are handled as the default value. Default value: **false** |

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events), the following events are supported.

#### onReady

onReady(event: VoidCallback)

Triggered when the **Canvas** component is initialized or when its size changes. Dynamic attribute setting using [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) is supported.

When this event is triggered, the canvas is cleared. The width and height of the **Canvas** component are then determined and can be obtained, allowing you to use APIs related to the **Canvas** component for drawing. If only the position of the canvas changes, only the [onAreaChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-area-change-event#onareachange) event is triggered, not the **onReady** event. The [onAreaChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-area-change-event#onareachange) event is triggered after the **onReady** event.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Triggered when the **Canvas** component is initialized or when its size changes. |

#### onReady23+

onReady(event: Callback<DrawingRenderingContext | undefined> | undefined)

Triggered when the **Canvas** component is initialized or when its size changes. Dynamic attribute setting using [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) is supported.

When this event is triggered, the canvas is cleared. The width and height of the **Canvas** component are then determined and can be obtained, allowing you to use APIs related to the **Canvas** component for drawing. If only the position of the canvas changes, only the [onAreaChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-area-change-event#onareachange) event is triggered, not the **onReady** event. The [onAreaChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-area-change-event#onareachange) event is triggered after the **onReady** event.

**Widget capability**: This API can be used in ArkTS widgets since API version 23.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | Callback<[DrawingRenderingContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawingrenderingcontext) \| undefined> \| undefined | Yes | Triggered when the **Canvas** component is initialized or when its size changes. Constraints on input parameters of the Callback<DrawingRenderingContext \|undefined> type: 1. Only **Canvas** components created using [CanvasParams](#canvasparams23) will return a **DrawingRenderingContext** object in this callback; otherwise, **undefined** is returned. 2. The **DrawingRenderingContext** object returned by this callback must not be used as a parameter to create **Canvas** components, as doing so will cause the application to crash. |

#### Example

#### Example 1: Using APIs in CanvasRenderingContext2D

This example describes how to use the APIs in [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d) for drawing on a canvas.

```
// xxx.ets
@Entry
@Component
struct CanvasExample {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('#ffff00')
        .onReady(() => {
          this.context.fillRect(0, 30, 100, 100)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/HEfbzD7tTGaS8SbHHB-wIA/en-us_image_0000002800111384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=5615D9D26A7C4881AB69814D2D31210D353631F3E8C15535C3FB41C50A28784A)

#### Example 2: Using APIs in DrawingRenderingContext

This example demonstrates how to use the APIs in [DrawingRenderingContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawingrenderingcontext) for drawing on a canvas.

```
// xxx.ets
@Entry
@Component
struct CanvasExample {
  private context: DrawingRenderingContext = new DrawingRenderingContext();

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas(this.context)
        .width('100%')
        .height('100%')
        .backgroundColor('rgb(213,213,213)')
        .onReady(() => {
          this.context.canvas.drawCircle(200, 200, 100)
          this.context.invalidate()
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/s5g7T8Q6Sh2xfwMChx7o7w/en-us_image_0000002828551275.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=D008795A3817FC77DD533E95BC9557E1618794F506FEAC20CA988C14E6033E89)

#### Example 3: Dynamically Setting Attributes and Methods of the Canvas Component Using attributeModifier

This example demonstrates how to use [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) to dynamically set the [enableAnalyzer](#enableanalyzer12) attribute and [onReady](#onready) method of the **Canvas** component.

The resources used in this example are not located in the **src** > **main** > **resource** directory. Starting from DevEco Studio 6.0.0 Beta2, the resources that are located outside the **resources** directory are not packaged by default when a project or module is created. To package these resources, go to **buildOption** in the module's **build-profile.json5** file > **resOptions** > **copyCodeResource**, and set **enable** to **true**. For details, see the description of [copyCodeResource](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section754823013348) in **resOptions**.

```
// xxx.ets
import { BusinessError } from '@kit.BasicServicesKit';

class MyCanvasModifier implements AttributeModifier<CanvasAttribute> {
  context: CanvasRenderingContext2D = new CanvasRenderingContext2D()

  applyNormalAttribute(instance: CanvasAttribute): void {
    // Draw an image with the width and height of 200 vp from (0, 0).
    instance.onReady(() => {
      // Replace "common/img.png" with the image resource file you use.
      let image = new ImageBitmap("common/img.png")
      this.context.drawImage(image, 0, 0, 200, 200)
    })
    // Enable the AI image analyzer, which can be triggered by a long press after the start button is tapped.
    instance.enableAnalyzer(true)
  }
}

@Entry
@Component
struct attributeDemo {
  @State modifier: MyCanvasModifier = new MyCanvasModifier()
  private settings: RenderingContextSettings = new RenderingContextSettings(true)
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings)
  private config: ImageAnalyzerConfig = {
    types: [ImageAnalyzerType.SUBJECT, ImageAnalyzerType.TEXT]
  }
  private aiController: ImageAnalyzerController = new ImageAnalyzerController()
  private options: ImageAIOptions = {
    types: [ImageAnalyzerType.SUBJECT, ImageAnalyzerType.TEXT],
    aiController: this.aiController
  }

  build() {
    Row() {
      Column() {
        Button('start')
          .width(100)
          .height(50)
          .margin(5)
          .onClick(() => {
            this.context.startImageAnalyzer(this.config)
              .then(() => {
                console.info("analysis complete")
              })
              .catch((error: BusinessError) => {
                let e: BusinessError = error as BusinessError
                console.error(`Error code: ${e.code}, message: ${e.message}`)
              })
          })
        Button('stop')
          .width(100)
          .height(50)
          .margin(5)
          .onClick(() => {
            this.context.stopImageAnalyzer()
          })
        Button('getTypes')
          .width(100)
          .height(50)
          .margin(5)
          .onClick(() => {
            this.aiController.getImageAnalyzerSupportTypes()
          })
        Canvas(this.context, this.options)
          .borderWidth(1)
          .height(200)
          .width(200)
          .attributeModifier(this.modifier)
          .onAppear(() => {
            this.modifier.context = this.context
          })
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/0j87i-iYS229FB4rfMpXKA/en-us_image_0000002828671211.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A75B0C5167FBEB43A9AD0C55D99971FF94D08A7550C55A0D2AEBA087453AB2B)

#### Example 4: Creating a Canvas Component That Does Not Cache Commands for Drawing

This example demonstrates how to use [CanvasParams](#canvasparams23) to create a **Canvas** component that does not cache commands for drawing.

The **CanvasParams** API is supported since API version 23.

```
// xxx.ets
import { LengthMetricsUnit } from '@kit.ArkUI';
import { drawing } from '@kit.ArkGraphics2D';

@Entry
@Component
struct CanvasExample {
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Canvas({ unit: LengthMetricsUnit.DEFAULT })
        .onReady((drawingContext?: DrawingRenderingContext) => {
          if (!drawingContext) {
            return
          }
          // Use DrawingRenderingContext for drawing.
          let brush = new drawing.Brush()
          brush.setColor({
            alpha: 255,
            red: 39,
            green: 135,
            blue: 217
          })
          drawingContext.canvas.attachBrush(brush)
          drawingContext.canvas.drawCircle(200, 200, 100)
          drawingContext.invalidate()

          // Use CanvasRenderingContext2D for drawing.
          let context2D: CanvasRenderingContext2D =
            CanvasRenderingContext2D.getContext2DFromDrawingContext(drawingContext, { antialias: true })
          context2D.fillStyle = 'rgb(39,135,217)'
          context2D.fillRect(110, 30, 100, 100)
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/9NT86HPWSLKpUoN84rBxpQ/en-us_image_0000002800271322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FAF1C3E8A8E3E48577891C2250BADB4AD6371D6D32A1CBEED265806513D03CD)
