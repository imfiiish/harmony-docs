---
title: "Immersive System Material Visual Effects"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-common-capability
fileName: arkts-immersive-light-sense-common-capability
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Immersive Light Sense > Immersive Light Sense Development Guide"
updated: "2026-12-02 11:51:42"
---
# Immersive System Material Visual Effects

This topic describes how to customize the visual effects of the immersive system material by scenario, including setting immersive system material color inversion, applying color tinting to the immersive system material, setting immersive system material interactive effects, and setting immersive system material shadow effects.

#### Setting Color Inversion for Immersive System Material

When a component is set to an immersive system material with high transparency (such as ULTRA_THIN or THIN), the text inside the component may lack sufficient contrast against the background color, resulting in a poor reading experience. After you enable the automatic color inversion feature through colorInvert in [ImmersiveOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions), the text color in the component's child nodes is automatically adjusted to the inverse of the background color beneath the immersive system material, ensuring that the text remains readable. For details about the usage restrictions, see the description of the [colorInvert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) parameter.

If the text color does not change after you enable automatic color inversion, see [Text Color Does Not Change After Enabling Automatic Color Inversion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-faq#text-color-does-not-change-after-enabling-automatic-color-inversion) for troubleshooting steps.

The following example demonstrates the effect of automatic color inversion in the balanced mode of a high computing power device: the background beneath the material alternates between black and white. After the **ULTRA_THIN** material with **colorInvert** set to **true** is applied to the **TabBar** component, the text and icon colors inside the **TabBar** automatically invert according to the background, keeping the text and icons clearly readable.

```
import { uiMaterial } from '@kit.ArkUI';

@Component
struct ContentOne {
  build() {
    Scroll() {
      Column() {
        // Replace $r('app.media.greyBackground') with the image resource file you need.
        Image($r('app.media.greyBackground'))
          .width('100%')
          .height('150%')
          .objectFit(ImageFit.Fill)
        // Replace $r('app.media.greyBackground') with the image resource file you need.
        Image($r('app.media.greyBackground'))
          .width('100%')
          .height('150%')
          .objectFit(ImageFit.Fill)
      }
      .width('100%')
    }
    .width('100%')
    .height('100%')
  }
}

@Entry
@Component
struct PageMaterialReverse {
  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          ContentOne()
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'tab1')
        // The BottomTabBarStyle style supports color inversion. Set a system color resource that supports color inversion.
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Green)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'tab2')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )
      }
      .barFloatingStyle({
        adaptToHandedness: true,
        systemMaterial: new uiMaterial.ImmersiveMaterial(
          {
            style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
            // Set the tabBar material to allow color inversion. Color inversion takes effect only when the style is ULTRA_THIN or THIN.
            colorInvert: true,
          }
        )
      })
      .barOverlap(true)
      .height('100%')
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/gHfgc7abR4KJ-h35VQRoyg/en-us_image_0000002828549167.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE0D3F7C13EFEC5E0CA50F090123EBD31A3DB136E7801B56A9AF243E5398721B)

#### Color Tinting for Immersive System Material

Through the [materialColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) parameter in [ImmersiveOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions), you can blend an additional solid color into the material filter to express a color tone or reduce the visibility of refraction. This color must have a certain degree of transparency. Passing a fully opaque color (such as Color.Red or '#FFFF0000') will obscure the material filter effect.

The materialColor parameter takes effect on devices of all computing power levels. On high- and medium-computing-power devices, this parameter blends an additional solid color into the material filter. On low-computing-power devices, this parameter serves as the value of the [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor) attribute.

The following example demonstrates the effect of material color tinting for high computing power device balance level: after a semi-transparent materialColor is set for the ULTRA_THIN material component, the material presents the corresponding hue while revealing the background content.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct MaterialColorExample {
  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          // Replace $r('app.media.invert') with the image resource file you need.
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'tab1')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Green)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'tab2')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )
      }
      .barFloatingStyle({
        adaptToHandedness: true,
        maskHeight: 0,
        systemMaterial: new uiMaterial.ImmersiveMaterial(
          {
            style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
            // Set the material tinting color.
            materialColor: 'rgba(255, 0, 0, 0.2)',
          }
        )
      })
      .barOverlap(true)
      .height('100%')
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/poojLVmMQHS_ValV78jAtA/en-us_image_0000002828669093.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1594515C9B9837BA069FA609CEE54CE18852E3DBFF88AE8FAC592A55E860421)

#### Setting Interactive Effects for Immersive System Material

The immersive system material supports setting interactive deformation and lighting interaction feedback effects:

- Interactive deformation: Enable interactive deformation through interactive. When a component is pressed, it produces elastic deformation and automatically recovers after release, enhancing the visual feedback of interaction.
- Lighting interaction feedback: Enable lighting interaction feedback through lightEffect. When the user touches a component, a flowing light trail effect is produced. The effect is enabled when a valid object is passed to lightEffect, explicitly disabled when null is passed, and defaults to undefined when not passed, in which case the component's default effect is followed. The color field in the object customizes the flowing light color, with the default value Color.White.

The following example demonstrates the effects of interactive deformation and lighting interaction feedback in the balanced level of a high-computing-power device: After interactive is set to true and a lightEffect object is passed, pressing the component causes elastic deformation, and touching it with a finger produces a flowing light trail effect.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct MaterialInteractiveLightExample {
  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          // $r('app.media.invert') needs to be replaced with the image resource file you need.
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'tab1')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Green)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'tab2')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )
      }
      .barFloatingStyle({
        adaptToHandedness: true,
        maskHeight: 0,
        systemMaterial: new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
          // Enable interactive deformation.
          interactive: true,
          // Set the interactive point light effect to the default color.
          lightEffect: {},
        }),
      })
      .barOverlap(true)
      .height('100%')
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/GJ-5OdwKR_aErBaySxPOXA/en-us_image_0000002800269210.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=5629EE386A4690D918882F1BD10BB8ED31F6775080059A2734A6E2E4D67755F5)

#### Setting the Shadow Effect for Immersive System Material

The immersive system material has a built‑in shadow effect by default ([applyShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) is true). This default shadow takes precedence over the general [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) attribute, meaning that any custom shadow settings will not take effect when applyShadow is true. To use a custom shadow, set applyShadow to false and then configure the shadow attribute; the default shadow effect of the immersive system material will no longer be applied.

The following shows the effect of setting a custom shadow (for example, a pink shadow) after applyShadow is set to false. The example for high-computing-power device balance level is as follows:

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct CustomShadowExample {
  @Builder
  NavigationTitle() {
    Row() {
      Text('Title')
        .fontSize(20)
        .fontWeight(FontWeight.Bold)

      Column()
        .width(50)
        .height(50)
        .borderRadius(25)
        .justifyContent(FlexAlign.Center)
        .systemMaterial(new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
          applyShadow: false,
          interactive: true,
        }))
        .shadow({ radius: 100, color: Color.Pink })
    }
    .width('100%')
    .justifyContent(FlexAlign.SpaceBetween)
    .padding({ left: 50, right: 50, top: 20 })
  }

  build() {
    Column() {
      Navigation() {
        // Replace $r('app.media.invert') with the image resource file you need.
        Image($r('app.media.invert'))
          .width('100%')
          .height('100%')
          .objectFit(ImageFit.Cover)
      }
      .title({ builder: this.NavigationTitle, height: '100%' })
      // Replace $r('app.media.greyBackground') with the required image resource file.
      .backgroundImage($r('app.media.greyBackground'))
      .backgroundImageSize({ width: '100%', height: '100%' })
    }.width('100%').height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/0IGg_EN9RGqbTtwGEkkLxQ/en-us_image_0000002800109272.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBE926605F8DF548C3511AF1D7EBFB79CA1C48CFF5B86EEA095E3180AF0DD1E0)
