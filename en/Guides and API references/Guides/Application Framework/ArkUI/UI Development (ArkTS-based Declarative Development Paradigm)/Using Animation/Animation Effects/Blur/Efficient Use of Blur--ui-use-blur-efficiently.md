---
title: "Efficient Use of Blur"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-use-blur-efficiently
fileName: ui-use-blur-efficiently
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Animation > Animation Effects > Blur"
updated: "2026-12-02 11:52:29"
---
# Efficient Use of Blur

#### Overview

In image processing, the blur effect is a technique that reduces the clarity, details, or noise of an image, either locally or globally, through algorithms. Blur is commonly used to highlight the main subject, simulate depth of field, conceal sensitive information, or prepare for subsequent processing (such as edge detection).

The background blur discussed in this section is motion blur, which is categorized into material blur and regular blur based on the effect. Background blur is widely used in various scenarios. For example, it can be used to enhance the sense of hierarchy in pages with multiple cards or make page transitions smoother. To further improve performance, the system optimizes motion blur using caching techniques. This section describes how to efficiently use background blur technique in specific use cases.

| Effect Classification | APIs and Usage Description |
| --- | --- |
| Material blur | [.backgroundBlurStyle()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9): Different blur radius, brightness, saturation, and mask color are encapsulated by enumerated values. It is suitable for scenarios where predefined effects are used by setting enumerated values. [.backgroundEffect()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffect11): You can customize the blur radius, brightness, saturation, mask color, color picking mode, and gray scale parameters. It is suitable for scenarios where users need to customize the effect. |
| Common blur | [.backdropBlur()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backdropblur): Only the blur radius and gray scale parameters can be set. It is suitable for scenarios where only the blur radius needs to be set, for example, page transition. |

#### How to Implement

#### System Rendering Workflow

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/IufbaaXPTZ6zVvNeSeAuvw/en-us_image_0000002800269296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=5421F3E6E312352FFBB32681EA9BE2E172186A8954175BBF89FCD699BC74B7BE)

**RenderService (RS)**: This system process receives rendering instructions for self-rendered layers and ArkUI components from other system service processes (such as the home screen process) and user processes (such as applications). It performs unified composition and rendering control, utilizing CPUs/GPUs and other general-purpose computing devices.

#### RS Blur Cache Workflow

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/4zbYyeClSYG22IZuoyftGg/en-us_image_0000002800109358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=B607C8801BB9641532D4842D39E3921808EECCACF24C75E29E1DA9AC24C7B68D)

**RenderThread (RT)**: rendering thread. The RS process is divided into the main thread and RT thread. The RT thread is responsible for receiving rendering parameters, rendering image effects, and displaying them on the screen.

The basic logic involves creating or refreshing drawable objects, synchronizing blur parameters, and caching screenshots and blur results. At most, only one cache (either a screenshot or a blur result) exists.

(1) Main thread: creates or refreshes drawable objects; determines whether to redraw the blur (based on changes in the blur area, blur parameters, or intersection with dirty areas); synchronizes blur parameters.

(2) RT thread: reuses the cache if it is valid; recalculates the blur and updates the cache otherwise.

#### Using the Background Blur Color Picking Method Properly

#### Scenario

When setting the mask color for background blur, two color picking methods are available. The recommended method is using **ColorPicker**, which offers better performance.

**Rendering**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/5TVzOJO_SdW_YX3Nl4jbGw/en-us_image_0000002828549255.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=C653D2E0F352920D15AE1A5D46D04D1CEA698A7333B583ADC1022C7A8D83D3B1)

#### How to Implement

There are two ways to set the mask color for background blur.

Method 1: Set the color to **AdaptiveColor.AVERAGE**. This method requires RS to draw the color picking area with the GPU during CPU computation and then calculate the average color value of the area. This method is easy to develop and suitable for light-load applications, but it has low performance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/7poLDSgGQ9-akK9eDqie_w/en-us_image_0000002828669181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=F03E9772986493104E7B6B6185198B17D1D9CED3984BA74436699A401736BB98)

Method 2: Use **ColorPicker** for color picking. This method involves creating a **ColorPicker** object using the **EffectKit** API to pick colors and then assigning the color to the **color** property of the blur parameters. This method demonstrates better performance since color picking is implemented at the application level. It is suitable for static blur scenarios.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/8ZQZLWETRb-TYrfX056U9w/en-us_image_0000002800269298.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=609715F79570C897583DA02C5768BCDDED4D6D21A00AB6668B89B27E1668D6E6)

#### How to Develop

**Method 1: Setting adaptiveColor to AdaptiveColor.AVERAGE**

