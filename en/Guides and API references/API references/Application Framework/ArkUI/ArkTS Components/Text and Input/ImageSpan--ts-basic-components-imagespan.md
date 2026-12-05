---
title: "ImageSpan"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan
fileName: ts-basic-components-imagespan
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Text and Input"
updated: "2026-12-02 11:57:43"
---
# ImageSpan

As a child of the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) and [ContainerSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-containerspan) components, the **ImageSpan** component is used to display inline images.

This component is supported since API version 10. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Not supported

#### APIs

ImageSpan(value: ResourceStr | PixelMap)

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) \| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Image source. Both local and network images are supported. When using an image referenced using a relative path, for example, **ImageSpan("common/test.jpg")**, the **ImageSpan** component cannot be called across bundles or modules. Therefore, you are advised to use **$r** to reference image resources that need to be used globally. - The supported formats include PNG, JPG, BMP, SVG, GIF, and HEIF. - Base64 strings are supported. The value format is data:image/[png\|jpeg\|bmp\|webp\|heif];base64,[base64 data], where [base64 data] is a Base64 string. - Character string prefixed with file://data/storage, which is used to read image resources in the file folder in the application installation directory. Ensure that the application has the read permission to the files in the specified path. |

#### Attributes

The attributes inherit from [BaseSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span#basespan). Among the universal attributes, [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size), [background](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background), and [border](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border) are supported.

#### verticalAlign

verticalAlign(value: ImageSpanAlignment)

Sets the alignment mode of the image relative to the line height.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ImageSpanAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#imagespanalignment10) | Yes | Alignment mode of the image relative to the line height. Default value: **ImageSpanAlignment.BOTTOM** |

#### objectFit

objectFit(value: ImageFit)

Sets the image scale type.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ImageFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#imagefit) | Yes | Image scale type. Default value: **ImageFit.Cover** |

#### alt12+

alt(value: PixelMap)

Sets the placeholder image displayed during image loading.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Placeholder image displayed during image loading. The [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) type is supported. Default value: **null** |

#### colorFilter14+

colorFilter(filter: ColorFilter | DrawingColorFilter)

Sets the color filter for the image.

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [ColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#colorfilter9) \| [DrawingColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#drawingcolorfilter12) | Yes | 1. Color filter of the image. The input parameter is a 4 x 5 RGBA transformation matrix. The first row of the matrix represents a vector value of R (red), the second row represents a vector value of G (green), the third row represents a vector value of B (blue), and the fourth row represents a vector value of A (alpha). The four rows represent different RGBA vector values. If the matrix contains entries of 1 on the diagonal and entries of 0 in other places, the original color of the image is retained. **Calculation rule:** If the input filter matrix is as follows: ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/jcVCtzs4RaS46MK27VJ29g/en-us_image_0000002828671095.png?HW-CC-KV=V1&HW-CC-Date=20261205T130528Z&HW-CC-Expire=31536000000&HW-CC-Sign=179E92FD3F82B1CE3EEC575267D10B2F87308F88FEF5B4D714D4089C937A9131) And the pixel point is [R, G, B, A] with color values in the [0, 255] range, Then the color after filtering is [R', G', B', A']. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/x-3wpeQMT8yW-dnBURWUAA/en-us_image_0000002800271206.png?HW-CC-KV=V1&HW-CC-Date=20261205T130528Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E09298C175B79BDDCB45A691D6D79437C04A8753F56CDE845E4A45B6BBD772A) 2. The ColorFilter type of **@ohos.graphics.drawing** can be used as the input parameter. **NOTE** The DrawingColorfilter type can be used in atomic services. The SVG image source takes effect only for the stroke attribute. |

#### supportSvg222+

supportSvg2(enable: Optional<boolean>)

Sets whether to enable [enhanced SVG tag parsing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities). When this feature is enabled, SVG image rendering behavior changes accordingly.

After the **ImageSpan** component is created, the value of this attribute cannot be dynamically changed.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enable | Optional<boolean> | Yes | Whether to enable [enhanced SVG tag parsing capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities). **true**: Enable enhanced SVG parsing. **false**: Use original SVG parsing. Default value: **false**. |

#### Events

Among all the universal events, only the [click event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-click) is supported. The following events are also supported.

#### onComplete12+

onComplete(callback: ImageCompleteCallback)

Triggered when the image is successfully loaded or decoded. The size of the loaded image is returned.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [ImageCompleteCallback](#imagecompletecallback12) | Yes | Callback triggered when the image is successfully loaded or decoded. |

#### onError12+

onError(callback: ImageErrorCallback)

Triggered when an error occurs during image loading.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [ImageErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#imageerrorcallback9) | Yes | Callback triggered when an error occurs during image loading. |

#### ImageCompleteCallback12+

type ImageCompleteCallback = (result: ImageLoadResult) => void

Defines the callback triggered when the image is successfully loaded or decoded.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| result | [ImageLoadResult](#imageloadresult12) | Yes | Object returned after the callback is triggered when an image is successfully loaded or decoded. |

#### ImageLoadResult12+

Describes the object returned after the callback is triggered when an image is successfully loaded or decoded.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | number | No | No | Width of the image. Unit: [px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) |
| height | number | No | No | Height of the image. Unit: [px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) |
| componentWidth | number | No | No | Width of the component. Unit: [px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) |
| componentHeight | number | No | No | Height of the component. Unit: [px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) |
| loadingStatus | number | No | No | Loading status of the image. **NOTE** If the return value is **0**, the image is successfully loaded. If the return value is **1**, the image is successfully decoded. |
| contentWidth | number | No | No | Actual rendered width of the image. Unit: [px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) **NOTE** This parameter is valid only when the return value of **loadingStatus** is **1**. |
| contentHeight | number | No | No | Actual rendered height of the image. Unit: [px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) **NOTE** This parameter is valid only when the return value of **loadingStatus** is **1**. |
| contentOffsetX | number | No | No | Offset of the rendered content relative to the component on the x-axis. Unit: [px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) **NOTE** This parameter is valid only when the return value of **loadingStatus** is **1**. |
| contentOffsetY | number | No | No | Offset of the rendered content relative to the component on the y-axis Unit: [px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) **NOTE** This parameter is valid only when the return value of **loadingStatus** is **1**. |

#### Example

#### Example 1: Setting the Alignment Mode

This example demonstrates the alignment and scaling effects of the ImageSpan component using the [verticalAlign](#verticalalign) and [objectFit](#objectfit) attributes, available since API version 10.

```
// xxx.ets
@Entry
@Component
struct SpanExample {
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Text() {
        Span('This is the Span and ImageSpan component').fontSize(25).textCase(TextCase.Normal)
          .decoration({ type: TextDecorationType.None, color: Color.Pink })
      }.width('100%').textAlign(TextAlign.Center)

      Text() {
        // Replace $r('app.media.app_icon') with the image resource file you use.
        ImageSpan($r('app.media.app_icon'))
          .width('200px')
          .height('200px')
          .objectFit(ImageFit.Fill)
          .verticalAlign(ImageSpanAlignment.CENTER)
        Span('I am LineThrough-span')
          .decoration({ type: TextDecorationType.LineThrough, color: Color.Red }).fontSize(25)
        ImageSpan($r('app.media.app_icon'))
          .width('50px')
          .height('50px')
          .verticalAlign(ImageSpanAlignment.TOP)
        Span('I am Underline-span')
          .decoration({ type: TextDecorationType.Underline, color: Color.Red }).fontSize(25)
        ImageSpan($r('app.media.app_icon'))
          .size({ width: '100px', height: '100px' })
          .verticalAlign(ImageSpanAlignment.BASELINE)
        Span('I am Underline-span')
          .decoration({ type: TextDecorationType.Underline, color: Color.Red }).fontSize(25)
        ImageSpan($r('app.media.app_icon'))
          .width('70px')
          .height('70px')
          .verticalAlign(ImageSpanAlignment.BOTTOM)
        Span('I am Underline-span')
          .decoration({ type: TextDecorationType.Underline, color: Color.Red }).fontSize(50)
      }
      .width('100%')
      .textIndent(50)
    }.width('100%').height('100%').padding({ left: 0, right: 0, top: 0 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/e-4ZvajxQbiivLrAyLsybA/en-us_image_0000002800111270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130528Z&HW-CC-Expire=31536000000&HW-CC-Sign=15E927E195E823B12C88BB87363C06366B670E1666F7B07747EBBB1E088D9CBF)

#### Example 2: Setting the Background Style

This example demonstrates how to set the background style for text using the [textBackgroundStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span#textbackgroundstyle11) attribute, available since API version 11.

```
// xxx.ets
@Component
@Entry
struct Index {
  build() {
    Row() {
      Column() {
        Text() {
          // Replace $r('app.media.sky') with the image resource file you use.
          ImageSpan($r('app.media.sky'))
            .width('60vp')
            .height('60vp')
            .verticalAlign(ImageSpanAlignment.CENTER)
            .borderRadius(20)
            .textBackgroundStyle({ color: '#7F007DFF', radius: "5vp" })
        }
      }.width('100%')
    }.height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/sI4B77F0QAmAFhxvrm6dPw/en-us_image_0000002828551161.png?HW-CC-KV=V1&HW-CC-Date=20261205T130528Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDFB31144E7355D61C03BA78F0BD1E1AC422F649B47E8C05256D2F5AB9CB7C41)

#### Example 3: Adding Events to an Image

This example demonstrates how to add load success and load error events to the **ImageSpan** component using [onComplete](#oncomplete12) and [onError](#onerror12), available since API version 12.

```
// xxx.ets
@Entry
@Component
struct Index {
  // Replace $r('app.media.app_icon') with the image resource file you use.
  @State src: ResourceStr = $r('app.media.app_icon');

  build() {
    Column() {
      Text() {
        ImageSpan(this.src)
          .width(100).height(100)
          .onError((err) => {
            console.info("onError: " + err.message);
          })
          .onComplete((event) => {
            console.info("onComplete: " + event.loadingStatus);
          })
      }
    }.width('100%').height('100%')
  }
}
```

#### Example 4: Setting the Color Filter

This example demonstrates the effect of setting a color filter for the **ImageSpan** component using the [colorFilter](#colorfilter14) attribute, available since API version 14.

```
// xxx.ets
import { drawing } from '@kit.ArkGraphics2D';

@Entry
@Component
struct SpanExample {
  private ColorFilterMatrix: number[] = [0.239, 0, 0, 0, 0, 0, 0.616, 0, 0, 0, 0, 0, 0.706, 0, 0, 0, 0, 0, 1, 0];
  @State DrawingColorFilterFirst: ColorFilter | undefined = new ColorFilter(this.ColorFilterMatrix);

  build() {
    Row() {
      Column({ space: 10 }) {
        // Use a ColorFilter object to apply a color filter to the image.
        Text() {
          // Replace $r('app.media.sky') with the image resource file you use.
          ImageSpan($r('app.media.sky'))
            .width('60vp')
            .height('60vp')
            .colorFilter(this.DrawingColorFilterFirst)
        }

        // Create a color filter using the drawing.ColorFilter API.
        Text() {
          // Replace $r('app.media.sky') with the image resource file you use.
          ImageSpan($r('app.media.sky'))
            .width('60vp')
            .height('60vp')
            .colorFilter(drawing.ColorFilter.createBlendModeColorFilter({
              alpha: 255,
              red: 112,
              green: 112,
              blue: 112
            }, drawing.BlendMode.SRC))
        }
      }.width('100%')
    }.height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/9a6eFKlqS5Cxy4sncjehuA/en-us_image_0000002828671097.png?HW-CC-KV=V1&HW-CC-Date=20261205T130528Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5406B1C263C714100B2B250F4AEA2267A6EB6F3BA131003C2628F3738B7A701)

#### Example 5: Setting a Placeholder Image

This example demonstrates how to use the [alt](#alt12) attribute to display a placeholder image in the ImageSpan component while loading a network image, available since API version 12.

```
// xxx.ets
import { http } from '@kit.NetworkKit';
import { image } from '@kit.ImageKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct SpanExample {
  @State imageAlt: PixelMap | undefined = undefined;

  httpRequest() {
    // Enter an image URL.
    http.createHttp().request("https://www.example.com/xxx.png", (error: BusinessError, data: http.HttpResponse) => {
      if (error) {
        console.error(`http request failed with. Code: ${error.code}, message: ${error.message}`);
      } else {
        console.info(`http request success.`);
        let imageData: ArrayBuffer = data.result as ArrayBuffer;
        let imageSource: image.ImageSource = image.createImageSource(imageData);

        class tmp {
          height: number = 100;
          width: number = 100;
        }

        let option: Record<string, number | boolean | tmp> = {
          'alphaType': 0, // Alpha type.
          'editable': false, // Whether the image is editable.
          'pixelFormat': 3, // Pixel format.
          'scaleMode': 1, // Scale mode.
          'size': { height: 100, width: 100 }
        };
        // Image size.
        imageSource.createPixelMap(option).then((pixelMap: PixelMap) => {
          this.imageAlt = pixelMap;
        })
      }
    })
  }

  build() {
    Column() {
      Button("Get Network Image")
        .onClick(() => {
          this.httpRequest();
        })

      Text() {
        // Enter an image URL.
        ImageSpan('https://www.example.com/xxx.png')
          .alt(this.imageAlt)
          .width(300)
          .height(300)
      }

    }.width('100%').height(250).padding({ left: 35, right: 35, top: 35 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/s9DgpygeRa2olLkaPjXq3Q/en-us_image_0000002800271208.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130528Z&HW-CC-Expire=31536000000&HW-CC-Sign=F77C525F85187DC3B9CE6338ECA9B769F33297E0115D2B31225927F8C5EA53C4)

#### Example 6: Displaying an SVG Image Using the supportSvg2 Property

This example shows how to enable enhanced SVG usability capabilities through the [SVG tag parsing enhancement feature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-svg2-capabilities#improved-svg-usability) by configuring the [supportSvg2](#supportsvg222) attribute, available since API version 22.

```
import { drawing } from '@kit.ArkGraphics2D';
@Entry
@Component
struct Index {
  build() {
    Row() {
      Column() {
        Text('Styled string with supportSvg2: false')
        // Replace $r("app.media.ice") with the image resource file you use.
        Text() {
          ImageSpan($r("app.media.ice"))
            .width(50)
            .height(50)
            .colorFilter(drawing.ColorFilter.createBlendModeColorFilter(
              drawing.Tool.makeColorFromResourceColor(Color.Blue), drawing.BlendMode.SRC_IN))
        }
        Text('Styled string with supportSvg2: true')
        // Replace $r("app.media.ice") with the image resource file you use.
        Text() {
          ImageSpan($r("app.media.ice"))
            .width(50)
            .height(50)
            .supportSvg2(true)
            .colorFilter(drawing.ColorFilter.createBlendModeColorFilter(
              drawing.Tool.makeColorFromResourceColor(Color.Blue), drawing.BlendMode.SRC_IN))
        }
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/o4iAwMq0TTmmgZtgCeILxw/en-us_image_0000002800111272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130528Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAFE56AC217DCF2C0F362AD61E46CD7A3935C7F4E15907141B8E532DD4830D54)
