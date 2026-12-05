---
title: "Lifestyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-convenient-life
fileName: multi-convenient-life
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:26"
---
# Lifestyle

#### Overview

This topic uses lifestyle apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development. Lifestyle apps provide core features such as home page display, product display, image-text details, and video browsing. Pages that display the food list, store, product details, image-text details, and videos are used as typical pages to describe how to develop these core features by complying with Differentiation, Consistency, Flexibility, and Compatibility principles. This helps you quickly and efficiently master the capabilities of one-time development for multi-device deployment.

There are unique designs for the core features of lifestyle apps to show more product choices:

- The store page features dialog boxes that adapt to different forms on multiple devices for selecting product specifications, catering to user interaction habits.

- The product details page displays product images that can be swiped and scaled, emphasizing the product's style and optimizing the display of large images on multiple devices.
- The image-text details page utilizes various layouts to achieve one-time development for multi-device deployment and incorporates interactive design features such as image zoom-in and immersive browsing, thus providing a better browsing experience.
- The video details page unifies the page theme by blurring the live streaming background, thereby achieving an immersive viewing experience.

Currently, the following device types are supported: smartphone, foldable phone, and tablet. The following practices will focus on these product forms and provide reference examples from the perspectives of UX design, architecture design, and page development, helping you develop life apps.

- UX Design describes the interaction logic and common design points of life apps. You can directly refer to the design points.
- Architecture Design describes the three-layer architecture of a lifestyle app.
- Page Development describes how to use the adaptive layout and responsive layout to implement different UI effects based on the development sequence of areas on the page.

Before reading this topic, you need to be familiar with the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview) for page development. The following sections describe how to use them in app development.

#### UX Design

For multi-device responsive design guide, see [Lifestyle Applications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/convenient-life-0000001957252465).

#### Architecture Design

The HarmonyOS project architecture uses a tiered architecture encompassing three layers: product customization layer, basic feature layer, and common capability layer. It provides a clear, efficient, and scalable design architecture. For details, see the logical design in [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Page Development

This section describes how to use layout capabilities to adapt a set of pages in the lifestyle app across different devices, helping you develop life apps from scratch.

#### Layout Capabilities

The following describes the layout capabilities used for developing each page area.

**Home Page**

The home page usually provides various page redirection entries (including entry icons and product cards) and recommendation information, allowing users to browse and select products. Based on the UX design diagrams for the home page on different devices, you can design the page as follows:

- Divide the home page into five areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Home page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/M5wIzNlNQla9ahI_5tChMA/en-us_image_0000002795564282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A0F798C36F3022BAFCA3468A991BAC80904E7E7FC391AC7E05964A08CC71229) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Kd8h9kmyTqOkUKpCV2Ju4A/en-us_image_0000002795564264.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABD46D751C5459B4D3B4B295DEF90DA785D5D81B5D083D4A607E94DD25EFE7AD) |  |
  The following table describes the five basic areas on the home page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Functional area on the top | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. To be specific, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area at the lg breakpoint. |
  | 2 | Menu list | Capability of the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component is used to listen for breakpoint changes and change the number of columns. In addition, the **aspectRatio** attribute is set to implement the scaling capability. |
  | 3 | Flash sales list | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability. |
  | 4 | Product list | The [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) container is used to switch from one column to multiple columns. Specifically, set **columnsTemplate** of **WaterFlow** to **2**, **3**, and **4** at the sm, md, and lg breakpoints, respectively. |
  | 5 | Menu navigation bar | The [grid](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545) is used to listen for breakpoint changes and change the position. |

**Food List**

The food list page displays recommended foods. On large-screen devices, a layout with more columns is used to present more information. Based on the UX design diagrams for the food list page on different devices, you can design the page as follows:

