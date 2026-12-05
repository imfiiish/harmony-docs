---
title: "Page Layouts"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout
fileName: bpta-multi-device-page-layout
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Responsive UI Layout"
updated: "2026-11-23 13:50:37"
---
# Page Layouts

HarmonyOS provides responsive layouts to help you easily build app UIs that adapt to different devices based on the concept of "one-time development for multi-device deployment". The system uses a unified UI framework and responsive layout capabilities—[breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301) and [grids](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)—to adapt app pages to various devices such as smartphones, foldable phones, tablets, and PCs via differentiated code.

Responsive layouts include the [repetition layout](#section381193213517), [split-view layout](#section11897247142110), [orientation layout](#section454920411796), and [indentation layout](#section74801750591).

This topic uses typical page layout examples to show UI display effect at different horizontal breakpoints, and walks you through the implementation solutions on multiple devices, covering smartphones, foldable phones, tablets, and PC, to help you efficiently develop layouts across devices.

| Responsive Layout | Layout Example | Typical Scenario | Implementation |
| --- | --- | --- | --- |
| [Repetition layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449#section198611812185) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/46yHOO75QyyT01XwFMlAIg/en-us_image_0000002824004755.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=49F2961416D1942635AE678C4B513B799F4F9EFC2AFEC7C36B0EB6124C2F2F7A) | List layout | **List** component + breakpoints |
| Waterfall layout | **WaterFlow** component + breakpoints |  |  |
| Carousel layout | **Swiper** component + breakpoints |  |  |
| Grid layout | **Grid** component + breakpoints |  |  |
| [Split-view layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449#section20649152191817) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/DakYKqn1Q0u5NCgvnnZf5w/en-us_image_0000002824004785.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=43AFE55F27DD2C79D6C3EE5D0C0D2168500293191E630853CCD4646C054F8A6D) | Sidebar layout | **SideBarContainer** component + breakpoints |
| Single/Dual-column layout | **Navigation** component + breakpoints |  |  |
| Triple-column layout | **SideBarContainer** component + **Navigation** component + breakpoints |  |  |
| [Orientation layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449#section114691379188) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/85TKg-fTQYSWLDZ2GRdkxw/en-us_image_0000002823964749.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9743B92A646B213CD97153EE04C2B46C3C0B60E6A8BB53C9B8C42351C31B5C9A) | Image-text combined layout | **GridRow** or **GridCol** component + breakpoints + grids |
| Bottom/Side navigation layout | **Tabs** component + breakpoints |  |  |
| [Indentation layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449#section19655124713115) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/utcqOGL7SDerF38Mjxt-XA/en-us_image_0000002795404798.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=413E45B3765D18E8FD1C057D87D4BF9AB9EA5A69D2407F7C8D96338C8FF4AE3F) | Single-column list layout | **GridRow** or **GridCol** component + breakpoints + grids |

#### Repetition Layout

A repetition layout is used when there's enough space to repeat the same or similar structures, components, or arrangement modes, which enhances user experience by displaying more content and keeping visuals consistent. Typical repetition layouts include the list, waterfall, carousel, and grid layouts.

#### List Layout

The list layout adjusts the number of columns depending on the horizontal breakpoints.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | Single-column list Row spacing: 8 vp | Dual-column list Column spacing: 12 vp Row spacing: 12 vp | Triple-column list Column spacing: 12 vp Row spacing: 16 vp |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/hl_EYg2gTByeY6-pU3DhhA/en-us_image_0000002823964803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DA0117D1B95FD4F3E85F87DEB1E978A1098692C2A0A9D6F3313C0182D6B5AF6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/2IGRpJCdS8W7D9Af7K7Ehw/en-us_image_0000002795564678.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0503F3A13865EDDEFBF9F1E2081CD70FE3EC9FBEF3E9C0D03ECA81F4F2719D5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/nWzm5Ob1TaeFn8nNQsINNQ/en-us_image_0000002795404820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8237F4B8D9814391394B6081A874BDB598AAD61CE1321DAE06902136726E4BC2) |

**Implementation**

Set the **lanes** and **space** attributes of the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

```
List({
  space: new WidthBreakpointType(8, 12, 16, 16).getValue(this.mainWindowInfo.widthBp),
  scroller: this.listScroller
}) {
  // ...
}
.scrollBar(BarState.Off)
.lanes(new WidthBreakpointType(1, 2, 3, 3).getValue(this.mainWindowInfo.widthBp), 12)
```

#### Waterfall Layout

The waterfall layout adjusts the number of columns depending on the horizontal breakpoints.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | Dual-column layout | Triple-column layout | Quad-column layout |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/oD-mzVxISg-bHK6bEz8ITg/en-us_image_0000002795564684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9AFA3D7CE34DD12170C026A9968D9495CD1BA692DA6844AF34A29BF0771B3AB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/oWe8GIc4SEmteE3n8IhNug/en-us_image_0000002823964787.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=671EE9F201827B1EE9D6B57D1758F4A6334EEB4293B3457B30D3C710682EED2B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/GwNYGMgzQ2SS4EjXT9EInQ/en-us_image_0000002795404816.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FEB6B0E9132883795C21FEDF8432EAD5DF7AF93B6A775D141C55364D4468A21) |

**Implementation**

Set the **columnsTemplate** attribute of the [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

```
WaterFlow() {
  LazyForEach(this.dataSource, (item: number, index: number) => {
    FlowItem() {
      Row() {}
      .width('100%')
      .height('100%')
      .borderRadius(16)
      .backgroundColor($r('app.color.common_background'))
    }
    .width('100%')
    .height(this.itemHeightArray[index])
  }, (item: number, index: number) => JSON.stringify(item) + index)
}
.columnsTemplate(`repeat(${new WidthBreakpointType(2, 3, 4, 4).getValue(this.mainWindowInfo.widthBp)}, 1fr)`)
.columnsGap(12)
.rowsGap(12)
.width('100%')
```

#### Carousel Layout

The carousel layout adjusts the number of elements displayed in the viewport depending on the horizontal breakpoints.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | One element is displayed. There are no left and right margins. A dot-style navigation point indicator is displayed. | Two elements are displayed. The left and right margins are both 12 vp. No dot-style navigation point indicator is displayed. | Three elements are displayed. The left and right margins are both 64 vp. No dot-style navigation point indicator is displayed. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/NzXuR-hiQJamltdtP9kxYw/en-us_image_0000002823964757.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A73843B39AA81672055E7C6F055BC9201438AEE45A254A1AE7880F604CB840B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/PI3O14VRRZK-dVryYbW9nw/en-us_image_0000002795564702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A689031931F0B0452DAA7E58D759C4D8570D8843F133DE09F6488ED743FEFAE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/iq-dDRJrQrmqD9Xft3i22g/en-us_image_0000002823964731.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC363B4467D9C8305F103279C2DFB5E986560083AD022A4638A1C4CBD2A63982) |

**Implementation**

Set the **displayCount**, **prevMargin**, **nextMargin**, and **indicator** attributes of the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

```
Swiper() {
  // ...
}
.displayCount(new WidthBreakpointType(1, 2, 3, 3).getValue(this.mainWindowInfo.widthBp))
// Setting the navigation point Style of the swiper.
.indicator(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM ? Indicator.dot()
  .itemWidth(6)
  .itemHeight(6)
  .selectedItemWidth(12)
  .selectedItemHeight(6)
  .color($r('app.color.indicator_color'))
  .selectedColor(Color.White) : false
)
// The sizes of the front and rear banners on the MD and LG devices are different.
.prevMargin(new WidthBreakpointType(0, 12, 64, 64).getValue(this.mainWindowInfo.widthBp))
.nextMargin(new WidthBreakpointType(0, 12, 64, 64).getValue(this.mainWindowInfo.widthBp))
```

#### Grid Layout

The grid layout adjusts the number of columns and rows depending on the horizontal breakpoints.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | 2-row and 2-column grid | 2-row and 3-column grid | 2-row and 4-column grid |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/LntUWIfWTFOTBgVIZntgiQ/en-us_image_0000002795404804.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DFD732A7EA22CC9ED50664690FE50AF94FB904252745ABDCEAD1C6DABAD0F7D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/ZB5W1XPOSUGmZYdnJW-Bkg/en-us_image_0000002795404802.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABE09EF4BE89E62FB37AACAB90F2B2F1E2E6E8A5F1FA9D73EB898A70605FFFF8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/KrQ6dmdCT6SBcmHwdT2K2Q/en-us_image_0000002795404810.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6699D486B8D73B51FFA557B4E24B8B124878E0F1DFA1DFE95B8E36795603C9AA) |

The grid layout divides a container into a regular grid by row and column. Each child component is strictly aligned for equal distribution and proportion. For details, see [Creating a Grid (Grid/GridItem)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-grid). The waterfall layout allows you to customize the heights of child components without the need of alignment, which is ideal for displaying content with different heights. For details, see [Creating a Waterfall Flow (WaterFlow)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-waterflow).

**Implementation**

Set the **columnsTemplate** attribute of the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component at different horizontal breakpoints to achieve the desired effect. If the number of rows of the **Grid** component is not set, the number of rows is equal to the number of displayed elements divided by the number of columns. For details about other layout modes of the **Grid** component, see [rowsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#rowstemplate).

**Sample code**

```
@Component
export struct GridView {
  @ObjectLink mainWindowInfo: WindowInfo;
  // ...

  build() {
    Scroll() {
      Column() {
        // ...
        Grid() {
          // ...
        }
        .width('100%')
        .columnsTemplate(`repeat(${new WidthBreakpointType(2, 3, 4, 4).getValue(this.mainWindowInfo.widthBp)}, 1fr)`)
        .columnsGap(12)
        .rowsGap(12)
      }
      // ...
    }
    // ...
  }
}
```

#### Split-View Layout

A split-view layout is used when there's enough space to split a window into two or three columns to display multiple types of content. Typical split-view layouts include the sidebar, single/dual-column, and triple-column layouts.

#### Sidebar Layout

The sidebar layout hides or displays the sidebar depending on the horizontal breakpoints. It creates a dual-column layout when the sidebar is visible.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | The sidebar is hidden by default. The sidebar is overlaid on top of the content area. The sidebar width is 80%. | The sidebar is displayed by default. The sidebar and content area are displayed in parallel. The sidebar width is 50%. | The sidebar is displayed by default. The sidebar and content area are displayed in parallel. The sidebar width is 40%. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/JOSzIavZQf-kFebEsShW_g/en-us_image_0000002823964799.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A955ABCA28BB12BC3C8817B8B0D757FA1C34D339C1CA1932420CC88DA608CFC4)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/xhgxbY6fTXugAaWLRGX-FA/en-us_image_0000002795564764.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E01767936A2C03AA823F87A9C5ECA7D96B096A8528D66CC334BFAD3D50175B47) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/JgOhfIE1TD22rO4yVMRFrw/en-us_image_0000002823964739.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=87E4D3B129B2DD13BE6E764E5C7D5443FEE70C9C38D953ABD27F46CD8478983D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/zMduIn46QeKP-__4sbivdw/en-us_image_0000002795404740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BE30CD2B525380EB9F4A85A555ED1CF70FB5DFBAAFA641062BEE7A2D77F2939) |

