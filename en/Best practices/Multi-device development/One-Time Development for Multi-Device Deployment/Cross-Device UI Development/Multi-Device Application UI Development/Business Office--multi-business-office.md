---
title: "Business Office"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-business-office
fileName: multi-business-office
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:50:53"
---
# Business Office

#### Overview

This topic uses business office apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development. The typical pages of such apps include the entry, notepad, notes summary, notes, and calendar pages.

- Core features:
  [Sidebar visibility](#li46232105014): Listen for breakpoint changes and set the **SideBarContainerType** attribute of the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component or modify the **showSideBar** attribute to show or hide a sidebar at different breakpoints.
  Split-view layout: Use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component to listen for breakpoint changes and modify the **mode** attribute of the **Navigation** component based on these breakpoints or states. This way, the layout can switch between single-column and dual-column views.
  Grid card: The [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component is used to divide the parent component into different columns at different breakpoints to implement the proportion capability of adaptive layout. For details, see the implementation solution of recommended videos on the [home page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#section109591922155720) of the multi-device long video page.

- Key scenarios:
  Entry - multi-instance: Listen for breakpoint changes and set the **listDirection** attribute of the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component to **Vertical** at the sm breakpoint and **Horizontal** at other breakpoints. In this way, the entry components can be arranged horizontally or vertically according to different breakpoints. Use [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability) to start a new instance when a child component is tapped.
  Notepad - sidebar visibility: Listen for breakpoint changes and set the **SideBarContainerType** attribute of the **SideBarContainer** component or modify the **showSideBar** attribute to show or hide a sidebar at different breakpoints.
  Calendar - navigation changes (single/dual-column switching): Listen for breakpoint changes and modify the **mode** attribute of the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component based on these breakpoints or states. This way, the layout can switch between single-column and dual-column views.

The following sections provide reference examples from the perspectives of [UX design](#section896911343456), [architecture design](#section35961357151114), and [page development](#section183977201404), helping you develop business office apps.

Before reading this topic, you need to be familiar with the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview) for page development. The following sections describe how to use them in app development.

#### UX Design

In this example, a business office app comprises pages such as entry, notepad, notes summary, notes, and calendar. The following figure illustrates the app's basic service logic on a tablet.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/XE7KtVX0T3SbIEYJEiVERw/en-us_image_0000002795404498.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4788C6CBA4353271ECC9BDAC544E7CFB40EF0EE4849CBE68921D94483966CBF)

#### Architecture Design

The HarmonyOS project architecture uses a tiered architecture encompassing three layers: product customization layer, basic feature layer, and common capability layer. It provides a clear, efficient, and scalable design architecture. For details, see the logical design in [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Page Development

This section describes how to use layout capabilities to adapt a set of pages in the business office app across different devices, helping you develop business office apps from scratch.

#### Entry

- Divide the entry page into two areas, as shown in the following figures.
  | Horizontal Breakpoint | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/rYnaDq_OSJCL7XI1yGsmJw/en-us_image_0000002823964489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6D6CC61933F518B1EC8010FF279ED4A900CB5541EA855E41DDF4653CE6D5843) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/bRg5ljJMT82a6ueBbLoFfw/en-us_image_0000002795564436.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A1ADC750E42B6F9DD01303105D77C57E67C594BE3BB0120A17D6992AFAD28B8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/iT9w3AIzQQa730haxFtMkg/en-us_image_0000002823964485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB02C3714314845E1957F44F1694D1C3F8933B8E3BB3CD37BBB338F40C271F0C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/l1MejUCfQsGAcJP8uJhQaQ/en-us_image_0000002824004473.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C526CF7AE4865B84ACB7B973687E00FB8B00095FC0492EBC10B3FC042C229480) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Title | The [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component is used. |
  | 2 | Multi-instance entry | The **listDirection** attribute of the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is set to **Vertical** at the sm breakpoint and **Horizontal** at other breakpoints. In addition, [startAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability) is used to start a new instance when a child component is tapped. |

- Multi-instance entry
  Listen for breakpoint changes and set the **listDirection** attribute of the **List** component to **Vertical** at the sm breakpoint and **Horizontal** at other breakpoints. In this way, the entry components can be arranged horizontally or vertically according to different breakpoints. Use **startAbility()** to start a new instance when a child component is tapped.
  ```
  Column() {
    // ...
    List() {
      ForEach(this.directory, (item: DirectoryItem, index: number) => {
        ListItem() {
          Column() {
            // ...
          }
          // ...
          .onClick(() => {
            if (index === CommonConstants.COMMON_ZERO) {
              let want: Want = {
                bundleName: this.bundleName,
                abilityName: 'SecondAbility'
              };
              let option: StartOptions = { displayId: CommonConstants.COMMON_ZERO };
              this.context.startAbility(want, option);
            } else {
              let want: Want = {
                bundleName: this.bundleName,
                abilityName: 'ThirdAbility'
              };
              let option: StartOptions = { displayId: CommonConstants.COMMON_ZERO };
              this.context.startAbility(want, option);
            }
          })
        }
        // ...
        })
      }, (item: DirectoryItem) => JSON.stringify(item))
    }
    // ...
    .listDirection(this.breakPoint === CommonConstants.BREAK_POINT_SM ? Axis.Vertical : Axis.Horizontal)
  }
  ```

#### Notepad

- Divide the notepad page into six areas, as shown in the following figures.
  | Horizontal Breakpoint | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/aWnugy4TRUiIhAfROntx3w/en-us_image_0000002795404492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1327999ABFB22FAE14AD7C6C84A255C0EDFF5F87EAAEF9AAF22447172085F20) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/92BYqT2SQ5mU4RTl4TGySA/en-us_image_0000002795564444.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1D1C6278E5B101DFF6F97AC60A69A8F848075CDC18C37F7EEEF22E833894B04) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/hsPQCR3bQQiVXOeCs8anqw/en-us_image_0000002823964497.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9680658A4E59B9E676C3EAC29E8ADC060E1821D52B9DD64EA42FA635B513A258) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/9YgfETB0Q4OBNHbp_WZ9Xg/en-us_image_0000002823964503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=000855FA43E79D4CAEDEF8DC0BF72A4CFAE9A2AA44379BAAA2808DE06ABF9ABC) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Sidebar | Listen for breakpoint changes. The **SideBarContainerType** attribute of the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component is set to **Embed** at the lg breakpoint and **Overlay** at other breakpoints. In this way, the sidebar is displayed in different types at different breakpoints. For details about the code, see [Sidebar display type changes](#li46232105014). |
  | 2 | Sidebar visibility component | Breakpoint changes are listened. The **showSideBar** attribute of the **SideBarContainer** component is set to display or hide the sidebar. For details about the code, see [Sidebar display type changes](#li68811147079). |
  | 3 | Navigation page | Add the **NavDestination** page information to the stack through the routing stack [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) of the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component. In this way, the **NavDestination** page is displayed. |
  | 4 | Navigation content page | **NavDestination** page information. |
  | 5 | Navigation content page - Control button | The **onClick** event is added to the control button. The value of the **mode** attribute of the **Navigation** component is changed through the custom variable **notesNavMode**, and the value of the **showSideBar** attribute of the **SideBarContainer** component is changed through the custom variable **sideBarStatus**. In this way, display or hiding of the sidebar is controlled, thereby implementing an effect of displaying or exiting the content page in full screen. For details about the code, see [Navigation content page - control button](#li14995047141210). |
  | 6 | Button component | Listen for breakpoint changes. Different breakpoints are displayed in different positions. |

- Sidebar display type changes
  Listen for breakpoint changes. The **SideBarContainerType** attribute of the **SideBarContainer** component is set to **Embed** at the lg breakpoint and **Overlay** at other breakpoints. In this way, the sidebar is displayed in different types at different breakpoints.
  ```
  SideBarContainer(this.breakPoint === CommonConstants.BREAK_POINT_LG ? SideBarContainerType.Embed :
  SideBarContainerType.Overlay) {
    // ...
  }
  ```

- Sidebar visibility changes
  Listen for breakpoint changes. The **showSideBar** attribute of the **SideBarContainer** component is set to display or hide the sidebar at different breakpoints.
  ```
  .showSideBar(this.breakPoint === CommonConstants.BREAK_POINT_LG ? this.arrowStatus : false)
  ```

- Navigation content page - control button
  The **onClick** event is added to the control button. The value of the **mode** attribute of the **Navigation** component is changed through the custom variable **notesNavMode**, and the value of the **showSideBar** attribute of the **SideBarContainer** component is changed through the custom variable **sideBarStatus**. In this way, display or hiding of the sidebar is controlled, thereby implementing an effect of displaying or exiting the content page in full screen.
  ```
  Row() {
    if (this.arrowStatus && this.breakPoint !== CommonConstants.BREAK_POINT_SM) {
      Column() {
        // ...
      }
      // ...
      .onClick(() => {
        this.notesNavMode = NavigationMode.Stack;
        this.arrowStatus = false;
        this.sideBarIsShown = false;
      })
      // ...
    } else {
      Column() {
        // ...
      }
      // ...
      .onClick(() => {
        if (this.breakPoint === CommonConstants.BREAK_POINT_SM) {
          this.notesPageInfos.pop();
        } else {
          this.notesNavMode = NavigationMode.Split;
          this.arrowStatus = true;
        }
        this.sideBarIsShown = true;
        if (this.breakPoint === CommonConstants.BREAK_POINT_LG) {
          this.sideBarStatus = true;
        }
      })
      // ...
    }
    // ...
  }
  ```
- The entire page adopts the split-view layout. When you tap a note list on the navigation page, the note content can be displayed in columns. For details about this feature, see "Bank Wealth Management".

#### Notes Summary

- Divide the notes summary page into four areas, as shown in the following figures.
  | Horizontal Breakpoint | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/u6l6RL_GQ2-JSISHmW2Utg/en-us_image_0000002823964483.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=29A08D4D44E100F62BA4576C0728B70DAA1FB6373450392695BEF88FD152DA00) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/Rce-1ZXLQLOuv1XKVXgnuw/en-us_image_0000002823964491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=22D44E9C31F53FE1EDE61A1D72281C984D801CF4F3EBB10CAD846C076841D4D8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/Q7gSfnR6S1a1M0t3VneX3w/en-us_image_0000002795564450.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF32ED4243F5E4274C74CBA750BBE1E0714AB5627E392B804E150F30817834D6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/wqDYlUJyRwCjvQzD_Kd0rg/en-us_image_0000002824004489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=31CD7EFA56A20845E16834ACC8D4FFB07CCAD21F984D32532030657D6ECDDAFB) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Sidebar | Listen for breakpoint changes. The **SideBarContainerType** attribute of the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component is set to **Embed** at the lg breakpoint and **Overlay** at other breakpoints. In this way, the sidebar is displayed in different types at different breakpoints. |
  | 2 | Sidebar visibility component | Listen for breakpoint changes. The **showSideBar** attribute of the **SideBarContainer** component is set to display or hide the sidebar at different breakpoints. |
  | 3 | Title bar | The [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill in the blank area, implementing the stretching capability. The **setWindowDecorVisible()** API needs to be set for PCs/2-in-1 devices to give way to the three-button area in the upper right corner after the title bar is hidden. |
  | 4 | Notes summary | The [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component is used to divide the parent component into different columns at different breakpoints to implement the proportion capability of adaptive layout. For details, see the implementation solution of recommended videos on the [home page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#section109591922155720) of the multi-device long video page. |

- The entire page adopts the grid card layout. When you tap a note, the note instance is displayed.

#### Notes

- Divide the notes page into three areas, as shown in the following figures.
  | Horizontal Breakpoint | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/ORK18LWCSwKYmmlgeCwHJQ/en-us_image_0000002795404500.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C67F12C556EED7F384E8EA026C30CB97FA912D3B5E24ABF251F508CDB1BF4F6B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/BxpTy2U1SOmniIi4dBM6Ng/en-us_image_0000002824004483.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F690064D0727E94872D7C03F409ADE50ED47E281ED0B88A6C01811AF24FF79B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/DBUMoSM_Q6SD9ARovC8MuQ/en-us_image_0000002824004471.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=037EAD608CC5365AB8F3310E9BFBC18B39122467902EEA7DD57084DC51724B77) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/7bl9NuDnRNytUg1g2QPvCQ/en-us_image_0000002795404504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2792C975B7BCF4C38BB3BB605904EC585C5C284CBBE682EA5B8B37343BCB59B1) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Title bar | You can tap the plus sign (+) to add [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) and [TabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent) to implement the multi-instance effect. The **Blank** component is used to fill in the blank area, implementing the stretching capability. |
  | 2 | Edit button | Listen for breakpoint changes, change the spacing width of child components under the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component accordingly, and set a fixed width. When the tab content under the **List** component exceeds the preset width, partial tab is hidden and more content can be displayed upon extension. |
  | 3 | Note content | **TabContent** of the **Tabs** component is set. |

#### Calendar

- Divide the calendar page into six areas, as shown in the following figures.
  | Horizontal Breakpoint | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | Final effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/MfNLkPXrQWuHD81GWn2vaA/en-us_image_0000002795564432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C9311866D105D10D3E3271CCECA9F5970AEEACD52BE9AC8F0EB12FB7FD8E0C1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/D1sXPpAGTJWP0FeTzXQd3g/en-us_image_0000002824004477.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA2892D44DA69D8E3ACAEC1ABBF5D9FC8C59635850B6B6DECFC2219A6969B5AC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/tG-VVgiSTKKj3YAFX_WI8A/en-us_image_0000002795404510.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA4C4B0D8F506BE8FB85814DA5F852FDC410EE5B76ECF3451948760CCFCCA768) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/ddCkcCRORHy5yJL6tARR3w/en-us_image_0000002795404494.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=207AC85090E1B4FC972DC19366721878EB7CB86D47B652B50420B3A4C17659C9) |
