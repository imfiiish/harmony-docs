---
title: "Setting the Tab Bar Floating Style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating
fileName: ui-design-hds-tabs-bar-floating
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Bottom Tab Bar"
updated: "2026-12-02 11:50:03"
---
# Setting the Tab Bar Floating Style

#### Use Case

Setting the tab bar floating style and the mini bar is available since version 6.1.0(23).

#### Tab Bar

The following figure shows the floating style of the tab bar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/6Ngd8N7rTYavvUUORhHWpw/en-us_image_0000002828549655.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=6125E193C82F858D6052C79087F565EDF0C7A1316E5942D66501C860A05C4FB8)

#### Mini Bar

The minibar is a new custom area, which has the same height as the tab bar and is horizontally aligned. The minibar can be expanded or collapsed.

The following figure shows the collapsed style of the minibar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/AN3d6wnKQ56QO8R372-Pgg/en-us_image_0000002828669583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=269C0FED1587E2BC18535F2E638E61D26A73A3A59B734D56337AC4265E9C415B)

The following figure shows the expanded style of the minibar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/jz0uw6YxRGGmX7bBUJoWwA/en-us_image_0000002800269700.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=A24DBAC6CCFE2C9F34657C388D6103881D847A6C9CA70700E28BEB6F7771C4BC)

#### Constraints

1. Layout position: Set barPosition to BarPosition.End and vertical to false to place the tab bar at the bottom of the container.
2. Overlay level: Set barOverlap to true so that the TabBar is displayed above the TabContent.
3. Style restrictions. Currently, only the following style configurations are supported:
  - BottomTabBarStyle (bottom tab style)
  - CustomBuilder (custom builder)

#### Development Procedure

1. Import required modules.
  ```
   // Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
   import { HdsTabs, HdsTabsAttribute, HdsTabsController, hdsMaterial } from '@kit.UIDesignKit';
  ```
2. Create an Hds level-1 container component, set the barFloatingStyle of the HdsTabs component, and set barOverlap to true, vertical to false, and barPosition to BarPosition.End to implement the floating style of the tab bar. If you set miniBar in barFloatingStyle, a mini bar can be implemented.
  ```
  @Entry
  @Component
  struct Index {
    // Initialize the **HdsTabs** controller.
    private controller: HdsTabsController = new HdsTabsController();
  
    @Builder
    miniBarBuilder() {
      Row() {
        Column() {
          Image($r('app.media.alarm_stop'))
            .width(40)
            .height(40)
            .borderRadius(40)
        }.width(48).height(48).justifyContent(FlexAlign.Center).margin({left: 4, right: 4})
  
        Text('Hello')
  
        Column() {
          Image($r('sys.media.ohos_ic_public_pause'))
            .width(40)
            .height(40)
            .borderRadius(40)
        }.width(48).height(48).justifyContent(FlexAlign.Center)
      }
    }
  
    build() {
      Column() {
        HdsTabs({ controller: this.controller }) {
          TabContent() {
            Scroll() {
              Column(){
                Image($r('app.media.ocean'))
                Image($r('app.media.desert'))
                Image($r('app.media.mountain'))
                Image($r('app.media.sunset'))
              }
            }
          }
          .tabBar(new BottomTabBarStyle($r('sys.media.ohos_ic_public_clock'), 'Green'))
  
          TabContent() {
            Image($r('app.media.ocean'))
          }
          .tabBar(new BottomTabBarStyle($r('sys.media.wifi_router_fill'), 'Blue'))
  
          TabContent() {
            Image($r('app.media.ocean'))
          }
          .tabBar(new BottomTabBarStyle($r('sys.media.ohos_ic_public_clock'), 'Yellow'))
        }
        // Set **barOverlap** to **true**, **vertical** to **false**, and **barPosition** to **BarPosition.End**.
        .barOverlap(true)
        .barPosition(BarPosition.End)
        .vertical(false)
        // Set the tab bar floating style.
        .barFloatingStyle({
          barWidth: { smallWidth: 200, mediumWidth: 300, largeWidth: 400 },
          barBottomMargin: 28,
          gradientMask: { maskColor: '#66F1F3F5', maskHeight: 92 },
          systemMaterialEffect: {
            materialType: hdsMaterial.MaterialType.IMMERSIVE,
            materialLevel: hdsMaterial.MaterialLevel.ADAPTIVE
          },
          // Set the mini bar. If the mini bar is not set, only the tab bar is available.
          miniBar: {
            miniBarBuilder: () => this.miniBarBuilder()
          }
        })
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