**Implementation**

Set the **showSideBar** and **sideBarWidth** attributes of the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

```
SideBarContainer(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM ? SideBarContainerType.Overlay :
  SideBarContainerType.Embed) {
  Column() {
    // ...
  }
  .backgroundColor($r('app.color.common_background'))

  Column() {
    // ...
  }
  .backgroundColor('#FDBFFC')
  .padding({
    top: this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.height) + 12,
    bottom: this.getUIContext().px2vp(this.mainWindowInfo.avoidNavigationIndicator?.bottomRect.height),
    left: 16,
    right: 16
  })
}
.showSideBar(this.isShowingSidebar)
.sideBarWidth(new WidthBreakpointType('80%', '50%', '40%', '40%').getValue(this.mainWindowInfo.widthBp))
.controlButton({ top: this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.height) + 12 })
```

#### Single- and Dual-Column

The single/dual-column layout adjusts the display mode of the navigation bar depending on the horizontal breakpoints. It creates a dual-column design when the navigation bar and content area are displayed in different columns.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | The navigation bar and content area are displayed in a single column. | When the device width is greater than or equal to 600 vp and the aspect ratio is less than 1.2, the navigation bar and content area are displayed in two separate columns. The recommended ratio of the navigation bar to the content area is 1:1. | When the device width is greater than or equal to 600 vp and the aspect ratio is less than 1.2, the navigation bar and content area are displayed in two separate columns. The recommended ratio of the navigation bar to the content area is 1:2. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/qWp5afKrQ1OL0rlFrc3i_A/en-us_image_0000002823964797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AE48A94526D8529352D6F03D978F09B146ECA60B94A7E6DDE30B8D645C6ADE0)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/H-EDOTW8QZqTGYIRzZvraQ/en-us_image_0000002824004773.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAF5DB0FA35DD109AFCADF53C1C9D16154166FC2D78D3F2ECE5B3525689AE888) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/EdITaU9iRfW52DuhHn4tyQ/en-us_image_0000002823964809.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BE9DB9E46CB853144EC7DEAF79B2E1CC9886927E49A5953984C5ABCCF3C7CBE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/nIXHBQVMStqGHlOs3JyGkQ/en-us_image_0000002823964765.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E951E8FC75917DF08C0C47FC5625E003EC97150124BF6E1549A110F41DB165F) |

