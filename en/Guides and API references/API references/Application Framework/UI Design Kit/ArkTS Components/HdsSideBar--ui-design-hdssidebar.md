---
title: "HdsSideBar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssidebar
fileName: ui-design-hdssidebar
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:37"
---
# HdsSideBar

This module provides a sidebar container that can be displayed or hidden, allowing you to customize the sidebar and content area.

**Start version**: 6.0.0(20)

#### Modules to Import

```
import { HdsSideBar } from '@kit.UIDesignKit';
```

#### API

HdsSideBar({contentAreaMask?: boolean, isShowSideBar?: boolean, $isShowSideBar?: Callback<boolean>, minSideBarWidth?: Length, maxSideBarWidth?: Length, minContentWidth?: Length, sideBarColor?: ResourceColor, contentColor?: ResourceColor, sideBarWidth?: Length, autoHide?: boolean, isSideBarBlur?: boolean, sideBarPosition?: sideBarPosition, onChange?: Callback<boolean>, sideBarPanelBuilder: CustomBuilder, contentPanelBuilder: CustomBuilder, sideBarContainerType?: SideBarContainerType})

**Decorator type**: @ComponentV2

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| contentAreaMask | boolean | No | @Param | Indicates whether to add an overlay to the content area when the sidebar of the **HdsSideBar** component is displayed in a floating manner. **true**: yes **false**: no The default value is **true**. |
| isShowSideBar | boolean | No | @Param | Indicates whether to display the sidebar of the **HdsSideBar** component. **true**: yes **false**: no The default value is **true**. |
| $isShowSideBar | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<boolean> | No | @Event | Callback for whether to display the sidebar after a sidebar control button of the **HdsSideBar** component is tapped. |
| minSideBarWidth | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | @Param | Minimum sidebar width of the **HdsSideBar** component. The default value is 200 vp. |
| maxSideBarWidth | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | @Param | Maximum sidebar width of the **HdsSideBar** component. The default value is 280 vp. |
| minContentWidth | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | @Param | Minimum content area width of the **HdsSideBar** component. The default value is 360 vp. |
| sideBarColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | @Param | Sidebar background color of the **HdsSideBar** component. The default value is **Color.Transparent**. |
| contentColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | @Param | Content area background color of the **HdsSideBar** component. The default value is **Color.Transparent**. |
| sideBarWidth | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | @Param | Sidebar width of the **HdsSideBar** component. The default value is 240 vp. |
| autoHide | boolean | No | @Param | Indicates whether to automatically hide the sidebar of the **HdsSideBar** component when it is dragged to be smaller than the minimum width. **true**: yes **false**: no The default value is **true**. |
| isSideBarBlur | boolean | No | @Param | Indicates whether to apply a blur effect to the sidebar of the **HdsSideBar** component when the window gains focus. **true**: yes. The sidebar is blurred only when the window gains focus. **false**: no The default value is **true**. |
| sideBarPosition | [SideBarPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarposition9) | No | @Param | Sidebar position of the **HdsSideBar** component. The default value is **SideBarPosition.Start**, indicating that the sidebar is on the left side of the container. |
| onChange | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<boolean> | No | @Param | Triggered when the status of the sidebar of the **HdsSideBar** component switches between visible and hidden. Callback trigger conditions: 1. The value of the **isShowSideBar** attribute changes. 2. The adaptation of the **isShowSideBar** attribute changes. 3. **autoHide** is triggered upon divider dragging. The options are **true** (visible) and **false** (hidden). |
| sideBarPanelBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | @Require @BuilderParam | Sidebar child component of the **HdsSideBar** component. |
| contentPanelBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | @Require @BuilderParam | Content area child component of the **HdsSideBar** component. |
| sideBarContainerType | [SideBarContainerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarcontainertype) | No | @Param | Sidebar display type of the **HdsSideBar** component. The default value is **SideBarContainerType.AUTO**, indicating that the sidebar is nested in the component and displayed side by side with the content area. |

#### build

build(): void

Default constructor of a struct. This method cannot be directly called.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.UIDesign.HDSPattern.Standard

**Start version**: 6.0.0(20)

#### Example

The **HdsSideBar** component provides a sidebar container that can be displayed or hidden, allowing you to customize the sidebar and content area.

```
import { HdsSideBar } from '@kit.UIDesignKit';

@Entry
@ComponentV2
struct Index {
  @Local isShowSidebar: boolean = true;

  // Sidebar area on the left.
  @Builder
  SideBarPanelBuilder() {
    Column() {
      Text('Sidebar area on the left')
    }
    .width('100%')
    .height('100%')
    .margin(40)
  }

  // Content area on the right.
  @Builder
  ContentPanelBuilder() {
    Text('Content area on the right')
      .margin(40)
  }

  @BuilderParam contentBuilder: () => void = this.ContentPanelBuilder
  @BuilderParam sideBarBuilder: () => void = this.SideBarPanelBuilder

  @Builder
  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Button() {
        SymbolGlyph(this.isShowSidebar ? $r('sys.symbol.open_sidebar') : $r('sys.symbol.close_sidebar'))
          .fontWeight(FontWeight.Normal)
          .fontSize($r('sys.float.ohos_id_text_size_headline7'))
          .fontColor([$r('sys.color.ohos_id_color_titlebar_icon')])
          .hitTestBehavior(HitTestMode.None)
      }
      .id('side_bar_button')
      .backgroundColor($r('sys.color.ohos_id_color_button_normal'))
      .height(30)
      .width(30)
      .onClick(() => {
        this.isShowSidebar = !this.isShowSidebar;
      })
      .zIndex(1)
      .margin({ top: 10, left: 10 })

      HdsSideBar({
        sideBarPanelBuilder: (): void => {
          this.sideBarBuilder()
        },
        contentPanelBuilder: (): void => {
          this.contentBuilder()
        },
        sideBarContainerType: SideBarContainerType.Overlay,
        maxSideBarWidth: 100,
        isShowSideBar: this.isShowSidebar,
        $isShowSideBar: (isShowSidebar: boolean) => {
          this.isShowSidebar = !isShowSidebar
        },
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/EYJGvoZuQ1yeIMo9Mvtpew/en-us_image_0000002800111990.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=96D1777FFDD2E6304D74656204CD5D820E3FD14162E4012BAA47E89D3B1865A4)