1. Call the backgroundEffect API to set the blur effect for the background image.
2. Set the value of the adaptiveColor attribute to AdaptiveColor.AVERAGE.

**Sample Code**

```
@Component
export struct AdaptiveColorMode {
  @Consume('navPathStack') navPathStack: NavPathStack;

  build() {
    NavDestination() {
      Column() {
        Flex({ alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
          Text('Background Material Blur').fontColor($r('sys.color.comp_background_list_card'))
        }
        .height('50%')
        .width('70%')
        .backgroundEffect({
          radius: 20,
          saturation: 1.0,
          brightness: 1.0,
          adaptiveColor: AdaptiveColor.AVERAGE
        })
        .position({ x: '15%', y: '30%' })
      }
      .height('100%')
      .width('100%')
      .backgroundImage($r('app.media.test'))
      .backgroundImageSize(ImageSize.Cover)
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])
    }
    .hideTitleBar(true)
  }
}
```

**Method 2: Using ColorPicker to Pick Colors and Assigning a Value to the color Parameter of the Blur API**

1. Pass the image resource to create a pixMap.
2. Create a ColorPicker based on the pixMap.
3. Call the getAverageColor() method of ColorPicker to obtain the color, convert the color to the format for the backgroundEffect API parameter color, and replace the color with the obtained blurColor when calling the API.

**Sample Code**

```
import { image } from '@kit.ImageKit';
import { effectKit } from '@kit.ArkGraphics2D';

@Component
export struct ColorPickerMode {
  @Consume('navPathStack') navPathStack: NavPathStack;
  @State pixMap: image.PixelMap | null = null
  @State kitColor: effectKit.Color = {
    red: 255,
    green: 255,
    blue: 255,
    alpha: 255
  };
  @State blurColor: string = 'rgba(255,255,255,255)';

  async blurPix(resource: Resource) {
    try {
      const context: Context = this.getUIContext().getHostContext()!;
      const fileData: Uint8Array = await context.resourceManager.getMediaContent(resource.id);
      const buffer: ArrayBufferLike = fileData.buffer
      let imageSource: image.ImageSource = image.createImageSource(buffer as ArrayBuffer)
      this.pixMap = await imageSource.createPixelMap();
      this.kitColor = (await effectKit.createColorPicker(this.pixMap, [0, 0, 1, 1])).getAverageColor();
      this.blurColor = 'rgba(' + this.kitColor.red + ',' + this.kitColor.green + ',' + this.kitColor.blue + ',0)';
    } catch (err) {
    }
  }

  build() {
    NavDestination() {
      Column() {
        Flex({ alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
          Text('Background Material Blur').fontColor($r('sys.color.comp_background_list_card'))
        }
        .height('50%')
        .width('70%')
        .backgroundEffect({
          radius: 20,
          saturation: 1.0,
          brightness: 1.0,
          color: this.blurColor
        })
        .position({ x: '15%', y: '30%' })
      }
      .height('100%')
      .width('100%')
      .backgroundImage($r('app.media.test'))
      .backgroundImageSize(ImageSize.Cover)
      .onAppear(() => {
        this.blurPix($r('app.media.test'));
      })
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])
    }
    .hideTitleBar(true)
  }
}
```

**Performance Comparison**

The single-frame rendering time for drawing background blur effects using the two color picking methods is tested. The performance differences are captured using the Frame analysis tool in the built-in Profiler of DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/IVpGxmQeQ_SVHSKc5wvlaA/en-us_image_0000002800109360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=606A07201371E7941CE4A3E9923B3C21210BB378B7D956377855858663462A96)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/MuiZuZCdRWeYoEeV75dJmA/en-us_image_0000002828549257.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF348FEA0528CC24DDF70D48394B94C1F6BEFFBC442DB41B49FC4D01A818EECE)

As shown in the figure above, the average single-frame rendering time using method 2 is 5.650 ms, whereas the time using method 1 is 9.400 ms.

#### Using the Blend Mode Correctly in the Background Blur Scenario

#### Scenario

When using blend modes in background blur scenarios, it is crucial to select the appropriate blend mode based on the actual scene to achieve the desired effect. The following figure illustrates the effects achieved using two different modes in the same scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/FJryiMtqRjK8_hxMPfAmnA/en-us_image_0000002828669183.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5B66E8757FDBA0AF3AA7E2FE6BC91490A23F2BAD969A068124516A7A65FBD56)

#### How to Implement

**BlendMode**: A graphic processing technology that controls how colors are blended when two or more layers (or graphic elements) are overlaid. It determines the interaction mode between upper-layer and lower-layer pixels, thereby generating different visual effects.