- Divide the food list page into three areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Food list | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/pGXbBwWORPWfgGn_WnSqOQ/en-us_image_0000002795404322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACE21D06D3F9E1D6E7FA9D6430FC59C323F08E7F9671C88361D7B07DBE2FDEB7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/69O8Txw8TseTsNcNv5nLNA/en-us_image_0000002823964277.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D91C4D455699296EDD11CFE96407DE8C624CEA7069D9ABD53647C0B3A64A436) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/rv2smIG8SkKwBex2n221dg/en-us_image_0000002795404310.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=43EC516B8185DDE771D5341DE296DC78AE0FB3E868AE7E7F0707F3529B9255A1) |
  The following table describes the three basic areas on the food list page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Functional area on the top | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. To be specific, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area at the lg breakpoint. |
  | 2 | Menu list | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability. |
  | 3 | Food list | The [grid](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545) layout of responsive layout is used. The **aspectRatio** attribute is set to implement the scaling capability. |

**Store Page**

The store page displays information about a store and all the products it sells. Users can quickly switch between products in the sidebar, and they can also select product specifications, which will be displayed in dialog boxes that adapt to different forms of devices, catering to user interaction habits. Based on the UX design diagrams for the store page on different devices, you can design the page as follows:

- Divide the store page into four areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Store page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/e3aRsNwRS1Wqps9iKIG2MA/en-us_image_0000002795564272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBC65E4BC796B4CB61003CC5F7B793913B46A965635494DBCA24466B92D537AF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/E_zc9iCwR3KysdKK5SU5Qg/en-us_image_0000002795404304.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ED9B89430C4714DF6CB55A7754FE8BA381AEF333593E70D9453EB04A20E41DA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/0xdQSfQ2REuQYHWFuVOe0g/en-us_image_0000002823964287.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=077F277392288E9DDD614766BB3A23F150A441325BA02D2BD376A3F21E020DE3) |
  | Store page - sidebar |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/Sc-mOdLhTTifNpPyX-O8QA/en-us_image_0000002795404294.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFCFBAFB2FD850E33937FAD258A44DE2C386AB808A735610DF7A26DEE28298D4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/gTS4Vgn0TgWa9XOtGgJqaQ/en-us_image_0000002823964305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=86CAD73280C481B87B754E29A0DF456B8C9382C0D47229EBA6341FA39A93C748) |
  | Shop page - selecting specifications | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/AsduO-rKTYa2GGllcOcBCQ/en-us_image_0000002824004271.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=01477FC84B78C107BB106DE86254F172CE37353DEFC09E2C7D58338C830AE7CB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/kx6s1djLSwW9_5qwoo55Ig/en-us_image_0000002824004253.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B7AEF8155ED9DC8D199791C27F1542657E6064621A5C39F6A5219F7B131BA87) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/Q6HeC6YfSje_2Kp5F61rCA/en-us_image_0000002795564240.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=307CF51A861848C5A5371DAA7768BD500C2D34C70BD650FE3ABA9E017308B4CF) |
  The following table describes the four basic areas on the store page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Store information area | The [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex) component on the parent element is used for the orientation layout and the **visibility** attribute is set for the style switching. |
  | 2 | Menu list | The [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component is nested within the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component to create a tab nested list on the top. |
  | 3 | Cart | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. To be specific, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area at the lg breakpoint. |
  | 4 | Dialog box for selecting specifications | The [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) and [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup) attributes are used to display dialog boxes on different devices. |
- Store information area
  Set the **direction** attribute of the **Flex** component to switch the layout to the top-down or left-right mode based on breakpoints, and set the **visibility** attribute to switch visibility based on breakpoints.
  ```
  Flex({
    direction: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
    FlexDirection.Row : FlexDirection.Column,
    justifyContent: FlexAlign.Start
  }) {
    ShopHeader()
      .visibility(this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG || this.ifShowSides ?
      Visibility.Visible : Visibility.None)
    ShopSideBar()
      .width(CommonConstants.THIRTY_SEVEN_PERCENT)
      .flexShrink(0)
      .visibility(this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
      Visibility.Visible : Visibility.None)
    ShopOrderList()
      .height(CommonConstants.FULL_PERCENT)
    // ...
  }
  ```
- Menu list
  Use the **Scroll** component nested within the **Tabs** component to switch between menu tabs. The detailed operations are as follows:
  ```
  Tabs({ controller: this.topTabsController }) {
    ForEach(this.tabsList, () => {
      TabContent() {
        ShopMenu().width(CommonConstants.FULL_PERCENT)
      }
    })
  }
  ```
  ```
  Row() {
    Column() {
      // ...
    }
    // ...
    Scroll(this.scroller) {
      Column() {
        // ...
      }
    }
    // ...
    .nestedScroll({ scrollForward: NestedScrollMode.PARENT_FIRST, scrollBackward: NestedScrollMode.SELF_FIRST })
  }
  ```
- Dialog box for selecting specifications
  Use the
  bindSheet
  component at the sm and md breakpoints and the
  PopUp
  component at the lg breakpoint to create a dialog box that responds to touch events.
  ```
  Text($r('app.string.select_specification'))
  // ...
    .onClick(() => {
      if (this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG) {
        this.showPop = true;
      } else {
        this.showPopUp = true;
        this.showPopUpChange = true;
      }
    })
    .bindSheet($$this.showPop, this.popBuilder(), {
      height: SheetSize.FIT_CONTENT,
      backgroundColor: Color.White,
      title: {
        title: $r('app.string.select_specification')
      },
      maskColor: $r('app.color.forty_black')
    })
    .bindPopup(this.showPopUp, {
      builder: this.popBuilder,
      placement: Placement.Left,
      width: $r('app.float.popup_width'),
      mask: { color: $r('app.color.forty_black') },
      onStateChange: (e) => {
        if (!e.isVisible) {
          this.showPopUp = false;
        }
      }
    })
  ```

**Product Details**

The product details page displays specific information about a product and features an interactive design that allows users to view the complete product thumbnail by swiping up and down. This design provides a more intuitive display of the product. Users can also use the sidebar to view the product information, making the interaction more convenient. Based on the UX design diagrams for the product details page on different devices, you can design the page as follows:

- Divide the product details page into three areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Product details page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/eQB1i8HaRESRKp2bAWUnFQ/en-us_image_0000002795404320.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D694B709D9AFBF15250CA05B1C63CBF5F3613413285B4B09A11022A9D0F9173C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/E3zFjyG9Rqa1SCxu_hdsQg/en-us_image_0000002824004295.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=079A91BB208F7C5E22C20C2CA61E8CB9BFB8E80C3D0990D516C03F557A8A7EF7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/vK_4hfw7TwGOSapu2031jw/en-us_image_0000002795404324.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=74EE7545F12E50226C3E4E3730F7E5673F3B3D629077410368510297D89051DE) |
  | Product details page - sidebar |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/XuRXyfZ_RUWFljQR5Whouw/en-us_image_0000002795564278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=24139EC85692AD52630A6511E8F964B9037743901AF2AE6C3FE7F398BC0D4CAD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/XxAdJoiSQhaRtOCVT86slw/en-us_image_0000002824004287.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=84EE45DDCFFDEE9AF0ACE0067062FC75B2876C202E8E8C5FC711CF26106077CB) |
  The following table describes the three basic areas on the product details page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Product information area | The **onScrollFrameBegin()** callback is used to listen for the scroll events and adjust the image height accordingly, thus creating an interactive effect of swiping up or down to view the thumbnail. |
  | 2 | Product information area | The [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) component is used. The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. In addition, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area. |
  | 3 | Cart | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. In addition, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area. |
