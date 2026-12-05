---
title: "Background Flowing Light Effect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-visual-effect-background-streamer
fileName: ui-design-visual-effect-background-streamer
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Visual Effects"
updated: "2026-12-02 11:50:02"
---
# Background Flowing Light Effect

#### Use Case

The [background flowing light effect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdseffect#effecttype) is supported since version 6.0.0(20).

Your app can call the background flowing light effect API to configure the animated background glow effect for a component. You can set the background color before and after the gradient change. This is commonly applied to full-screen background flowing light effects.

#### Development Procedure

1. Import required modules.
  ```
  import { hdsEffect } from '@kit.UIDesignKit';
  ```
2. Configure the background flowing light effect.
  ```
  @Entry
  @Component
  struct UVFlowLight {
    @State controller: hdsEffect.ShaderEffectController = new hdsEffect.ShaderEffectController();
  
    build() {
      Stack() {
      }
      .visualEffect(new hdsEffect.HdsEffectBuilder()
        .shaderEffect({
          effectType: hdsEffect.EffectType.UV_BACKGROUND_FLOW_LIGHT,
          animation: {
            duration: 10000,
            iterations: -1,
            autoPlay: true,
            onFinish: ()=> {
              console.info('Succeeded in finishing');
            }
          },
          controller: this.controller
        })
        .buildEffect())
      .width('100%')
      .height('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/DnS5wh4cSoWqvkSk58AF8A/en-us_image_0000002800109770.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=B769E58A1BB5B7990C14D261EE9D08D2AB3AC560225D947B4F288DA9612F14E9)