**Implementation**

Set the **mode** attribute of the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

1. Determine whether to display the content in columns based on the conditions: device width ≥ 600 vp and aspect ratio < 1.2. If columns are required, calculate the proportion of the navigation bar to the content area.
  ```
  public onWindowSizeChange: (windowSize: window.Size) => void = (windowSize: window.Size) => {
    this.mainWindowInfo.windowSize = windowSize;
    this.mainWindowInfo.widthBp = this.uiContext?.getWindowWidthBreakpoint() ?? WidthBreakpoint.WIDTH_XS;
    this.mainWindowInfo.heightBp = this.uiContext?.getWindowHeightBreakpoint() ?? HeightBreakpoint.HEIGHT_SM;
    let screenRatio: number = 0;
    try {
      let windowProperties = this.mainWindow.getWindowProperties();
      this.mainWindowInfo.widthVp = this.uiContext?.px2vp(windowProperties.windowRect.width) ?? 0;
      screenRatio = windowProperties.windowRect.height / windowProperties.windowRect.width;
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testLog', `Failed to get windowProperties. Code: ${err.code}, message: ${err.message}`);
    }
  
    this.mainWindowInfo.isSplitMode = screenRatio < DoubleColumnConstants.HEIGHT_TO_WIDTH_RATIO_120_PERCENT &&
      this.mainWindowInfo.widthVp >= DoubleColumnConstants.WIDTH_VP_600VP;
    // ...
  
    if (this.mainWindowInfo.isSplitMode) {
      if (this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_MD) {
        this.mainWindowInfo.navBarWidth = DoubleColumnConstants.NAVBAR_SPLIT_MD_WIDTH;
      } else {
        this.mainWindowInfo.navBarWidth = DoubleColumnConstants.NAVBAR_SPLIT_LG_XL_WIDTH;
      }
    }
  };
  ```
2. Dynamically set the navigation mode and the ratio of the navigation bar to the content area of the navigation component.
  ```
  Navigation(this.pathStack) {
    // ...
  }
  .mode(this.mainWindowInfo.isSplitMode ? NavigationMode.Split : NavigationMode.Stack)
  .navBarWidth(this.mainWindowInfo.navBarWidth)
  ```

The primary distinction between the single/dual-column layout and the sidebar layout lies in that the navigation bar in the single/dual-column layout triggers the navigation to the content area, for example, from the product list to the product details. The sidebar, however, does not decide what is displayed in the content area, for example, it displays elements like product details and comments side by side.

#### Typical Scenarios for Dual-Column Layout: Chat Page

