---
title: "Setting Tab Bar Dividers"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-split-line
fileName: ui-design-hds-tabs-split-line
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Bottom Tab Bar"
updated: "2026-12-02 11:49:51"
---
# Setting Tab Bar Dividers

#### Use Case

The function of setting tab bar dividers is available since version 6.0.0(20).

The [HdsTabs (bottom tab)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) container component can be extended to support a tab area divider that can be permanently hidden, permanently visible, or displayed or hidden with motion. You can set the **HdsTabs** component's divider mode to make the divider always visible, always hidden, or to vanish when the content area scrolls 8 vp or more past the tab bar. Divider style customization is also supported.

| Always visible | Always hidden | Visible/Hidden with scrolling motion |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/nXVqLxH7QciQq5rbZRVCyg/en-us_image_0000002800109758.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=286AA61F105B2E63424B22375F5672EE9565344CF047DC5ADAC6F187EFF3BAFE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/ph3mKATnTjWlNMJ_9NYMRg/en-us_image_0000002828549651.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=2012E3456E1A4078EC54A496102A78D0DD6637FB2A2651263495AA7C26A584C1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/KEe1VLCETPCo66XJuG7gmg/en-us_image_0000002828669579.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=72F75E05AAB72AC809BE1D06C234A943939A1AB4A7A2DC68EC4A35F5D3C9C05A) |

#### Constraints

1. The tab bar has been placed at the bottom of the container and supports blur effects. That is, **barPosition** is set to **BarPosition.End**, **vertical** is set to **false**, and **barOverlap** is set to **true**.
2. If the tab area divider is configured as to display/hide with scrolling motion, only components that use common APIs for scrolling can support this functionality by default. For other types of components, you need to implement this functionality by yourself.
3. To support the effect of display/hiding with scrolling motion, the corresponding list scrolling controller needs to be bound to the **HdsTabs** controller.

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
  import { HdsTabs, HdsTabsController, DividerMode, HdsTabsAttribute } from '@kit.UIDesignKit';
  ```
2. Create an Hds level-1 container component and configure the divider style for buttons to support always visible, always hidden, and visible/hidden with scrolling motion.
  ```
   @Entry
   @Component
   struct Index {
     private controller: HdsTabsController = new HdsTabsController();
     private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8];
     @State mode: DividerMode = DividerMode.FOLLOW_SCROLL;
     listScroller0: ListScroller = new ListScroller();
     listScroller1: ListScroller = new ListScroller();
   
     aboutToAppear(): void {
       this.controller.bindScroller(0, this.listScroller0);
       this.controller.bindScroller(1, this.listScroller1);
     }
   
     aboutToDisappear(): void {
       this.controller.unbindScroller(this.listScroller0);
       this.controller.unbindScroller(this.listScroller1);
     }
   
     build() {
       Column() {
         Column() {
           Row() {
             Text('Split Line:')
               .width('20%')
             Button('Visible')
               .onClick(() => {
                 this.mode = DividerMode.VISIBLE;
               })
             Button('None')
               .onClick(() => {
                 this.mode = DividerMode.NONE;
               })
             Button('Follow Scroll')
               .onClick(() => {
                 this.mode = DividerMode.FOLLOW_SCROLL;
               })
           }
         }
         .justifyContent(FlexAlign.Center)
         .width('100%')
         .height('10%')
   
         HdsTabs({ controller: this.controller }) {
           TabContent() {
             this.ContentBuilder(this.listScroller0)
           }
           .tabBar({ icon: $r('app.media.startIcon'), text: 'Tab 1' })
   
           TabContent() {
             this.ContentBuilder(this.listScroller1)
           }
           .tabBar({ icon: $r('app.media.startIcon'), text: 'Tab 2' })
         }
         .barOverlap(true)
         .barPosition(BarPosition.End)
         .vertical(false)
         .divider({
           mode: this.mode,
           style: {
             color: Color.Black,
             strokeWidth: 1,
             startMargin: 0,
             endMargin: 0
           }
         })
         .width('100%')
         .height('90%')
       }
     }
   
     @Builder
     ContentBuilder(listScroller: Scroller) {
       List({ scroller: listScroller }) {
         ForEach(this.arr, (item: number) => {
           ListItem() {
             Text("item" + item)
               .height(96)
               .width('100%')
               .backgroundColor(item % 2 === 0 ? Color.Pink : Color.Yellow)
               .textAlign(TextAlign.Center)
           }
         }, (item: string) => item)
       }
       .width('100%')
       .height('100%')
     }
   }
  ```
