---
title: "背景流光"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-visual-effect-background-streamer
fileName: ui-design-visual-effect-background-streamer
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > UI Design Kit（UI设计套件） > 视效"
updated: "2026-11-30 07:10:02"
---
# 背景流光

#### 场景介绍

从6.0.0(20)版本开始，新增支持[背景流光](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdseffect#effecttype)。

通过背景流光接口可以设置组件的背景流动发光效果，并且可以设置背景色及渐变背景色，常用于全屏幕背景流光等。

#### 开发步骤

1. 导入模块。
  ```
  import { hdsEffect } from '@kit.UIDesignKit';
  ```
2. 设置背景流光效果。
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/MxQ9FRrsTJKjjuaJCr35Ww/zh-cn_image_0000002797992042.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FD062CC50BC06B13A19C948743BD560C5F556FA871AEA0DF0522B7404E91A27)