- The following table describes the implementation solutions for each area.
  | No. | Area | Implementation |
  | --- | --- | --- |
  | 1 | Sidebar | The **SideBarContainerType** attribute of the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component is set to **Embed** at the lg breakpoint and **Overlay** at other breakpoints. In this way, the sidebar is displayed in different types at different breakpoints. |
  | 2 | Sidebar visibility component | The **showSideBar** attribute of the **SideBarContainer** component is set to display or hide the sidebar at different breakpoints. |
  | 3 | Title bar | The [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to fill in the blank area, implementing the stretching capability. The **setWindowDecorVisible** API needs to be set for PCs/2-in-1 devices to give way to the three-button area in the upper right corner after the title bar is hidden. |
  | 4 | Navigation page | The [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component is used to set the **columnsTemplate** and **rowsTemplate** attributes to implement the adaptive layout of five rows and seven columns. Add the **NavDestination** page information to the stack through the routing stack [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) of the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component. Listen for breakpoint changes and modify the **mode** attribute of the **Navigation** component based on breakpoints or states to switch between single-column and dual-column effects. |
  | 5 | Navigation content page | **NavDestination** page information. |
  | 6 | Navigation control button | The **onClick** event is added to the control button to modify the **mode** attribute of **Navigation**, thereby implementing the switch between the single-column and dual-column modes and control on the display or hiding of the navigation content page. For details about the code, see [#EN-US_TOPIC_0000002795563742__li12736428201](#li12736428201). |

- Single/Dual-column switching
  Listen for breakpoint changes and modify the **mode** attribute of the **Navigation** component through the **onClick** event of the control button, thereby implementing the switch between the single-column and dual-column modes and control on the display of the navigation content page. In addition, the changes of **NavigationMode** are listened to control page navigation.
  ```
  Row() {
    // ...
  
    if (this.breakPoint !== CommonConstants.BREAK_POINT_SM) {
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
  Navigation(this.calendarPageInfos) {
    CalendarView()
  }
  .navDestination(this.pageMap)
  .mode(this.breakPoint === CommonConstants.BREAK_POINT_SM ? NavigationMode.Stack : this.navMode)
  // ...
  .onNavigationModeChange((mode: NavigationMode) => {
    if (this.breakPoint === CommonConstants.BREAK_POINT_SM || mode === NavigationMode.Stack) {
      this.calendarPageInfos.clear();
    } else if (mode === NavigationMode.Split) {
      this.calendarPageInfos.pushPath({ name: this.selectedItem.date, param: this.selectedItem }, false);
    }
  })
  ```
- The entire page adopts the split-view layout. When you tap a date on the navigation page, events can be displayed in columns. For details about this feature, see "Bank Wealth Management".

#### Sample Code

- Responsive Layouts for Business Office Apps Across Devices