- Final effect - Interactive animation (swiping up or down to view the complete thumbnail)
  Use the
  onScrollFrameBegin()
  callback to listen for the scroll events and adjust the image height accordingly.
  ```
  @State ifPictureExpansion: Boolean = false;
  @State imageHeightExtension: number = 0;
  @State imageHeightFold: number = 0;
  @State imageHeight: number = 0;
  // ...
  build() {
    NavDestination() {
      Scroll(this.informationScroller) {
        GridRow({
          columns: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
          BreakpointConstants.GRID_ROW_COLUMNS[2] : 1
        }) {
          GridCol({
            span: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
            BreakpointConstants.GRID_COLUMN_SPANS[7] : 1
          }) {
            if (this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG || this.ifShowSides) {
              DishHead({
                ifPictureExpansion: this.ifPictureExpansion,
                imageHeightExtension: this.imageHeightExtension,
                imageHeightFold: this.imageHeightFold,
                imageHeight: this.imageHeight
              })
            } else {
              DishSideBar()
            }
          }
  
          // ...
        }
      }
      // ...
      .onScrollFrameBegin((offset: number, state: ScrollState) => {
        if (!this.ifPictureExpansion && offset < 0) {
          this.imageHeight = this.imageHeightExtension;
          this.ifPictureExpansion = true;
          return { offsetRemain: 0 };
        } else if (this.ifPictureExpansion && offset > 0) {
          this.imageHeight = this.imageHeightFold;
          this.ifPictureExpansion = false;
          return { offsetRemain: 0 };
        } else {
          return { offsetRemain: offset };
        }
      })
    }
    // ...
  }
  ```