In the dual-column layout, some apps allow users to redirect to an extended page through a link in the right content area and display the page in a single column. For example, in a social app, when the horizontal breakpoint is md, lg, or xl, the navigation bar on the left displays the chat list, and the content area on the right displays the chat box, including text messages and offering links. When a user taps an offering link in the content area, the app enters the single-column mode and displays the offering details page in full screen while hiding the chat box, providing an immersive browsing experience.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg/xl |
| --- | --- | --- | --- |
| Property | The navigation bar and content area are displayed in a single column. | When the device width is greater than or equal to 600 vp and the aspect ratio is less than 1.2, the navigation bar and content area are displayed in separate columns, and the content extension area is displayed separately. The recommended ratio of the navigation bar to the content area is 1:1. | When the device width is greater than or equal to 600 vp and the aspect ratio is less than 1.2, the navigation bar and content area are displayed in separate columns, and the content extension area is displayed separately. The recommended ratio of the navigation bar to the content area is 1:2. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/c-mBVBj0Qz6n7l1jZFe_rQ/en-us_image_0000002795564722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A1E920E7AE822A0899736D1EC2F9BD0134109B537F90C89CCB13C69EA6969F7) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/V6QpPSCGRvWmFQJV5QWrQg/en-us_image_0000002795404800.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E9D9DB35AC87393A394D52695970D965B8D570E13853535F1A7C0D571016D7E) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/oJm22PArTxqnC0Wlackr0Q/en-us_image_0000002824004725.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=213EB40AFE0335F32DB63D915DB0C86A32E04D8FD06F4F10DFB014AE416B6D13) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/bD14gMH4SD-aVeNm75WB7Q/en-us_image_0000002824004771.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA2605FD42452DFFCF928DF209471E0B5AFD27C6270D1D43795E14751BAE3A9D) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/cNlClXqtSb6wSyKZzN38ow/en-us_image_0000002824004765.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=02705601FB376A53F8C0DFDD9C874EAC73795231665794A6ABA7A32EA65D3572) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/5ETOVgVsStmbUAYEL4z9Mg/en-us_image_0000002795404764.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED42D010525E7B5249FB07C00205B148ADD988229A5361951E348E2993BE4F64) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/aMWqExZnSpiQbk68c0XO0w/en-us_image_0000002824004789.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=79DE51626ACE055C7B4B37FC45DAFCD3094B0AACC38F27E62153D4C31D9BDA63) |

**Implementation**

Use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component to dynamically control [NavigationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#mode9) and switch between the single-column and dual-column layouts during routing. For the scenario where the chat list is used as a navigation bar and users can control the routing of the right content area by tapping different list items, set the navigation mode to **NavigationMode.Split**. To display the offering details page in a single column after the user taps the link, set **isNavFullScreen** to **true**. In this case, the navigation mode is **NavigationMode.Stack**. Upon returning from the route, change the value of **isNavFullScreen** to **false**, and the navigation mode is switched back to **NavigationMode.Split**.

The navigation mode switchover for the chat page is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/PTPbNVpzQ9iAHtkkdZsIlA/en-us_image_0000002823964781.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F74DBC39D22407FF321262E2CD2134A70DE6643937F03469C609AD8664C99A66)

**Sample code**

```
@Builder
PageMap(name: string) {
  if (name === 'conversationDetail') {
    ConversationDetail({
      // ...
    })
  } else if (name === 'conversationDetailNone') {
    ConversationDetailNone();
  } else if (name === 'productPage') {
    ProductPage({
      // ...
    })
  }
}

build() {
  Navigation(this.pathStack) {
    ConversationNavBarView({
      mainWindowInfo: this.mainWindowInfo,
      pageInfos: this.pageInfos,
      pathStack: this.pathStack,
    })
  }
  .mode((this.mainWindowInfo.isSplitMode && !this.isNavFullScreen) ? NavigationMode.Split : NavigationMode.Stack)
  // ...
  .navBarWidth(this.mainWindowInfo.navBarWidth)
  .navDestination(this.PageMap)
}
```

#### Typical Scenarios for Dual-Column Layout: Commenting While Watching

Some video apps support dual-column layout, allowing users to watch videos and read comments at the same time. When the device width is greater than or equal to 840 vp, and the aspect ratio is greater than or equal to 0.5 and less than 1.2, the dual-column layout is used. The left area displays the video, and the right content area displays the comment section. When a user taps the comment button, the single-column mode is activated, and the video is displayed in full-screen mode for an immersive viewing experience. Tapping the button again opens the comment section. When the device width is less than 40 vp, or the aspect ratio is less than 0.5 or greater than or equal to 1.2, the single-column layout is used. The video area is displayed at the top of the screen, and the comment section is displayed at the bottom.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg/xl |
| --- | --- | --- | --- |
| Property | Navigation bar and content area displayed in a single column | Navigation bar and content area displayed in a single column | When the device width is greater than or equal to 840 vp and the aspect ratio is greater than or equal to 0.5 and less than 1.2, the navigation bar and content area are displayed in two separate columns. The ratio of the navigation bar to the content area is set as required. In this example, the width of the comment section on the right is fixed at 320 vp. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/exUHI9NcR2inKOBXHWwr1Q/en-us_image_0000002823964815.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=22D7D1F20FF0E516331815D9556C5EECE3771AB1472B6B932E8800BFE6A9B85B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/Ne1sk7JuSPGt_wOLsUjO4g/en-us_image_0000002795404780.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=48EB3D1744C5655D7330231F6B73AE845F20F60392301AC768D60F33E8D383B2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/LUka8CGnTySWNAihU8gDag/en-us_image_0000002824004717.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=567926BDFFE7CD572E5A59A2D4138713E2459375B58117626AB6D43989F68DA6) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/Mi5LwkiMQdiInWeDmH790g/en-us_image_0000002824004795.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=772F76EA433CD94E8EB86C4538B83B764A9480C7A45213E7FDBEDE4DA7E9FF0E) |

**Implementation**

Use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component to dynamically control [NavigationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#mode9) and switch between the single-column and dual-column layouts based on the device width. When the device width is greater than or equal to 840 vp, the aspect ratio is greater than or equal to 0.5 and less than 1.2, and **isShowComment** is set to **true**, the dual-column layout is used. The video is displayed on the left, and the comment section is displayed on the right. The routing mode is **NavigationMode.Split**. When the user taps the button to close the comment section, **isShowComment** is set to **false** and the previous route is returned. The routing mode is switched to **NavigationMode.Stack**, and the video is displayed in full-screen mode. When the user taps the button of the comment section again, **isShowComment** is set to **true** and the comment section route is loaded. The routing mode is switched to **NavigationMode.Split**. When the device width or aspect ratio does not meet the display conditions for commenting while watching, the routing mode is switched to **NavigationMode.Stack**. The video area is displayed above the navigation bar, and the comment section is displayed below the navigation bar. In this case, the comment section cannot be opened or closed.

The column layouts for commenting while watching are as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/E-8m_TMxS5CR0bv1401w9Q/en-us_image_0000002824004801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=65738F211F78D303EB4F35A67DA733578BE4EDFF59A783D479C538888274B3EA)

