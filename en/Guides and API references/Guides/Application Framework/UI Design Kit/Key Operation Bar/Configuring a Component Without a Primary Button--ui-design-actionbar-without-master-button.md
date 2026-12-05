---
title: "Configuring a Component Without a Primary Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-actionbar-without-master-button
fileName: ui-design-actionbar-without-master-button
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Key Operation Bar"
updated: "2026-12-02 11:49:57"
---
# Configuring a Component Without a Primary Button

#### Use Case

The function of configuring a component without a primary button is available since version 6.0.0(20).

The [HdsActionBar (action bar)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsactionbar) component supports the multi-button style. If your app requires multiple buttons without any primary button or the effect to expand or collapse buttons, you can just configure the settings for the buttons on the left and right.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/OrBlV69aTWasWhbr-NdlMA/en-us_image_0000002800269702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=D80C3A7B1EDF67654A6DB5DBACD50D77CFC40F73EF16477996525E14981A3CC4)

#### Development Procedure

1. Import required modules.
  ```
  import { HdsActionBar, ActionBarButton } from '@kit.UIDesignKit'
  ```
2. Create **startButtons** (array of the buttons on the left of the primary button) and **endButtons** (array of the buttons on the right of the primary button), without any primary button or the effect to expand or collapse buttons.
  ```
  @Entry
  @ComponentV2
  struct Index {
  
    build() {
      Column() {
        HdsActionBar({
          startButtons: [new ActionBarButton({
            baseIcon: $r('sys.symbol.stopwatch_fill')
          }), new ActionBarButton({
            baseIcon: $r('sys.symbol.stopwatch_fill')
          })],
          endButtons: [new ActionBarButton({
            baseIcon: $r('sys.symbol.mic_fill')
          })]
        })
      }
      .width('100%')
      .height('100%')
      .backgroundColor(0xF1F3F5)
      .justifyContent(FlexAlign.Center)
      .alignItems(HorizontalAlign.Center)
    }
  }
  ```