**Micro Details Page**

The micro details page displays recommended product information. The number of displayed columns varies depending on the device, so more information can be displayed on the device with a larger screen. Based on the UX design diagrams for the micro details page on foldable phones, you can design the page as follows:

- The display effects are as follows.

| Item | sm | md | lg |
| --- | --- | --- | --- |
| Micro details page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/guMCfEK0S0WEXT75zscTbA/en-us_image_0000002795564292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E4B3E355CD713CA6582EE9EE80C7D51D4BD06B7C2FC9FF4E84C4254886886C6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/7u80QigfSo6nfvMXQnMQHQ/en-us_image_0000002823964321.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B60AE110D29DC329949B2718420F56ED67082FA7671EE1006A372DF438FC5B7D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/7znnaFaKQb6fxLrRIp9NCQ/en-us_image_0000002795564224.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=627B266A7A38600E5B8816E3675A69B0C431E5216B89C0FB1453DD00A948CD37) |

| Area | Implementation |
| --- | --- |
| Micro details page | The [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) container is used to switch from one column to multiple columns. Specifically, set **columnsTemplate** of **WaterFlow** to **1**, **2**, and **3** at the sm, md, and lg breakpoints, respectively. |

**Movie List Page**

The movie list page displays recommended movie information. There are three design paradigms for screens at the lg breakpoint. You can refer to related descriptions as needed. Based on the UX design diagrams for the movie list page on different devices, you can design the page as follows:

- Divide the movie list page into three areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Movie list page - paradigm 1 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/gY5oW3waS6O8lBY8sqxivg/en-us_image_0000002795404330.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F76D6058293EC9E1D0809FD9F7802D6CE966810372E52F80F5076D6BC85C451) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/edVCMNm0RSWyNLA37R1_Eg/en-us_image_0000002795564256.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=86939D89A333FC8A6C8965EB8954C17FDECC7E9D65697C69628914C85B025602) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/FXcrUeg5QSK_ZBgCg_1AOg/en-us_image_0000002795564280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=79087BC4A17AA672299C840B2B86396F86435C5E94304C139BE5AFC34CAACE14) |
  | Movie list page - paradigm 2 |  |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/HG_BF9V6RNqA7njYvM5_1A/en-us_image_0000002795564234.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7D37FD90E59E88AAFA7D3504F41CAAC7651E621BC8CCCB4A052D6EE44CB1DE2) |
  | Movie list page - paradigm 3 |  |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/Rs_uECBsSUC5fFcmZskJnA/en-us_image_0000002795564222.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=26023BFB9B7AB92A832438D5B4C5BADF429E93EDCA468C25CBDB04CA4C92AA75) |
  The following table describes the three basic areas on the movie list page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Functional area on the top | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. In addition, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area. |
  | 2 | Upcoming | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability. **listDirection** is used to adjust the direction. |
  | 3 | Now showing | The [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) container is used to switch from one column to multiple columns. Specifically, set **columnsTemplate** of **WaterFlow** to **1**, **2**, and **3** at the sm, md, and lg breakpoints, respectively. |

**Movie Details Page**

The movie details page displays specific information about a movie. The page uses a left-right layout on lg screens to maximize space utilization. Based on the UX design diagrams for the movie details page on different devices, you can design the page as follows:

