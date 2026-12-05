---
title: "News & Reading"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-news-read
fileName: multi-news-read
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:33"
---
# News & Reading

#### Overview

This section describes how to use the three-layer architecture, breakpoint listening and adaptive layout to adapt a set of code in the news & reading app across different devices, such as bar phones, foldable devices, tablets, and PCs Currently, this app is compatible with the following devices: bar-type phones, widescreen foldable devices, bi-fold devices, tri-fold devices, tablets, and PCs.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and mobile/PC page development, helping you develop news & reading apps that can be deployed on multiple devices.

- UX Design: describes the key points of responsive design for news & reading apps and how the multi-device preview works.
- Project Management: describes how to build a code project of one-time development for multi-device deployment based on a layered architecture, clearly defining the logic of each layer through a clear directory structure and and encapsulating common capabilities such as window breakpoint listening.
- Mobile Pages and PC Pages: describe the design principles and specific implementation methods of window adaptation, page development, and interactive development on different device pages by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the UX design of the news & reading apps, see the design guide for [news & reading apps](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples4-0000001746657290). The app uses a single-column vertical layout on bar-type devices, a dual-column grid layout on foldable devices and tablets, and a split-view layout of a sidebar plus content area on PCs. The following figure shows the multi-device news reading UI on different devices.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/KgFZ0xaGRzm4Ts-d6HArag/en-us_image_0000002823965277.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEBFA74A2D5728E6885E2A9F8BAA01F438161E78FE5F61F44F58CE61D2764A12)

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **common** (common capability layer), **features** (basic feature layer), and **products** (product customization layer). Each layer has clear responsibilities, providing developers with a clear, efficient, and scalable design architecture. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Then, modify the project based on the development requirements of the news & reading app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

When creating a project, you may encounter the problem of how to divide the project structure directory. Considering the reusability and maintainability of the project, this topic uses the news & reading app as an example to provide a recommended solution for reference.

The HarmonyOS project architecture uses a tiered architecture encompassing three layers: product customization layer, basic feature layer, and common capability layer. It provides a clear, efficient, and scalable design architecture. For details, see the logical design in [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

The news & reading app organizes its directories based on the three-layer project architecture of **common**, **features**, and **products**. The design of each layer is as follows:

- products layer: The news & reading app needs to be compatible with the following devices: bar-type phones, widescreen foldable devices, bi-fold devices, tri-fold devices, tablets, and PCs. The UI layout of the PC differs greatly from that of other devices. Therefore, a HAP named pc is created at the products layer as the app entry of the PC. The UI layouts of bar-type phones, widescreen foldable devices, bi-fold devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap package named default is created at the products layer as the app entry for these devices.

- features layer: The news & reading app mainly consists of the two core service modules of recommendation and newsdetail. A HAR package is created at the features layer for the two service modules, which can be referenced by the products layer as required. These service modules are independent of each other, facilitating subsequent maintenance and iteration of the project.
- common layer: A basic capability HAR package is created at the common layer to implement code reuse and reduce redundancy. This layer encapsulates basic capabilities shared by multiple modules, such as common constants, window management utilities, and utilities for obtaining breakpoint values. Upper-layer modules can directly call these capabilities.

The project structure is as follows:

```
├──common                          // Common capability layer
│  └──src/main/ets
│     ├──components                // Common UI components (such as NewsCard)
│     ├──constants                 // Public constants (such as breakpoints)
│     ├──types                     // Data contract APIs
│     └──utils                     // Utilities such as windows, breakpoints, and logs
├──features                        // Basic feature layer
│  ├──recommendation               // Home page recommendations
│  │  └──src/main/ets
│  │     ├──constants              // Recommended constants
│  │     ├──model                  // Recommended data
│  │     ├──page                   // Recommended home page
│  │     ├──view                   // Home page UI components
│  │     └──viewmodel              // Home page status
│  └──newsdetail                   // News details
│     └──src/main/ets
│        ├──constants              // Details constants
│        ├──model                  // Details data
│        ├──view                   // UI component of the details page
│        └──viewmodel              // Details page status
└──products                        // Product customization layer
   ├──default                      // Default product (bar-type phone/foldable devices/tablet)
   │  └──src/main/ets
   │     ├──defaultability         // Default entry ability
   │     └──pages                  // Pages (home page and details)
   └──pc                           // PC product
      └──src/main/ets
         ├──pages                  // PC pages
         ├──pcability              // PC entry ability
         ├──view                   // PC title bar component
         ├──viewmodel              // PC view model
         └──window                 // PC window management
```

#### Mobile Page

This section describes how to use layout capabilities to adapt a set of pages in the news & reading app across different devices, such as bar-type phones, widescreen foldable devices, bi-fold devices, tri-fold devices, and tablets. In addition, this section describes the window adaptation solutions for the preceding devices, as well as the interaction and function development of each page.

#### Window Adaptation

- Window mode
  The multi-device news & reading example provides the full-screen, split-screen, floating window, and freeform window modes for different devices. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system without any special design. By monitoring window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes, such as the full-screen, split-screen, floating window, and freeform window modes.

- Window orientation
  You can set the window orientation of your app by using [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9). For a news & reading app, set the [Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#orientation9) parameter to **FOLLOW_DESKTOP** so that the app rotates with the desktop. With this rotation policy, on bar-type phones, only the portrait mode is recommended. On large screens, such as bi-fold (unfolded), tri-fold (unfolded), and tablets, rotation in four orientations controlled by the rotation switch in Control Panel is recommended. For details, see [Controlling the Display Orientation Using Window Properties](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-direction#section714419371037).

- Immersive window
  For better visual experience, the status bar at the top of news & reading apps is usually set to be globally immersive. You can implement the immersive windows in different modes (full-screen, split-screen, and floating window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You can implement the immersive windows in full-screen, split-screen, and floating window modes using [setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) and dynamically avoid the safe area.

#### Home page - Recommendation page

The recommendation page on the home page contains multiple content blocks, such as the hot news, hero carousel, text above image widget, and news list. On bar-type phones, these blocks are arranged vertically in a single column. On foldable devices in unfolded state and tablets, these blocks are displayed in a dual-column grid, and the display and hiding of summaries needs to be controlled. Additionally, the arrangement of the search bar and sub-tab bar at the top needs to switch with the horizontal breakpoint.

Below shows the effects on different devices.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Horizontal/Vertical Breakpoint** | **sm/md** | **sm/lg** | **md** | **lg, xl** |
| Home page - Recommendation page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/lCjKwAwAR_GL0u9kVsshXA/en-us_image_0000002795565230.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D183B670DB083A448BF5441921ABDAD803CF6527FCCCD0B12507FC231DBA1A67) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/9dgAaKBkSJqXVWGeYBN5PA/en-us_image_0000002823965279.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0876983F67666B73C83E097471386D8B0CF3164B75AB5132E0F47216DE42007) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/LzvQY5uNSJ-ozMwex--RwA/en-us_image_0000002795405292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=21CE496696A2B610DC74B674EDBCB019FCCDE3B0660E475A2C76FD372EEFBDC2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/FUAIadSwQjqbn1fIsC8I3Q/en-us_image_0000002824005265.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=825199726199F6C4EABAC82F39977AD1A7E6FB6A1D35C9EE07A4BB8174BD5BE8) |