**Sample code**

1. Determine whether to display the content in columns based on the conditions: device width ≥ 840 vp, and aspect ratio ≥ 0.5 and < 1.2.
  ```
  public onWindowSizeChange: (windowSize: window.Size) => void = (windowSize: window.Size) => {
    // ...
    this.mainWindowInfo.isVideoCommentScene =
      this.mainWindowInfo.widthVp >= DoubleColumnConstants.WIDTH_VP_840VP &&
      (screenRatio >= DoubleColumnConstants.HEIGHT_TO_WIDTH_RATIO_50_PERCENT &&
        screenRatio < DoubleColumnConstants.HEIGHT_TO_WIDTH_RATIO_120_PERCENT);
    // ...
  };
  ```
2. Dynamically set the navigation mode and set the fixed width of the content area of the navigation component to 320 vp.
  ```
  Navigation(this.pathStack) {
    // ...
  }
  .mode((this.mainWindowInfo.isVideoCommentScene && this.isShowComment) ? NavigationMode.Split : NavigationMode.Stack)
  .navBarWidth(this.mainWindowInfo.widthVp - DoubleColumnConstants.NAV_CONTENT_320VP_WIDTH)
  ```

#### Triple-Column Layout

The triple-column layout dynamically adjusts the display mode of the navigation bar and controls the visibility of the sidebar depending on the horizontal breakpoints.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | The sidebar is hidden by default. The sidebar covers the navigation bar. The sidebar width is 80%. The navigation bar and content area are displayed in a single column. | The sidebar is hidden by default. The sidebar covers the navigation bar. The sidebar width is 50%. When the device width is greater than or equal to 600 vp and the aspect ratio is less than 1.2, the navigation bar and content area are displayed in two separate columns. The ratio of the navigation bar to the content area is set as required. | The sidebar is displayed by default. The sidebar is embedded in the navigation bar. The sidebar width is 20%. When the device width is greater than or equal to 600 vp and the aspect ratio is less than 1.2, the navigation bar and content area are displayed in two separate columns. The ratio of the navigation bar to the content area is set as required. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/SUjkFeyOSDKgtAG1l0Pfrw/en-us_image_0000002824004737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A7F6AB26332BA85543B22117AF6CBC7B768BE27C85B7C3D24A43E5B4D0C6504)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/xx3dWdNJRh-tc9Lg6Jjmcg/en-us_image_0000002795404766.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E586EACFEE0DA0DF11A41776748C0A0E8DDFBD571AD47559F76D0028F9C09B96)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/y6NCY4jrQGqP4giXBu7VoQ/en-us_image_0000002795564716.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=996B633886B65F67336CB815ED9EC4FF9FAC1D675C0090485A037C7B628A9679) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/CqjPf2nCRwqv3iq_f8pBIg/en-us_image_0000002795564690.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7391B4DFFC87FC697949A5084A730B490AF924427FA80832C028EDAF594D3F77)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/6ucZItyoR-WkLJt3Q8QZVQ/en-us_image_0000002823964737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D38638873D925D95C4AE847A880AB158662181EA5792343D725BF38E4166FC8F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/fYV8tHzZQsyUK7Q4zGwrtQ/en-us_image_0000002823964813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9B31B5ECA78CB9365555A49086EB03CF7BB5CCE868D2D51DF717E0B94DAE3FA) |

**Implementation**

Set the **showSideBar** and **sideBarWidth** attributes of the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component, and set the **mode** and **navBarWidth** attributes of the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

```
SideBarContainer(new WidthBreakpointType(SideBarContainerType.Overlay, SideBarContainerType.Overlay,
  SideBarContainerType.Embed, SideBarContainerType.Embed).getValue(this.mainWindowInfo.widthBp)) {
  Column() {
    // ...
  }
  // ...

  Column() {
    Navigation(this.pathStack) {
      NavigationBarView({
        mainWindowInfo: this.mainWindowInfo,
        pageInfos: this.pageInfos,
        pathStack: this.pathStack,
        isShowingSidebar: this.isShowingSidebar,
        isTriView: true
      })
    }
    .width('100%')
    .height('100%')
    .mode(!this.mainWindowInfo.isSplitMode ? NavigationMode.Stack : NavigationMode.Split)
    .navBarWidth(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_MD ? '50%' : '40%')
    .navDestination(this.PageMap)
    .backgroundColor('#B8EEB2')
  }
  // ...
}
.showSideBar(this.isShowingSidebar)
.sideBarWidth(new WidthBreakpointType('80%', '50%', '20%', '20%').getValue(this.mainWindowInfo.widthBp))
```

#### Typical Scenarios for Three-Column Layout: Email Application

In the single-column layout, the inbox page is displayed by default; tapping an email switches to the details page. In the dual- and triple-column layouts, the details page is not displayed on the right by default; tapping an email shows it on the right.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg/xl |
| --- | --- | --- | --- |
| **Demonstration (default)** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/crDjo7JnSoOLf1KpCT4X8A/en-us_image_0000002795404754.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDFD34BB45FC73161FD296CA132E046FFBE17100037DF77C0E801EF03FC2AE68) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/hYNyTqtpTCiQc3u-sxppfA/en-us_image_0000002795404768.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=585DC651C3729D3FBC01E59DAC11AECFD0E2C995E6CD5F0F2E9783376FEE6021) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/A3LuHTvHTG6wal9d1LOeiw/en-us_image_0000002824004729.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=57F59D1FF6F5BA1F0091BB44871F102004412184660EFC9F47CF2CBE8D3E622D) |
| Demonstration (Content) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/FHAws4t-TSKZtFkmNl_klQ/en-us_image_0000002795564726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=64589F8AD7DBBA6DC4F1598217262C77D26738CD411316450D42CB94BBEF7306) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/7fOihgpWT7SyB83nMX0a6g/en-us_image_0000002824004735.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F1173249D935BEE7D8EDEF2BDDAB8BCD2D84502EED7461CD03226938D604EDA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/0dRviXtdSgWFHUMR1oYSBA/en-us_image_0000002824004749.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF450A7195A5D3FB705C37D89A87D35C4D3A34A9843CE0C8B892AA5A1BFE14C8) |