- Divide the movie details page into three areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Movie details page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/hD2H9zooSNObbPVLP7lnzw/en-us_image_0000002824004315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEB28491A27F0C497115458814BBED9D09833493C664EA9FE132228421DFBB65) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/859oGS2DT_6WZLxvXidtkg/en-us_image_0000002824004323.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9581BE30C237DE5910E8DEE5B15BEBABC46859DB93A5B5982C11A3DD989E02BA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/8HL79JaxQhCH6pqeFYA6SA/en-us_image_0000002823964335.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=71433DBC2D79EE307B3BA119313113CEB01FC7B4DC3F40CD46F6A6E5F30A5CC3) |
  The following table describes the three basic areas on the movie details page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Functional area on the top | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. |
  | 2 | Movie information | The grid layout of responsive layout is used. The [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component is used to implement the orientation layout and the **aspectRatio** attribute is set to implement the scaling capability. |
  | 3 | Movie details area | The **Column** component is nested within the **Tabs** component. For different module titles, the [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area. Same as "Suggested searches" in "Long Video", the content can be extended using the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component. |

**Movie Theater Selection Page**

The movie theater selection page displays a list of movie theaters for users to choose from, and provides movie poster previews for easy switching. Based on the UX design diagrams for the movie theater selection page on different devices, you can design the page as follows:

- Divide the movie theater selection page into three areas. The display effects are as follows.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Movie theater selection page - Paradigm 1 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/--W2dFO6Tdq9dBs-v4O5qA/en-us_image_0000002823964333.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2E0295B6A69D8AAB8FEB6526612597A0F9082C6615E7BB0AA4F0A6E2047737D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/YZCWHRyCTSO45AjkW08ACQ/en-us_image_0000002795564238.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA83C9CB6039E4A64267EB744AA2E8165822B156223C9EA379218D249F886291) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/wHjYtys6ShSIL31gQKPMfQ/en-us_image_0000002795564286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=16ABB9B093F80E75EB125B54362B492DDDCAABDBA8566AED99ADB35D702D00AF) |
  The following table describes the three basic areas on the movie theater selection page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Functional area on the top | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. |
  | 2 | Movie poster | The [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component is used. You can specify the **displayCount** attribute to implement the proportional scaling capability and set the **aspectRatio** attribute to implement the scaling capability. |
  | 3 | Movie list | The [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) and [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) components are used to implement the repetition layout. |

**Home Page - Recommendation Page**

The recommendation page on the home page displays brief information about recommended images and texts. The number of displayed columns varies depending on the device, so more information can be displayed on the device with a larger screen. Based on the UX design diagrams for the recommendation page on different devices, you can design the page as follows:

- Divide the home page - recommendation page into three areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Home page - Recommendation page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/yw2qi10cRqqXtDWmzIvBpg/en-us_image_0000002824004257.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=79636AD6D85DB9FE9C4EB3E2378347C31EBDF70FBD430BF3B3B3256FC676432B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/Coi70YhMT8ehIOXLffGFXw/en-us_image_0000002823964311.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F98514E6354743F808FA154E21D4B0F1868148F6650D50B90C6E86B03042AD66) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/Kbj7ag_iQHOqKCoMYEp27g/en-us_image_0000002795404344.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2592A55991CC6726576B3E18729C2E826E8728EF25AD4E4C67BB950A26A5C9AD) |
  The following table describes the three basic areas on the recommendation page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Functional area on the top | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. In addition, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area. |
  | 2 | Recommendation area | The [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) container is used to switch from one column to multiple columns. Specifically, set **columnsTemplate** of **WaterFlow** to **2**, **3**, and **4** at the sm, md, and lg breakpoints, respectively. |
  | 3 | Menu navigation bar | Breakpoint changes are listened to adjust the position of the menu navigation bar. |
  **Home Page - Follow Page**
  The home page - follow page displays a list of followed accounts and their latest image-text posts. Three design paradigms are provided for you to choose from. Based on the UX design diagrams for the home page - follow page on different devices, you can design the page as follows:
  - Divide the home page - follow page into four areas, as shown in the following figures.
    | Item | sm | md | lg |
    | --- | --- | --- | --- |
    | Home page - follow page - paradigm 1 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/h60ZX5d_TbGbVZhNyZ-aLg/en-us_image_0000002823964301.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=51C42E78E0E55B28CD2974DBCBD9EF3C6222BD4FE97BD830F358A758333CE9AC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/bdhRSlsxSYeAIzbItxkmkA/en-us_image_0000002823964343.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD7F58116FF8498AF164076F81B68722FBB4BE8344CD31785F290DCB0A6C8A35) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/W0lwUtdyRuWP-oYSZ684_Q/en-us_image_0000002795564248.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C509009C104B4E0893E2FA4716972AD3749F86CF92C8276183DD49726D51308) |
    | Home page - follow page - paradigm 2 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/7JCHUq6gSDWC9kCbbuAeEg/en-us_image_0000002824004255.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8DD9D696E9F51FAD79563F0F627C81732D156E6EC22EA3C9B31A97DD7B0993F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/ymzq0TYCTYa15m-Q--KqLA/en-us_image_0000002824004329.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9DCA2A49422F2DFF6B0E5CA5BB5D67B9E9C801A5858C5D553190663D1183B79) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/Rtk3iMhgTTSsdv0fSUfg-A/en-us_image_0000002795404288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D561AC34608A9045B5620D61D6D13882599CA5A0DFA2E40B676BD3FC77F400D0) |
    | Home page - follow page - paradigm 3 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/j1Prl14uQgCN8fnLt1L3Zg/en-us_image_0000002824004289.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5CB52CB4FD4D8AD192533294FA5473D858E2E04B5E0676FFD1A20C3F6AA95D7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/RfHcxsljQQyzqipLsc3ucg/en-us_image_0000002823964337.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4181F580EF1249925A88C5E6A064CC557E10353EDA3EFF24D1856AA0D1B8F9E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/VSm2GcjeRNaETTaXY2X5bg/en-us_image_0000002824004309.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC1E75BB2706F45FF91F5940D9E5B3BC975C11D3CF5E4B707177250C8213F3B0) |
    The following table describes the four basic areas on the home page and their implementation solutions.
    | No. | Area | Implementation |
    | --- | --- | --- |
    | 1 | Functional area on the top | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. In addition, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area. |
    | 2 | Follow list | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the extension capability. |
    | 3 | Follow details | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the repetition layout. |
    | 4 | Menu navigation bar | Breakpoint changes are listened to adjust the position of the menu navigation bar. |

