---
title: "Point-Light Effect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-visual-effect-point-light
fileName: ui-design-visual-effect-point-light
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Visual Effects"
updated: "2026-12-02 11:49:51"
---
# Point-Light Effect

#### Use Case

The [point-light effect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdseffect#pointlight) is supported since version 6.0.0(20).

You can call the point light API to set a component's emission and illumination effects, making the component interaction experience more immersive.

#### Constraints

A component can be illuminated by a maximum of 12 light sources at the same time.

#### Development Procedure

1. Import required modules.
  ```
  import { hdsEffect } from '@kit.UIDesignKit';
  ```
2. Create a point-light effect. To configure the emission and illumination effects for a component, set the **sourceType** and **illuminatedType** attributes, respectively.
  The following code indicates that when the button in the center is tapped, a point-light effect is triggered, with repeated taps triggering different point-light effects.
  ```
  @Entry
  @Component
  struct Index {
    @State bloomValue: number = 0;
    @State index: number = 0;
    @State illuminatedType: hdsEffect.PointLightIlluminatedType = hdsEffect.PointLightIlluminatedType.NONE;
    @State buttonGradientState: hdsEffect.PressShadowType = hdsEffect.PressShadowType.NONE;
    @State lightIntensity: number = 10;
    @State types: hdsEffect.PointLightIlluminatedType[] =
      [hdsEffect.PointLightIlluminatedType.NONE, hdsEffect.PointLightIlluminatedType.BORDER,
        hdsEffect.PointLightIlluminatedType.CONTENT, hdsEffect.PointLightIlluminatedType.BORDER_CONTENT,
        hdsEffect.PointLightIlluminatedType.DEFAULT_FEATHERING_BORDER];
  
    build() {
      Flex({
        direction: FlexDirection.Column,
        justifyContent: FlexAlign.Center,
        alignItems: ItemAlign.Center,
      }) {
        // Vertical circulation.
        ForEach(Array<number>(4).fill(0), (row: number) => {
          Flex({
            direction: FlexDirection.Row,
            justifyContent: FlexAlign.Center,
            alignItems: ItemAlign.Center,
          }) {
            // Horizontal circulation.
            ForEach(Array<number>(4).fill(0), (col: number) => {
              Flex()
                .visualEffect(new hdsEffect.HdsEffectBuilder().pointLight({
                  illuminatedType: this.illuminatedType,
                }).buildEffect())
                .backgroundColor(0x808080)
                .size({ width: 60, height: 60 })
                .borderRadius(50)
                .margin({ top: 20, right: 10, left: 10 }) // Add margins.
            })
          }
          .width('100%') // Set the width of the **Row** component to 100%.
        })
  
        Flex({
          direction: FlexDirection.Row,
          justifyContent: FlexAlign.Center,
          alignItems: ItemAlign.Center,
        }) {
          Flex()
            .visualEffect(new hdsEffect.HdsEffectBuilder().pointLight({
              illuminatedType: this.illuminatedType,
            }).buildEffect())
            .backgroundColor(0x808080)
            .size({ width: 60, height: 60 })
            .borderRadius(50)
            .margin({ top: 20, right: 10, left: 10 })
  
          Button('Tap to glow')
            .size({ width: 140, height: 60 })
            .backgroundColor(0x808080)
            .fontColor(0xADD8E6)
            .visualEffect(new hdsEffect.HdsEffectBuilder()
              .pressShadow(this.buttonGradientState)
              .pointLight({
                options: {
                  color: Color.White,
                  intensity: this.lightIntensity,
                  height: 150
                }
              })
              .buildEffect())
            .onClick(() => {
              if (this.index <= 3) {
                this.index++;
                this.illuminatedType = this.types[this.index];
                this.buttonGradientState = hdsEffect.PressShadowType.BLEND_GRADIENT;
              }
              let message = 'NONE';
              if (this.illuminatedType == 1) {
                message = 'BORDER';
              } else if (this.illuminatedType == 2) {
                message = 'CONTENT';
              } else if (this.illuminatedType == 3) {
                message = 'BORDER_CONTENT';
              } else {
                message = 'DEFAULT_FEATHERING_BORDER';
              }
              this.getUIContext().getPromptAction().showToast({
                message: message,
                duration: 2000,
                bottom: '80%'
              });
            })
            .margin({ top: 20, right: 10, left: 10 })
  
          Flex()
            .visualEffect(new hdsEffect.HdsEffectBuilder().pointLight({
              illuminatedType: this.illuminatedType,
            }).buildEffect())
            .backgroundColor(0x808080)
            .size({ width: 60, height: 60 })
            .borderRadius(50)
            .margin({ top: 20, right: 10, left: 10 })
        }
        .width('100%') // Set the width of the **Row** component to 100%.
  
        ForEach(Array<number>(4).fill(0), (row: number) => {
          Flex({
            direction: FlexDirection.Row,
            justifyContent: FlexAlign.Center,
            alignItems: ItemAlign.Center,
          }) {
            // Horizontal circulation.
            ForEach(Array<number>(4).fill(0), (col: number) => {
              Flex()
                .visualEffect(new hdsEffect.HdsEffectBuilder().pointLight({
                  illuminatedType: this.illuminatedType,
                }).buildEffect())
                .backgroundColor(0x808080)
                .size({ width: 60, height: 60 })
                .borderRadius(50)
                .margin({ top: 20, right: 10, left: 10 })
            })
          }
          .width('100%') // Set the width of the **Row** component to 100%.
        })
      }
      .backgroundColor(Color.Black)
    }
  }
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/SZyMCd5RSEWBbPtzZrxCXQ/en-us_image_0000002828549661.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=49A0746758F49B27B7049610EBE88B46634D73D45E07F4F8B104FA2475034243)
