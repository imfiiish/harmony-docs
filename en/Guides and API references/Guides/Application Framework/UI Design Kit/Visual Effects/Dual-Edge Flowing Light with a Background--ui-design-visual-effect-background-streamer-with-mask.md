---
title: "Dual-Edge Flowing Light with a Background"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-visual-effect-background-streamer-with-mask
fileName: ui-design-visual-effect-background-streamer-with-mask
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Visual Effects"
updated: "2026-12-02 11:50:03"
---
# Dual-Edge Flowing Light with a Background

#### Use Case

The [dual-edge flowing light with a background](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hds-visual-component#hdsscenetype) is supported since version 6.0.0(20).

Your app can call the API provided by the common visual effect component **HdsVisualComponent** to configure the dual-edge flowing light with a background. You can define the starting and ending points and color effects for both sides, as well as the background color that overlays the flowing light. This is commonly applied to capsule components and screen-edge glows.

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsVisualComponentAttribute. For details, refer to the "Modules to Import" section of the HdsVisualComponent reference document.
  import {
    HdsVisualComponent,
    HdsVisualComponentAttribute,
    HdsSceneController,
    HdsSceneType
  } from '@kit.UIDesignKit';
  ```
2. Call the **HdsVisualComponent**, specify the scenario type as **DUAL_EDGE_FLOW_LIGHT_WITH_BACKGROUND_MASK**, and set scenario parameters.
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/qN_h9KfXRsOCCxaoE633cw/en-us_image_0000002828549665.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DA0546B41307B53F7491DABA162C830581C1320ABB829F25D5E6AAC357744A5)
