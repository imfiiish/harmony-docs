---
title: "Configuring the Sidebar in Overlay Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-sidebar-overlay-mode
fileName: ui-design-sidebar-overlay-mode
lang: en
section: "Guides and API references > Guides > Application Framework > UI Design Kit > Sidebar Style"
updated: "2026-12-02 11:49:51"
---
# Configuring the Sidebar in Overlay Mode

#### Use Case

The function of configuring the sidebar in overlay mode is available since version 6.0.0(20).

The [HdsSideBar (side bar)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssidebar) component provides a sidebar container that can show and hide the sidebar and allows you to define a sidebar and a content area through child components. The sidebar is the first child component and can be shown or hidden as needed. The content area is the second child component. You can set [sideBarContainerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarcontainertype) to **SideBarContainerType.Overlay** to display the **HdsSideBar** component in overlay mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/CI7MYTQnRTWYWLgWIJI-dA/en-us_image_0000002800269692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C56A8B66E6339B74D5F138E579AF496F65B52D44845CCE3C8F590589B1DEFEA)

#### Development Procedure

1. Import required modules.
  ```
  import { HdsSideBar } from '@kit.UIDesignKit';
  ```
2. Configure the image.
  Place the image resource in **entry/src/main/resources/base/media**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/OV-p29n5QGSiV0B2x2ZZqw/en-us_image_0000002800109756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7C6CE459EB17114B25EDE41F222B856910E23F62BCB5A44CED3E0D6ACD47DF6)
3. Create the **HdsSideBar** component and set its **sideBarContainerType** to **SideBarContainerType.Overlay**.
  ```
  @Entry
  @ComponentV2
  struct Index {
    @Local isSideBarContainerMask: boolean = true;
    @Local blankHeight: number = 48;
    @Local isAutoHide: boolean = false;
    @Local isShowSidebar: boolean = true;
    @Local triggerValueReplace: number = 0;
    // Sidebar area on the left.
    @Builder
    SideBarPanelBuilder() {
      Column() {
        Blank().height(this.blankHeight)
        Text('HDSSideBar Menu 1')
          .fontSize(14)
        Text('HDSSideBar Menu 2')
          .fontSize(14)
      }
      .width('100%')
      .height('100%')
    }
    // Content area on the right.
    @Builder
    ContentPanelBuilder() {
      Column(){
        Blank().height(this.blankHeight)
        Image($r('app.media.view')) // **view** is a custom resource. You need to replace it with your local resource.
          .width('80%')
          .height('50%')
          .margin({ top: 8 })
          .padding({
            right: '16vp',
            left: '16vp',
            bottom: '16vp'
          })
          .borderRadius(8)
        Column() {
          Text('HDSSideBar content text1')
            .fontSize(14)
          Text('HDSSideBar content text2')
            .fontSize(14)
        }
        Button() {
          SymbolGlyph(this.isShowSidebar ? $r('sys.symbol.open_sidebar') : $r('sys.symbol.close_sidebar'))
            .fontWeight(FontWeight.Normal)
            .fontSize($r('sys.float.ohos_id_text_size_headline7'))
            .fontColor([$r('sys.color.ohos_id_color_titlebar_icon')])
            .hitTestBehavior(HitTestMode.None)
        }
        .id('side_bar_button')
        .backgroundColor($r('sys.color.ohos_id_color_button_normal'))
        .height(24)
        .width(24)
        .animation({ curve: Curve.Sharp, duration: 100 })
        .onClick(() => {
          this.isShowSidebar = !this.isShowSidebar;
        })
      }
    }
    @BuilderParam contentBuilder: () => void = this.ContentPanelBuilder
    @BuilderParam sideBarBuilder: () => void = this.SideBarPanelBuilder
    @Builder
    HDSSideBarBuilder() {
      HdsSideBar({
        sideBarPanelBuilder: (): void => {
          this.sideBarBuilder()
        },
        contentPanelBuilder: (): void => {
          this.contentBuilder()
        },
        autoHide: this.isAutoHide,
        contentAreaMask: this.isSideBarContainerMask,
        sideBarContainerType: SideBarContainerType.Overlay,
        isShowSideBar: this.isShowSidebar,
        $isShowSideBar: (isShowSidebar: boolean) => {
          this.isShowSidebar = !isShowSidebar
        },
      })
    }
    @Builder
    build() {
      Stack() {
        this.HDSSideBarBuilder()
      }
    }
  }
  ```