There are two types of blend mode: **FAST** and **OFFSCREEN**. The **FAST** type blends the effects of each layer in sequence, whereas the **OFFSCREEN** type uses an off-screen canvas where component content is first drawn before being blended as a whole.

Therefore, when both the blend mode and background blur are present in a scene, pay attention to the type of blend mode. When the blend mode is set to **OFFSCREEN**, an off-screen canvas is used for drawing. The blur process requires a screenshot of the background. If the off-screen canvas rendering is not yet complete, but the blur process has already taken a screenshot of the background and applied the blur effect, an unexpected outcome may occur.

The differences between the two types are shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/STB6npNjRC2xm9OrSA5bcQ/en-us_image_0000002800269300.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=005A5B006F57D36826E616DA6799B5D5004987ED5D1EE49C07346E4B55A50DAD)

#### How to Develop

To achieve a background image at the bottom layer, with a map on top, and a blur effect overlaid on the map, the **FAST** type should be used.

**Expected Effect**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/XB8bwSxCSvy3EHA-u8iRxw/en-us_image_0000002800109362.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6E2AD324F7CDBDE7E61B5E2F09C89F8CD512764637619CB479A98B3ACD511E5)

Set **blendMode** to **FAST** to blend the effects of each layer in sequence.

**Sample Code**

```
@Component
export struct FastMode {
  @Consume('navPathStack') navPathStack: NavPathStack;

  build() {
    NavDestination() {
      Stack() {
        Stack() {
          Image($r('app.media.map')).width('100%').height('100%').borderRadius(15)
          Flex({ direction: FlexDirection.ColumnReverse }) {
          }
          .height(80)
          .backgroundBlurStyle(BlurStyle.COMPONENT_ULTRA_THIN, { scale: 0.3 })
          .flexShrink(0)
          .width('100%')
          .padding(0)
          .borderRadius({
            topLeft: 0,
            topRight: 0,
            bottomLeft: 15,
            bottomRight: 15
          })
          .position({ x: 0, y: 220 })
        }.margin({ left: '16', right: '16' })
        .height(300)
        .borderRadius(15)
        .blendMode(BlendMode.SRC_OVER, BlendApplyType.FAST)
      }
      .width('100%')
      .height('100%')
      .backgroundImage($r('app.media.img'))
      .backgroundImageSize(ImageSize.Cover)
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])
    }
    .hideTitleBar(true)
  }
}
```

**Unexpected Effect**

If the **OFFSCREEN** type is used, the background is blurred and then blended with the map layer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/PIYChmRjQxmSBGlpEqjkfg/en-us_image_0000002828549259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9B83151CF205DBFC4E0C215C8CFC38432C02CD82CE7451E967D88023B3E65E0)

When the blend mode is set to **OFFSCREEN**, an off-screen canvas is used for drawing. The blur process requires a screenshot of the background. If the off-screen canvas rendering is not yet complete, but the blur process has already taken a screenshot of the background and applied the blur effect, an unexpected outcome may occur.

**Sample Code**

```
@Component
export struct OffscreenMode {
  @Consume('navPathStack') navPathStack: NavPathStack;

  build() {
    NavDestination() {
      Stack() {
        Stack() {
          Image($r('app.media.map')).width('100%').height('100%').borderRadius(15)
          Flex({ direction: FlexDirection.ColumnReverse }) {
          }
          .height(80)
          .backgroundBlurStyle(BlurStyle.COMPONENT_ULTRA_THIN, { scale: 0.3 })
          .flexShrink(0)
          .width('100%')
          .padding(0)
          .borderRadius({
            topLeft: 0,
            topRight: 0,
            bottomLeft: 15,
            bottomRight: 15
          })
          .position({ x: 0, y: 220 })
        }
        .margin({ left: '16', right: '16' })
        .height(300)
        .borderRadius(15)
        .blendMode(BlendMode.SRC_OVER, BlendApplyType.OFFSCREEN)
      }
      .width('100%')
      .height('100%')
      .backgroundImage($r('app.media.img'))
      .backgroundImageSize(ImageSize.Cover)
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])
    }
    .hideTitleBar(true)
  }
}
```

#### Summary

This section provides an in-depth analysis of the technical principles and implementation mechanisms of the background blur feature. It proposes efficient implementation methods based on different use cases. In scenarios that involve color picking, you are advised to choose the optimal implementation based on a quantitative assessment of performance costs and visual effects. In scenarios that require the use of blend modes to mix upper and lower layers, you should select the appropriate blend mode type based on the working principles of blend modes and background blur.

#### Sample Code

- Efficient Use of Background Blur in Development Practices