The email app uses a three-level directory structure, with level 1 being the account information page, level 2 being the inbox page (where one account corresponds to multiple email entries), and level 3 being the email details page. Based on the importance of the content, you display the inbox in single-column mode. After a user taps a specific email, the email details are displayed. In dual-column mode, the inbox and email details are displayed. In three-column mode, the account information, inbox, and email details are displayed.

The column layouts of the email app are as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/2w7ujwDKSOmvlOlJ0XTcNw/en-us_image_0000002795564696.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4F0503D32D07510867F809BF09F3B70949AC1D1D8CE5C42212E062ABB93A941)

**Sample code**

- Assign a value to the showSideBar attribute of the SideBarContainer component. If the horizontal breakpoint is lg or xl, the sidebar is shown by default; otherwise, the sidebar is hidden.
  ```
  build() {
    GridRow() {
      GridCol({ span: { sm: 12, md: 12, lg: 12, xl: 12 } }) {
        SideBarContainer(new WidthBreakpointType(SideBarContainerType.Overlay, SideBarContainerType.Overlay,
          SideBarContainerType.Embed, SideBarContainerType.Embed).getValue(this.mainWindowInfo.widthBp)) {
          // Area A
          Column() {
            MailSideBar()
          }
          .width('100%')
          .height('100%')
          .backgroundColor($r('sys.color.gray_01'))
  
          // Area B+C
          Column() {
            Stack() {
              MailNavigation({
                mainWindowInfo: this.mainWindowInfo,
                pageInfos: this.pageInfos,
                pathStack: this.pathStack,
              })
                .margin({ top: 18 })
                .padding({ left: this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.left) })
              // ...
            }
          }
          .width('100%')
          .height('100%')
        }
        .showSideBar(this.isShowingSidebar)
        // ...
      }
    }
    .width('100%')
    .height('100%')
  }
  ```

- Use the Navigation component in the content area of the SideBarContainer component and assign a value to the mode attribute. If the breakpoint is sm or xs, a single-column is displayed; otherwise, a dual-column is displayed.
  ```
  build() {
    Navigation(this.pathStack) {
      // ...
    }
    .mode(!this.mainWindowInfo.isSplitMode ? NavigationMode.Stack : this.notesNavMode)
    .navDestination(this.myRouter)
    // ...
  }
  ```

#### Typical Scenarios for Triple-Column Layout: Calendar Application

In the triple-column layout, the single-column view usually displays the content area of the **Navigation** component. However, in some scenarios, like the calendar's scheduling feature, the content area becomes less critical when compared with the navigation area. In this case, the single-column layout prioritizes displaying the calendar itself (the navigation area of **Navigation**). The figure below shows the preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/1Pd6yuypROWnqEOSigeoZQ/en-us_image_0000002795404792.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1846A0D4FE48F4C557DCEE4C144B5F53B9BF2AF59E54D52C8B2D75835DD0633)

A calendar app contains content of three levels: account information > calendar > schedule. Generally, the calendar is displayed in single-column, the calendar and schedule are displayed in dual-column, and the account information, calendar, and schedule are displayed in triple-column. The main difference between the calendar and the email apps lies in this: the calendar app displays the navigation bar in its single-column layout, whereas the email app displays the content area in its single-column layout.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg/xl |
| --- | --- | --- | --- |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/ISiNrNssSQKI9XgDuXtHFg/en-us_image_0000002823964751.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=81209A411BB582BF44E8A08FEC0CC1935CC11F6134DC2150C99CCD01EDA7B2F9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/503P3IJSSPqShFGmeSp-2g/en-us_image_0000002823964771.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1322641B70F5BA6F2EA5535245156A3F1C6660530E80CC50386A41DD021C9078) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/Clxkua3ZRL6rNWQueXCwFw/en-us_image_0000002795404822.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=40493D030947CE57FDF8109A0530C67CAE20A68871C29901643A8CB026C73BD5) |

**Sample code**

Use the **onNavigationModeChange** attribute of **Navigation** to determine whether to display the navigation bar or content area in the single- or dual-column layout.

- In a single-column layout, clear the PathInfo route to display only the navigation bar.
- In a dual-column layout, push the parameters of the content area to the PathInfo route again to display specific events in the content area.
  ```
  Row() {
    // ...
  
    if (this.mainWindowInfo.widthBp !== WidthBreakpoint.WIDTH_SM) {
      Column() {
        // ...
      }
      // ...
      .onClick(() => {
        if (this.navMode === NavigationMode.Split) {
          this.navMode = NavigationMode.Stack;
        } else if (this.navMode === NavigationMode.Stack && this.selectedItem.isTrip) {
          this.navMode = NavigationMode.Split;
        }
      })
    }
    // ...
  }
  // ...
  Navigation(this.pathStack) {
    CalendarView({
      mainWindowInfo: this.mainWindowInfo,
      pathStack: this.pathStack,
    })
  }
  .navDestination(this.pageMap)
  .mode(!this.mainWindowInfo.isSplitMode ? NavigationMode.Stack : this.navMode)
  // ...
  .onNavigationModeChange((mode: NavigationMode) => {
    if (this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM || mode === NavigationMode.Stack) {
      this.pathStack.clear();
    } else if (mode === NavigationMode.Split) {
      this.pathStack.pushPath({ name: this.selectedItem.date, param: this.selectedItem }, false);
    }
  })
  ```

