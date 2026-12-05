---
title: "Configuring a Component with a Primary Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-actionbar-main-buttons
fileName: ui-design-actionbar-main-buttons
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Key Operation Bar"
updated: "2026-12-02 11:49:51"
---
# Configuring a Component with a Primary Button

#### Use Case

The function of configuring a component with a primary button is available since version 6.0.0(20).

The [HdsActionBar (action bar)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsactionbar) component supports the multi-button style. If your app requires multiple buttons that expand from and collapse into a primary button, you can configure the primary button's settings.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/G2Cv1z9XTgmaUKo1nMlR8w/en-us_image_0000002828669585.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=642FD7BA105A7A72CE2B2D4E066C9EAB26E63EFDAE384CCF74D3F17C3BABCFC7)

#### Development Procedure

1. Import required modules.
  ```
  import { HdsActionBar, ActionBarButton, ActionBarStyle } from '@kit.UIDesignKit';
  ```
2. Create **startButtons** (array of the buttons on the left of the primary button), **endButtons** (array of the buttons on the right of the primary button), and **primaryButton** (primary button). Then set the initial value of **isExpand** to **true**, indicating that the **HdsActionBar** is expanded initially. Tapping the primary button will collapse the other buttons, and tapping it again will expand them.
  ```
  @Entry
  @ComponentV2
  struct Index {
    @Local isExpand: boolean = true;
  
    @Local isPrimaryIconChanged: boolean = false;
  
    @Local primaryHoverTips: ResourceStr = 'Start';
  
    build() {
      Column() {
        HdsActionBar({
          startButtons: [new ActionBarButton({
            baseIcon: $r('sys.symbol.stopwatch_fill')
          })],
          endButtons: [new ActionBarButton({
            baseIcon: $r('sys.symbol.mic_fill')
          })],
          primaryButton: new ActionBarButton({
            baseIcon: $r('sys.symbol.plus'),
            altIcon: $r('sys.symbol.play_fill'),
            onClick: () => {
              this.isExpand = !this.isExpand;
              this.isPrimaryIconChanged = !this.isPrimaryIconChanged;
              if (this.isPrimaryIconChanged) {
                this.primaryHoverTips = 'Pause';
              } else {
                this.primaryHoverTips = 'Start';
              }
            },
            hoverTips: this.primaryHoverTips
          }),
          actionBarStyle: new ActionBarStyle({
            isPrimaryIconChanged: this.isPrimaryIconChanged
          }),
          isExpand: this.isExpand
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
