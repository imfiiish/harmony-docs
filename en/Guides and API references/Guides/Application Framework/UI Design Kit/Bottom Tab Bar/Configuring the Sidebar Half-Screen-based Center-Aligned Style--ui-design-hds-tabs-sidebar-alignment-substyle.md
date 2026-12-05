---
title: "Configuring the Sidebar Half-Screen-based Center-Aligned Style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-sidebar-alignment-substyle
fileName: ui-design-hds-tabs-sidebar-alignment-substyle
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Bottom Tab Bar"
updated: "2026-12-02 11:50:02"
---
# Configuring the Sidebar Half-Screen-based Center-Aligned Style

#### Use Case

The function of configuring the sidebar half-screen-based center-aligned style is available since version 6.0.0(20).

The [HdsTabs (bottom tab)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) container component supports a half-screen-based center-aligned sidebar layout. If tabs are arranged horizontally and the tab bar height is not defined, the default height 48 vp is used. If tabs are arranged vertically, the default width of the tab bar is 96 vp. Setting **barHeight** to a fixed value prevents the tab bar from extending beyond the bottom safe area. When **bottom** is set to **0** or is not explicitly set under **safeAreaPadding**, the tab bar is allowed to extend beyond the bottom safe area.

- Half-screen-based center alignment
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/kg3Jw8D8TfyiYQpBxsLvpw/en-us_image_0000002828669581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=48BDAE2908E3473F723D18C083503BE048D7CD75FC1CC054E972F3E391AE1F21)
- Default horizontal and vertical layouts
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/60Rd8xfjRkuLmyJ8oxmB8Q/en-us_image_0000002800269698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=7473696BF735C97B36BD580DE1A1CE71E78EDA785DE230036E3FA5F196F2CD09)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/WtRi9wZ3RZaStOpEfBXZ-A/en-us_image_0000002800109762.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9953E46F4A2C340617B5F2F13EEAA09305C2CB955C695C79020D5EF18E562F8)

#### Constraints

1. The tab bar is placed at the sidebar of the container and **vertical** is set to **true**.
2. The tab bar uses **BottomTabBarStyle**.

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
  import { HdsTabs, ExtendBarMode, HdsTabsAttribute, HdsBarMode } from '@kit.UIDesignKit';
  ```
2. Create a level-1 container component. Then set **barMode** to **ExtendBarMode.HALF_SCREEN_FIXED** for the **HdsTabs** component, and configure that the total height of all tabs is one fourth of the height of the **HdsTabs** component and the tabs are in the middle of a half screen.
  ```
   @Entry
   @Component
   struct Index {
     @State isVertical: boolean = false;
     @State barMode: HdsBarMode = ExtendBarMode.HALF_SCREEN_FIXED
  
     build() {
       Column() {
         Column() {
           Row() {
             Button('verticalChange')
               .onClick(() => {
                 this.isVertical = !this.isVertical;
               })
           }
           Row() {
             Button('HALF_SCREEN_FIXED')
               .onClick(() => {
                 this.barMode = ExtendBarMode.HALF_SCREEN_FIXED
               })
             Button('Fixed')
               .onClick(() => {
                 this.barMode = BarMode.Fixed
               })
             Button('Scrollable')
               .onClick(() => {
                 this.barMode = BarMode.Scrollable
               })
           }
         }
         .margin({ top: 20 })
         .width('100%')
         .height('20%')
         HdsTabs({ barPosition: BarPosition.End }) {
           TabContent() {
             Column().width('100%').height('100%').backgroundColor(Color.Yellow)
           }
           .tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'Yellow'))
           TabContent() {
             Column().width('100%').height('100%').backgroundColor(Color.Blue)
           }
           .tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'Blue'))
           TabContent() {
             Column().width('100%').height('100%').backgroundColor(Color.Pink)
           }
           .tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'Pink'))
         }
         .vertical(this.isVertical)
         .barMode(this.barMode)
         .width('100%')
         .height('80%')
       }
       .width('100%')
       .height('100%')
     }
   }
  ```