#### Orientation Layout

An orientation layout is used when there's enough space to adjust the positions and display modes of components to switch between the left-right layout and top-bottom layout, which enhances user experience by displaying more content. Typical orientation layouts include the image-text combined layout and bottom/side navigation layout.

#### Image-Text Combined Layout

The image-text combined layout adjusts the number of grids occupied by each component depending on the horizontal breakpoints, thereby switching between the left-right layout and top-bottom layout.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | The window is divided into a 4-column grid, with the playlist cover area (blue) occupying 4 columns, and the song list area (pink) occupying 4 columns. | The window is divided into an 8-column grid, with the playlist cover area (blue) occupying 4 columns, and the song list area (pink) occupying 4 columns. | The window is divided into a 12-column grid, with the playlist cover area (blue) occupying 4 columns, and the song list area (pink) occupying 8 columns. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/QJSFsIFER72MAl5lGuZ0mw/en-us_image_0000002823964793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=58AAABA0161DE81B296C8A2BCBB0C6C1C61E977FA09C260DBDC3E40D63AD8E8C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/e9K8Hl0YQ_21MFk6wG39DQ/en-us_image_0000002795404814.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=39FE48BAF284F1BF0951E2031B04E9D108CDEDDEB034B21A80F5AEBB369CDD19) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/bGbi5TplSamzqNZIf6CpAA/en-us_image_0000002795564738.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0E84D353AE42196C2E7AB3FEA290F906408FDEC76AD0C76049B1FDBD38264AD) |

**Implementation**

Set the **columns** and **breakpoints** attributes of the [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) component and the **span** attribute of the [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

```
GridRow({
  columns: { xs: 4, sm: 4, md: 8, lg: 12, xl: 12 },
  gutter: 0,
  breakpoints: { value: ['320vp', '600vp', '840vp', '1440vp']},
  direction: GridRowDirection.Row
}) {
  GridCol({
    span: { xs: 4, sm: 4, md: 4, lg: 4, xl: 4 },
    offset: 0
  }) {
    // ...
  }
  .height(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM ? this.getGridColHeight() : '100%')
  .padding({ top: this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.height) + 12})
  .backgroundColor('#AAD3F1')

  GridCol({
    span: { xs: 4, sm: 4, md: 4, lg: 8, xl: 8 },
    offset: 0
  }) {
    // ...
  }
  .backgroundColor(Color.Pink)
  .layoutWeight(1)
  .padding({ top: this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM ? 0 :
    this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.height) })
}
```

**Remarks**

This layout is also commonly used for the top tab and search box. For details, see the following layout demos.

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/ggCqrA4FTsC_60GfDLnIxQ/en-us_image_0000002795404794.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ABB5E409F7065FF3E95782467380FD0A05720CB37027BBD6AB5AF2E6499E002) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/doCWPIUoStWjMwj4iOq9DQ/en-us_image_0000002823964743.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7830B085F620E7C98DCC8D7084B5A3E637D8A095F01E77CCEACA806E78B4B3D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/mcLOfMc1TSu4XCkO9j-UqA/en-us_image_0000002823964755.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=876AE1C6D2FC283BEDD741197E3FBAC0113628D34B518E1590EC4CCA5BA62491) |

#### Bottom and Side Navigation Layout

The bottom/side navigation layout adjusts the position and direction of the navigation bar depending on the horizontal breakpoints, thereby switching between the left-right layout and top-bottom layout.

The business office and utility apps on PCs often use the hierarchical navigation sidebar to display multi-level directories. However, the hierarchical navigation sidebar is not necessarily applicable to devices such as smartphones or tablets. It is complex to implement a hierarchical effect in the navigation bar.

Currently, four device types are available: smartphone, foldable phone, tablet, and PC, corresponding to the sm, md, lg, and xl breakpoints respectively. The following describes how to implement the hierarchical navigation bar at different breakpoints.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg | xl |
| --- | --- | --- | --- | --- |
| Property | The hierarchical navigation consists of the level-1 navigation bar at the bottom and level-2 tab bar at the top. | The hierarchical navigation consists of the level-1 navigation bar at the bottom and level-2 tab bar at the top. | The hierarchical navigation consists of the level-1 navigation sidebar and level-2 tab bar at the top. | The level-1 and level-2 navigation is displayed through the sidebar. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/MUOfSsgJQQ2ZyBEDqopA2A/en-us_image_0000002823964763.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7D82307A23B87037AF9C0822533D6B9AD2702723529B65E8BEDAF1A21685757) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/XoQrwmTCS1WxVwZX_GuYqA/en-us_image_0000002823964777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=17100A20B91A5D1AE2260AC21450E693F596DFAB4B7EABEDADEDC155D0AEEAA7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/IMK6b9mqQq6meG54P4Fu-w/en-us_image_0000002795404746.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=459CC9B5231AE600262EDA16F5DA9C0C65244177EC80283DDB9FDCF8349F5333) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/_2krDbDtQQajz2waHzshUw/en-us_image_0000002824004799.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9B899148FC85945FAFC395CCC94751408E423E91223286A448A9BE4D7EF2CA3) |

To summary the preceding display effects, when the breakpoint is sm or md, the bottom navigation bar and top tabs are displayed; when the breakpoint is lg, the left navigation bar is displayed; when the breakpoint is xl or the device is a PC, the level-1 and level-2 navigation is displayed in the sidebar.

**Implementation**

When developing a hierarchical navigation bar, you need to implement the following layout effects at four breakpoints:

