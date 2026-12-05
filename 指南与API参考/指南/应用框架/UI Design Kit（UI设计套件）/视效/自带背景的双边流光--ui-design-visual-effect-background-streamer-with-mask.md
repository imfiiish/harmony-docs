---
title: "自带背景的双边流光"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-visual-effect-background-streamer-with-mask
fileName: ui-design-visual-effect-background-streamer-with-mask
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > UI Design Kit（UI设计套件） > 视效"
updated: "2026-11-30 07:10:06"
---
# 自带背景的双边流光

#### 场景介绍

从6.0.0(20)版本开始，新增支持[自带背景的双边流光](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hds-visual-component#hdsscenetype)。

通过通用视效组件HdsVisualComponent提供的自带背景的双边流光效果场景接口，支持设置两条边缘流光的起始、终止位置、边缘颜色效果以及与流光相叠加的背景板颜色，用于胶囊组件、屏幕边缘发光等。

#### 开发步骤

1. 导入模块。
  ```
  // 从6.0.2(22)版本开始，无需手动导入HdsVisualComponentAttribute。具体请参考HdsVisualComponent的导入模块说明。
  import {
    HdsVisualComponent,
    HdsVisualComponentAttribute,
    HdsSceneController,
    HdsSceneType
  } from '@kit.UIDesignKit';
  ```
2. 使用HdsVisualComponent组件，指定场景类型为DUAL_EDGE_FLOW_LIGHT_WITH_BACKGROUND_MASK，并且设置场景参数。
  ```
  @Entry
  @Component
  struct EdgeFlowLightVisualComponent {
    @State sceneController: HdsSceneController = new HdsSceneController()
      .setSceneParams({
        backgroundMaskColors: [Color.Green, Color.Red],
        firstEdgeFlowLight: {
          startPos: 0,
          endPos: 0.5,
          color: Color.Red
        },
        secondEdgeFlowLight: {
          startPos: 0,
          endPos: -0.5,
          color: Color.Green
        }
      })
  
    build() {
      Stack() {
        HdsVisualComponent()
          .scene(HdsSceneType.DUAL_EDGE_FLOW_LIGHT_WITH_BACKGROUND_MASK, this.sceneController, () => {
            console.info('Succeeded in finishing');
          })
          .width('100%')
          .height('50%')
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/gMooocvcTA2CgLccraX_6A/zh-cn_image_0000002826631911.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2FF732E0AEFAD51B5EB18DA172576D46722136397FFFE0DFCC06853316DD369)
