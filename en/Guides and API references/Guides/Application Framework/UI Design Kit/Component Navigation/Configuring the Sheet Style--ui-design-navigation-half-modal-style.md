---
title: "Configuring the Sheet Style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-navigation-half-modal-style
fileName: ui-design-navigation-half-modal-style
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Component Navigation"
updated: "2026-12-02 11:50:03"
---
# Configuring the Sheet Style

#### Use Case

The navigation component supports the sheet style and can blur the title bar under this style since version 6.0.0(20).

This is suitable for the scenario of using the navigation component in a sheet. You can set [HdsNavigationTitleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#hdsnavigationtitlemode) to **MODAL** to make this happen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/pM9mYABiShGmWBsffpP9Kw/en-us_image_0000002800269690.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C149170A8ED569ACFB3200EC86190692EA1E81D526876B1C327C5F98A099B09)

#### Development Procedure

1. Import required modules.
  ```
  // Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, refer to the "Modules to Import" section of the HdsNavigation reference document.
  import { IconStyleMode, HdsNavigationAttribute, HdsNavigation, HdsNavigationTitleMode } from '@kit.UIDesignKit';
  ```
2. Create a level-1 navigation component and set **titleMode** to **HdsNavigationTitleMode.MODAL** to implement the sheet style for the title bar.
  ```
  @Entry
  @Component
  struct SheetTransitionExample {
    @State isShow: boolean = false;
    scroller: Scroller = new Scroller();
  
    @Builder
    HdsNavigationBuilder() {
      HdsNavigation() {
        Scroll(this.scroller) {
          Image($r('app.media.scenery2'))
            .height('100%')
        }
        .clip(false) // Do not clip the area of child components that extend beyond the current component's bounds, so that the content area can be displayed below the title bar.
        .scrollBar(BarState.Off)
        .edgeEffect(EdgeEffect.Spring, { alwaysEnabled: true })
      }
      .titleBar({
        enableComponentSafeArea: true, // Set the title bar as a component-level safe area so that the content area can avoid the title bar.
        content: {
          title: {
            mainTitle: 'Wallpaper'
          },
          // Set the close button of **HdsNavigation**, which has the same specifications as the sheet button.
          menu: {
            value: [{
              content: {
                icon: $r('sys.symbol.xmark'),
                type: IconStyleMode.SMALL,
                action: () => {
                  this.isShow = false;
                }
              }
            }]
          }
        }
      })
      .titleMode(HdsNavigationTitleMode.MODAL) // Set the navigation title bar mode to sheet.
      .bindToScrollable([this.scroller]) // Bind the navigation component to the scrollable container component.
    }
  
    build() {
      Column({ space: 8 }) {
        Button('open modal')
          .onClick(() => {
            this.isShow = true;
          })
          .fontSize(20)
          .margin(10)
          .bindSheet($$this.isShow, this.HdsNavigationBuilder(), {
            detents: [SheetSize.MEDIUM, SheetSize.LARGE, 200],
            showClose: false, // The close button of sheet is canceled. You are advised to use the menu of **HdsNavigation** to configure the close button.
            enableFloatingDragBar: true
          })
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
