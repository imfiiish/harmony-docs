---
title: "Configuring the Tab Icon Bleed Style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-icon-bleed-substyle
fileName: ui-design-hds-tabs-icon-bleed-substyle
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Bottom Tab Bar"
updated: "2026-12-02 11:49:59"
---
# Configuring the Tab Icon Bleed Style

#### Use Case

The function of configuring the tab icon bleed style is available since version 6.0.0(20).

The [HdsTabs (bottom tab)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) container can be extended to support the tab icon bleed style. You can achieve a tab height that extends beyond the **tabBar** by setting the tab's attributes and adding a custom component with a bleed effect. A tab icon can extend beyond the container by a maximum height of 4 vp.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/WyKcnEDOSFWFbJ2CxpahMg/en-us_image_0000002828549653.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D6FF2B84F187475D0B2F23B71AA08904F597C96961243134653FE3918044708)

#### Constraints

The tab bar has been placed at the bottom of the container by setting **barPosition** to **BarPosition.End** and **vertical** to **false**.

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
  import { HdsTabs, HdsTabsAttribute, bleedIconStyle } from '@kit.UIDesignKit';
  ```
2. Create a level-1 container component. Then set the tab bar style for the **TabContent** child component of the **HdsTabs** component.
  ```
  @Entry
  @Component
  struct Index {
    build() {
      Stack() {
        HdsTabs() {
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Yellow)
          }
          .tabBar(bleedIconStyle(() => {
            this.tabBuilder()
          }))
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Blue)
          }
          .tabBar(this.tabBuilder())
        }
        .vertical(false)
        .barPosition(BarPosition.End)
      }
      .width('100%')
      .height('100%')
    }
  
    @Builder
    tabBuilder() {
      Column() {
        Image($r('app.media.startIcon'))
          .width(48)
          .height(48)
          .borderRadius(24)
      }
    }
  }
  ```