**Short Video Details Page**

The short video details page is used for video playback. This page provides functional buttons and an area for users to input comments while watching videos. Based on the UX design diagrams for the short video details page on different devices, you can design the page as follows:

- Divide the short video details page into four areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Short video details page - example 1 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/5M_kLKomSTWcFVFMS9cCVQ/en-us_image_0000002795404346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=21B9D3F71684C906EFE2FC5C0D361C521753EB72BAC2BAD437FBC64496623270) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/QOkvgMd7QwCyqzZonFyIcg/en-us_image_0000002824004291.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=996C781DD16EEFCA00EA87D63E22FA983E0A446BE0626115723060D0398A0D5D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/TLfjm3VESUOLioPtzvml8g/en-us_image_0000002824004293.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB94B734532CB21722E100BF3833EBCA3E43CCB7AE12A3C7F510DC90346FF57D) |
  | Short video details page - example 2 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/segoe_tUTC2fV-SiXwbiqA/en-us_image_0000002795404316.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E17273105A0FDB764ED9B4C636665A68663354EA980C38E09E189CA307F3913) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/duC4uCWmQ_eSR6nyArtyMA/en-us_image_0000002795564244.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A502B8B464BDB9E6BF663899354550F437AD5ACE90499D99F97493CBB1EA325) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/FJhm20XMTR6R9dQj4TnPEQ/en-us_image_0000002795404292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C2437E92E23787BB269296AA0EFEC19DE14886A33EB00CBB01EDE7E14AEBEF6) |
  | Sidebar - comments | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/wUEpTfH9RAu0ibnrlWfM-g/en-us_image_0000002795404358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=325E987645037F77783DB123243ABCA8815A9446D35104500FD63F8E6A1E1798) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/NS-iJ00MR6iR3uKApDj4LQ/en-us_image_0000002824004277.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2DDD2C8898DA9EBB77A0E05B8C244589267C418F2CDD423C98C9DBF43B40491) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/y9zKj1wxQ1CotmS2YO23uQ/en-us_image_0000002824004319.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2AF551092B8FCB9C450A53A75798A14FEEA94B7E5AF1909EBDA9762E6A71110) |
  | Short video details page - tab information bar |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/rP11ZvIuQByNxKddy_MlHw/en-us_image_0000002823964299.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F46788F7576C66CF9B4978A5001F7E98385E617B52DE1457ED457BC5CA1FC3BE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/3EJK0G-cSNmiX5exmo_f4A/en-us_image_0000002823964293.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEDBFFB6068FBA6EB39F5E1C5982BC3D7A49FF5F74244E9D78028FA7430285F0) |
  The following table describes the four basic areas on the short video details page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Short video display area | The [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component is used to implement the stacking effect of the **Video**, **Text**, and **Image** components. **.align(Alignment.Center)** is used to make the **Video** component centered. |
  | 2 | Menu navigation bar | Breakpoint changes are listened to adjust the position of the menu navigation bar. |
  | 3 | Video comment area | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the repetition layout. At the sm breakpoint, the **bindSheet** component is used to implement semi-modal layout. At the md and lg breakpoints, the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component is used to implement left-right layout. |
  | 4 | Tab information bar | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the repetition layout. |

**Live Streaming Page**

The live streaming page displays live streaming and user comments. The background is blurred to provide users with a more immersive viewing experience. Based on the UX design diagrams for the live streaming page on different devices, you can design the page as follows:

- Divide the live streaming page into three areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Live streaming page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/0vlspwYgT22tMlhkJzJUEw/en-us_image_0000002823964283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D12E1AE1B4ADF6F3301CD394840D91AA7388908C3AD8F916DD5678EBB0A980F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/FtFZ2AAMSjqATHEH70Mnyw/en-us_image_0000002823964313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=683379134E0D02820D77054D36E0E8A021A07CEB27AD9B94B4EE5D1E8C47DD5A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/_K1tvhEyQsKsWxYBwH1OiA/en-us_image_0000002824004325.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6B6F881FBE71068822045D546245C38BCFF9F6907408085FCCBA582BDEF06B5) |
  The following table describes the three basic areas on the live streaming page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Live streaming area | The [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) container component is used to implement the stacking effect of the **Video**, **Text**, and **Image** components. **.align(Alignment.Center)** is used to make the **Video** component centered. The code for blurring the background is provided later. |
  | 2 | Comment area | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the repetition layout. |
  | 3 | Comment input area | The [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component is used. |

- Live streaming area with background blurred
  ```
  SideBarContainer(SideBarContainerType.Embed) {
    LivingComments()
      .width(this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG ?
      CommonConstants.FORTY_PERCENT_STRING : CommonConstants.THIRTY_SEVEN_PERCENT)
    LivingHome()
  }
  .width(CommonConstants.FULL_PERCENT)
  .backgroundImage($r('app.media.fm2_img'))
  .backgroundBlurStyle(BlurStyle.BACKGROUND_THICK, {
    colorMode: ThemeColorMode.DARK,
    adaptiveColor: AdaptiveColor.DEFAULT
  })
  .backgroundImageSize({
    width: CommonConstants.FULL_PERCENT,
    height: CommonConstants.FULL_PERCENT
  })
  ```

**Image-Text Details Page**

The image-text details page displays product details. Based on the UX design diagrams for the image-text details page on different devices, you can design the page as follows:

- Divide the image-text details page into seven areas, as shown in the following figures.
  | Item | sm | md | lg |
  | --- | --- | --- | --- |
  | Image-text details page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/TY8zuRAJQz6KZBNkRlpb3Q/en-us_image_0000002795564270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=765B37EE83398183619165CE719A87806E68FCA51893427B3C31E166E8524400) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/s0mK4923S2qapw3WpR_23g/en-us_image_0000002823964279.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3D9EA6726972B798F99F9D8B8CE6866DEEA17475DCB5BD654049389FBA07E6A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/kYqO8EOyQNKOyzqula6LnQ/en-us_image_0000002824004275.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E4EDAAE81F1F126A75FE7BFA1884F75E86A8DC2C882D2B73B1F8D013C824DCD) |
  | Image-text details page - Image above text |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/Vo3egrt7T2-9ICzYyJ2wTg/en-us_image_0000002823964307.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B1A0C433A793702B25DA949A67EEFED6D2DE13968D2B257E9E99988F7851D44) |  |
  | Sidebar - Product details |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/ggCPFnhQRmy5EteEF1CQmA/en-us_image_0000002795564228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D7D60A49753633AB8DEF941CDF096301FBFE42947AC9459766BD8F24BB9B083) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/tN7wSCwJRpu681FHpY5mcw/en-us_image_0000002795564276.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AAFEACF227660312CAFEECFCFC43E0BC60CF6A4EE11948C960046497848A229) |
  | Sidebar - Profile |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/JIrXe7MwQMWatuYxIXjFlg/en-us_image_0000002795404308.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FA0595AEA524CD1DFF95D590E3DD6838D79F8CF8FA4D411E3C6551BC3EDEB20) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/QNNxPv62QxmY5beuOAT6Pg/en-us_image_0000002795564246.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCBC63C2E661892C4ADD57D3A471EF880C7889BB11C353E6E68762E2842D6B38) |
  The following table describes the seven basic areas on the image-text details page and their implementation solutions.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Functional area on the top | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. In addition, the [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill the blank space in the middle area. |
  | 2 | Image area | The [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component is used. You can set the **aspectRatio** attribute to implement the scaling capability. |
  | 3 | Article details | The **Column** component is used to display article details. |
  | 4 | Functional area at the bottom | The [stretching capability](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力) is used to control element sizes based on breakpoints. |
  | 5 | Comment area | The **TextInput** component is used. |
  | 6 | Product details | The **Column** component is used. The **aspectRatio** attribute is set to implement the scaling capability. |
  | 7 | Profile | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the repetition layout. |
- There are three image-above-text paradigms, and you can adjust them through the swiper component.
  | Paradigm 1 | Paradigm 2 | Paradigm 3 |
  | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/RfztNx7ESwahHmE9qVXWFQ/en-us_image_0000002824004305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADF63CDE4ED1B1B8F06F0F220EC38D1FB6E11CF5B427CBFAF46E91CAE2E8CA76) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/BQZqJ76_Qr2aoxWLThKD8g/en-us_image_0000002824004301.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=25715DA37371E02A331F2C91B191B6A09228B0BB76474F1189E28EB80B1370A5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/_mXXVC61QCaclfpOaOcIkQ/en-us_image_0000002823964297.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C28394B8D736165F0AFF271AC84A0599FAADC37DA42E8ADCB18FF074BAF71079) |