**UI Development**

The following table describes the details and implementation solution of each area on the recommendation page of the mobile home page.

| No. | Area | Implementation |
| --- | --- | --- |
| 1 | Top tab and search box | Use the [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) component to implement this feature. At different horizontal breakpoints, implement the top-down or left-right layout of the search box and tab by setting the span and order of **GridCol**. For bar-type phones, the search box occupies the entire row and is above the tab. For PuraX cover screens or when the horizontal breakpoint is md or higher, the tab is placed on the left of the search box. |
| 2 | Hot news | Use the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component to implement this feature. Use the **lanes** attribute to set columns based on the breakpoint. Implement one-column layout when the breakpoint is md, two-column layout when it is md, and three-column layout when it is lg or xl. |
| 3 | Hero carousel | Use the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component to implement this feature. Use the **displayCount** attribute to set the number of displayed items based on the breakpoint. Display one item when the breakpoint is sm, two items when it is md, and three items when it is lg or xl. |
| 4 | Text above image widget | Use the **Column** component to vertically arrange the title and multiple images to create a widget with text above the image. Display one item when the horizontal breakpoint is sm or md, and display two items side by side using the **Row** component when the breakpoint is lg or xl. |
| 5 | News list | Display the news list in a single column when the horizontal breakpoint is sm, and use the [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) component to display the news list in two columns when the breakpoint is md or higher. |
| 6 | Bottom/Side tab | Use the [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component to implement this feature. Configure the [bar floating style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) and immersive light effect for the bar. Devices that do not support this effect will automatically degrade. |

#### News Details Page

The news details page consists of the article and comment area. On bar-type phones, the article and comment area are arranged vertically. On large-screen devices, they are displayed side by side, and the comment area is at the sidebar that can be scrolled independently. The [immersive light effect](https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-antipeep-protection) is used for the bottom floating toolbar on devices running API 26 or later. On devices running earlier versions, the background is blurred.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Horizontal/Vertical Breakpoint** | **sm/md** | **sm/lg** | **md** | **lg, xl** |
| News Details Page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/y5lhzDgETBekGA8avFte4g/en-us_image_0000002824005263.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE07756161E082DE6F2840A0BABC43DB188331C74A129124E46D3CB3749A2424) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/ouYuWQVwQxuOOdl8Q73QEA/en-us_image_0000002824005269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E7A82D5CB1071B4E202663750B4385EDBFF6F7C2D9F29E26F263B706DFFC70E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/s7K4D0qwRVWCJYsjhnFz9A/en-us_image_0000002823965275.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=944049C630C8B417B71F70939E2EF12BFAE5F170B91C05BCBACD1FED5D197243) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/40Vq4oS-QEOA9XioE1btVw/en-us_image_0000002823965273.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=57449FE2A4533AAFAC66F5CA40529DA603A493BAB1B743AA7DDE3542F092B4B4) |

