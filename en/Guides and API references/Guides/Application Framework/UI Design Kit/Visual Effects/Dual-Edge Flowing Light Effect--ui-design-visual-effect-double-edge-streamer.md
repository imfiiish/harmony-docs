---
title: "Dual-Edge Flowing Light Effect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-visual-effect-double-edge-streamer
fileName: ui-design-visual-effect-double-edge-streamer
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Visual Effects"
updated: "2026-12-02 11:49:59"
---
# Dual-Edge Flowing Light Effect

#### Use Case

The [dual-edge flowing light effect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdseffect#effecttype) is supported since version 6.0.0(20).

Your app can call the API that implements the dual-edge flowing light effect to configure glowing effects on a component's edges. You can define the starting and ending points and color effects for both sides. This is commonly applied to capsule components and screen-edge glows.

#### Development Procedure

1. Import required modules.
  ```
  import { hdsEffect } from '@kit.UIDesignKit';
  ```
2. Configure the dual-edge flowing light effect.
  ```
  @Entry
  @Component
  struct Index {
    @State controller: hdsEffect.ShaderEffectController = new hdsEffect.ShaderEffectController();
  
    build() {
      Column() {
        Stack() {
        }
        .visualEffect(new hdsEffect.HdsEffectBuilder()
          .shaderEffect({
            effectType: hdsEffect.EffectType.DUAL_EDGE_FLOW_LIGHT,
            animation: {
              duration: 4000,
              iterations: -1,
              autoPlay: true,
              onFinish: () => {
                console.info('Succeeded in finishing');
              }
            },
            controller: this.controller,
            params: {
              firstEdgeFlowLight: {
                startPos: 0,
                endPos: 1.0,
                color: '#1AD0F1',
              },
              secondEdgeFlowLight: {
                startPos: 0.5,
                endPos: 1.5,
                color: '#FFA4E5',
              }
            }
          })
          .buildEffect())
        .width(200)
        .borderRadius('50%')
        .clip(true)
        .height(200)
        .backgroundColor('#383838')
      }
      .justifyContent(FlexAlign.Center)
      .backgroundColor(Color.Black)
      .width('100%')
      .height('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/T76xIuqcSwmJr97l6_nDvQ/en-us_image_0000002800269706.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=883560843EABAC1CCD082628DC6F2AE58A3941A6586A22D2483142451E8540FE)