- Interaction effects
  | Tap to Zoom | Swipe to Zoom with Two Fingers | Swipe Up for Immersive Browsing |
  | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/S-VrIZpHRbOR32duJY6oFQ/en-us_image_0000002795404312.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B75B818D1796762D95E02FAD010BF68BE2ED317CD25C645AC92756D3BDD9E7BA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/PefqPKOlQG6KyNn5C4Z6uQ/en-us_image_0000002824004321.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6085D146A26F77A02B80A7075EF8D9C437C8FD0EE6466396A08995CB6F6CE2A5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/Ivow1825QLaxhWb2xtpnMg/en-us_image_0000002824004281.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFD3AB37834CB15067B7B9733445ABA8A44FC70E43DFCF11A0BA141E33E4564C) |
  ```
  Image(item)
  // ...
    .onClick(() => {
      this.getUIContext().animateTo({
        duration: CommonConstants.ANIMATE_DURATION,
        curve: Curve.Friction
      }, () => {
        this.isFullScreen = true;
        this.fullImageIndex = index;
      });
    })
    .gesture(
      PinchGesture({ fingers: 2 })
        .onActionUpdate((event: GestureEvent) => {
          this.getUIContext().animateTo({
            duration: CommonConstants.ANIMATE_DURATION,
            curve: Curve.Friction
          }, () => {
            this.isFullScreen = true;
            this.fullImageIndex = index;
          });
        })
    )
  ```

#### Sample Code

- Convenient Life