- Update breakpoints by subscribing to window size changes to trigger page layout updates.
- At the sm and md breakpoints, the hierarchical navigation consists of the level-1 navigation bar at the bottom and level-2 tab bar at the top.
- At the lg breakpoint, the hierarchical navigation consists of the level-1 navigation sidebar and level-2 tab bar at the top.
- At the xl breakpoint or when a PC is used, the level-1 and level-2 navigation is displayed in the sidebar.

Set the **barPosition**, **vertical**, **barHeight**, **barWidth**, and **barMode** attributes of the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

At the sm, md, and lg breakpoints, call the **Tabs** component on the home page, render the level-1 navigation directory information to the tab, and implement desired page effect in the content area by using page layouts that have been implemented.

```
// entry/src/main/ets/view/TabsView/TabsView.ets
Tabs({
  barPosition: this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ? BarPosition.Start : BarPosition.End
}) {
  TabContent() {
    TopTabView({
      pageInfos: this.pageInfos,
      mainWindowInfo: this.mainWindowInfo,
      firstLevelIndex: this.firstLevelIndex,
      tabData: this.tabData
    })
  }
  .tabBar(this.tabBuilder(this.firstTabList[0], 0))

  TabContent()
    .tabBar(this.tabBuilder(this.firstTabList[1], 1))

  TabContent()
    .tabBar(this.tabBuilder(this.firstTabList[2], 2))

  TabContent()
    .tabBar(this.tabBuilder(this.firstTabList[3], 3))
}
.barBackgroundColor('#CCF1F3F5')
.barWidth(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ? 96 : '100%')
.barHeight(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ? '100%' : 56 + this.getUIContext().px2vp(this.mainWindowInfo.avoidNavigationIndicator?.bottomRect.height))
.barMode(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ? BarMode.Scrollable : BarMode.Fixed,
  { nonScrollableLayoutStyle: LayoutStyle.ALWAYS_CENTER })
.barBackgroundBlurStyle(BlurStyle.COMPONENT_THICK)
.vertical(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG)
.onChange((index: number) => {
  this.firstLevelIndex = index;
})
```

At the xl breakpoint or when a PC is used, use the **SideBarContainer** component on the home page and pass in components of the sidebar area and content area. Then use the [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state) and [@Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link) decorators to synchronize required parameter information, such as indexes of selected level-1 and level-2 directory, to display page content closely related to the tabs.

```
// entry/src/main/ets/view/TabsView/TabsView.ets
if ((this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ||
  this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_XL) && deviceInfo.deviceType === '2in1') {
  // Use SideBarContainer at XL breakpoint.
  SideBarContainer(SideBarContainerType.Embed) {
    TabSideBarView({
      firstLevelIndex: this.firstLevelIndex,
      secondLevelIndex: this.secondLevelIndex,
      tabData: this.tabData,
      firstTabList: this.firstTabList
    })
    Column() {
      Row() {
        // ...
        Text(this.tabViewModel.getTabNameOfSecondLevel(this.tabViewModel.getTabNameOfFirstLevel(this.firstLevelIndex),
          this.secondLevelIndex))
          .fontSize('20fp')
          .fontWeight(700)
          .margin({
            left: 16,
          })
      }
      .padding({
        top: 60,
        bottom: 14,
      })

      VideoInfoView({
        mainWindowInfo: this.mainWindowInfo,
        firstLevelIndex: this.firstLevelIndex,
        secondLevelIndex: this.secondLevelIndex
      })
    }
    .alignItems(HorizontalAlign.Start)
  }
  .autoHide(false)
  .divider({ strokeWidth: 0.3 })
  .showControlButton(false)
  .sideBarWidth(240)
  .minSideBarWidth(240)
  .maxSideBarWidth(240)
} else {
  // ...
}
```

#### Indentation Layout

The indentation layout is used when there's enough space to center components with side margins. It adjusts the indentations to establish clear visual levels, enhancing both readability and appearance. Typical indentation layouts include the single-column list layout.

#### Single-Column List Layout

The single-column list layout adjusts the number of grid columns and offset columns occupied by child components depending on horizontal breakpoints.

**Layout demonstration**

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Property | The window is divided into a 4-column grid, with a single-column list of 4 columns and an offset of 0 columns. | The window is divided into an 8-column grid, with a single-column list of 6 columns and an offset of 1 column on each side. | The window is divided into a 12-column grid, with a single-column list of 8 columns and an offset of 2 columns on each side. |
| Demonstration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/ZAit_qWYREm56k_RGDYDjQ/en-us_image_0000002795404774.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D625192F757516C696B818681F16DBD21D682228499AA7CD9D828DDC977667D9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/UD64YniLRGalhcThAap-Xw/en-us_image_0000002823964759.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=46A607118BEB94E183BA2CB7048378B25A5EF1D53E7219F1E686E0B6F8EACEFF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/gGSG5REnT5OC6mybHq4QoQ/en-us_image_0000002795404786.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA07D2DC971514B1D37CAFFE15D974D83E9EAE467EF39B4E4E9FBD9012721307) |

**Implementation**

Set the **columns** and **breakpoints** attributes of the [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) component and the **span** and **offset** attributes of the [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) component at different horizontal breakpoints to achieve the desired effect.

**Sample code**

```
GridRow({
  columns: { xs: 4, sm: 4, md: 8, lg: 12, xl: 12 },
  gutter: 0,
  breakpoints: { value: ['320vp', '600vp', '840vp', '1440vp']},
  direction: GridRowDirection.Row
}) {
  GridCol({
    span: { xs: 4, sm: 4, md: 6, lg: 8, xl: 8 },
    offset: { xs: 0, sm: 0, md: 1, lg: 2, xl: 2 }
  }) {
    // ...
  }
  .width('100%')
  .height('100%')
}
```

#### Sample Code

- Responsive Layout Based on One-Time Development for Multi-Device Deployment
