---
title: "Setting the Tab Bar Blur Style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-fuzzy-style
fileName: ui-design-hds-tabs-fuzzy-style
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Bottom Tab Bar"
updated: "2026-12-02 11:49:57"
---
# Setting the Tab Bar Blur Style

#### Use Case

The function of setting the tab bar blur style is available since version 6.0.0(20).

The [HdsTabs (bottom tab)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) container component supports setting the direct blur and gradient blur effects for the tab bar.

- Direct blur
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/A29UTcaYSpiUczOPjRUzfA/en-us_image_0000002800269696.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=82E3A6BF28CF4D8A4EF74B6405ABFA7F4CF4FF21BF5F5821D29E0FFC72003ECF)
- Gradient blur
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/yN688MI5TIKmdfeQyYoR_A/en-us_image_0000002800109760.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D3ADBD0DCC3FB634A85C0ECB9426F5F97732EC2B325AF1E6926704818B2660F)

#### Constraints

1. The tab bar has been placed at the bottom of the container by setting **barPosition** to **BarPosition.End** and **vertical** to **false**.
2. The **TabBar** is overlaid on top of the **TabContent** by setting **barOverlap** to **true**.
3. The value of **barBackgroundBlurStyle** for the **TabBar** is set to **BlurStyle.NONE**.

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
  import { HdsTabs, HdsTabsAttribute, HdsTabsController } from '@kit.UIDesignKit';
  ```
2. Create a level-1 container component. Then set the **barBackgroundStyle** attribute for the **HdsTabs** component to customize the color and height of the blur to implement gradient blur.
  1. If you use the barBackgroundBlurStyle attribute of the Tabs component to set the blur effect, the default blur effect of the HdsTabs component does not take effect.
  2. If you use the barBackgroundEffect attribute of the Tabs component to set the blur effect, the default blur effect of the HdsTabs component does not take effect.
  3. If you use the barBackgroundColor attribute of the Tabs component to set the background color, the default blur effect of the HdsTabs component applies only to the blur radius (80 vp).
  ```
  @Entry
  @Component
  struct Index {
    private controller: HdsTabsController = new HdsTabsController();
  
    build() {
      Column() {
        HdsTabs({ controller: this.controller }) {
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Pink)
          }
          .tabBar({ icon: $r('app.media.startIcon'), text: ' Tab 1' })
  
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Blue)
          }
          .tabBar({ icon: $r('app.media.startIcon'), text: ' Tab 2' })
        }
        .barOverlap(true)
        .barPosition(BarPosition.End)
        .vertical(false)
        .barBackgroundStyle({
          maskColor: Color.Yellow,
          maskHeight: 80
        })
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