**UI Development**

The following table describes the details and implementation solution of each area on the mobile news details page.

| No. | Area | Implementation |
| --- | --- | --- |
| 1 | News title and author area | Use the **Column** component to vertically arrange the news title and author row. In the author row, use the **Row** component to horizontally arrange the profile picture, name, release time, and follow button. Adjust the padding based on breakpoints. |
| 2 | Content area | The text and text are displayed in scrolling mode using the [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component. On small screens, the content area is vertically stacked with the title and comment area. When you scroll on the small screen, these parts move together. |
| 3 | Comment area | Use the **List** component to display the comment list. When the horizontal breakpoint is md or higher, the comment area is placed in the sidebar on the right of the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component and moves independently when you scroll on the screen. When the horizontal breakpoint is sm, the comment area is stacked below the text. |
| 4 | Bottom floating toolbar | Use the **Stack** component to float the toolbar above the content. For API 26 and later, use the [systemMaterial()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) method to implement the immersive light effect. For earlier versions, use the [backgroundBlurStyle()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9) method for degradation and blurring the background. |

#### PC Pages

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop news & reading apps for PCs. Most of the interaction logic of news & reading apps on PCs is similar to that on mobile devices. This section only describes the differences.

#### Window Adaptation

- Window mode
  News & reading apps support full-screen and freeform window modes on PCs. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). By using responsive components within the app, the layout can automatically adapt to the window size in both full-screen and freeform window modes.
- Immersive window
  According to the UX design specifications, the immersive effect needs to be implemented in both full-screen and freeform window modes. For details, see [Immersive Window](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive). In full-screen mode, the immersive effect is implemented by calling [window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9). In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the page content extends to the title bar area, achieving an immersive display effect.

#### Home page - Recommendation page

On the home page of the PC, the tab bar is displayed on the left, and the content area is displayed on the right. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/wfAl2JxZSea3Bm6dY8XQTQ/en-us_image_0000002795565228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F84FED4602FAD5A9EEE8155EBAA808E4A1B369717F4DC0D3D79AE5DD525ED09A)

**UI Development**

The layout of the recommendation page on the home page for the PC is basically the same as that for mobile devices. The page mainly consists of the following areas:

| No. | Area | Implementation |
| --- | --- | --- |
| 1 | Immersive title bar | Use [window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) to make the content occupy the title bar area, and [window.setWindowDecorVisible()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11) to hide the default decoration. Use the **Stack** component to implement the layout. The app icon and name are displayed on the left, and the top tab, plus sign (+) button, and search box are placed on the right, avoiding the three-button area. |
| 2 | Left tab bar | Set **vertical** to **true** for the left [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component to display the tab bar vertically. |
| 3 | Content area | The layout is the same as that on mobile devices at the xl breakpoint. For details about the implementation solution, see the [recommendation page on the home page](#section197614546219) for mobile devices. |

#### News Details Page

On the PC news details page, the news content is displayed on the left, the comment area is displayed on the right, and the toolbar is embedded at the bottom. The running effect is shown in the figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/8rXna2ImQuC1cBjIIRaLRg/en-us_image_0000002795405290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=73A8E0ECBD7C569794E6A7B6B92F5B307A8477B46B0ED6982FF1CCB6BE338262)

**UI Development**

The layout of the news details page for the PC is basically the same as that for mobile devices. The page mainly consists of the following areas:

| No. | Area | Implementation |
| --- | --- | --- |
| 1 | Content area | The left part has the same layout as that for mobile devices at the xl breakpoint. For details about the implementation, see the [news details page](#section1813183410226) for mobile devices. |
| 2 | Functional area at the bottom | The function buttons are placed horizontally at the bottom of the content area as an embedded toolbar, which is part of the normal layout and does not float to block content. |
| 3 | Comment area | The right part has the same layout as that for mobile devices at the xl breakpoint. For details about the implementation, see the [news details page](#section1813183410226) for mobile devices. |

#### Sample Code

[Multi-Device News Reading UI](https://gitcode.com/HarmonyOS_Samples/multi-news-read/blob/master/README_EN.md)
