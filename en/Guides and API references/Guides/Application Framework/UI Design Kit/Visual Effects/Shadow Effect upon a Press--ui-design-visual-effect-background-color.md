---
title: "Shadow Effect upon a Press"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-visual-effect-background-color
fileName: ui-design-visual-effect-background-color
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Visual Effects"
updated: "2026-12-02 11:49:57"
---
# Shadow Effect upon a Press

#### Use Case

The [shadow effect upon a press](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdseffect#pressshadow) is supported since version 6.0.0(20).

Your app can call the API that implements the shadow effect upon a press to configure the background color change effect of a component when it is pressed.

#### Development Procedure

1. Import required modules.
  ```
  import { hdsEffect } from '@kit.UIDesignKit';
  ```
2. Create the shadow effect that takes effect upon a press.
  ```
  @Entry
  @Component
  struct PressShadowExample {
    @State buttonBlendState: hdsEffect.PressShadowType = hdsEffect.PressShadowType.NONE;
    @State buttonGradientState: hdsEffect.PressShadowType = hdsEffect.PressShadowType.NONE;
  
    build() {
      NavDestination() {
        Column({ space: 50 }) {
          Button('BLEND_WHITE', { buttonStyle: ButtonStyleMode.EMPHASIZED, role: ButtonRole.ERROR, stateEffect: false })
            .visualEffect(new hdsEffect.HdsEffectBuilder()
              .pressShadow(this.buttonBlendState)
              .buildEffect())
            .onTouch((event: TouchEvent) => {
              if (event.type === TouchType.Down) {
                this.buttonBlendState = hdsEffect.PressShadowType.BLEND_WHITE;
              } else if (event.type === TouchType.Up || event.type === TouchType.Cancel) {
                this.buttonBlendState = hdsEffect.PressShadowType.NONE;
              }
            })
  
          Button('GRADIENT', { buttonStyle: ButtonStyleMode.NORMAL, stateEffect: false })
            .visualEffect(new hdsEffect.HdsEffectBuilder()
              .pressShadow(this.buttonGradientState)
              .buildEffect())
            .onTouch((event: TouchEvent) => {
              if (event.type === TouchType.Down) {
                this.buttonGradientState = hdsEffect.PressShadowType.BLEND_GRADIENT;
              } else if (event.type === TouchType.Up || event.type === TouchType.Cancel) {
                this.buttonGradientState = hdsEffect.PressShadowType.NONE;
              }
            })
        }
        .height('70%')
        .justifyContent(FlexAlign.Center)
      }
      .width('100%')
      .height('100%')
      .title('Button example')
      .backgroundColor('#040404')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/t5rgp22XTNeAw9RW5JTWjQ/en-us_image_0000002828669589.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=41053B9367084B250926B319F43F8526832C63E8BDC9032F470396742863F3D6)
