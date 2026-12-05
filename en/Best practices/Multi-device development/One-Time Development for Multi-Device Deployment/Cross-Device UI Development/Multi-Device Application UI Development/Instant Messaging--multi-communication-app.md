---
title: "Instant Messaging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-communication-app
fileName: multi-communication-app
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:37"
---
# Instant Messaging

#### Overview

This topic uses instant messaging apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development.

The core feature of an instant messaging app is user interaction. The main function modules include chatting, contact management, and social networking. You may face challenges in adapting to different screen sizes and formats when developing apps. This topic provides solutions to common multi-device adaptation issues of instant messaging apps.

Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development, helping you develop instant messaging apps that can be deployed on multiple devices.

- UX Design: describes the interaction logic and design points of instant messaging apps. You can refer to similar design points in other projects.
- Project Management: uses a layered architecture for projects with one-time development for multi-device deployment, clearly defining the logic of each layer. In addition, this section describes the three-layer architecture configuration applicable to instant messaging apps.
- Mobile Pages and PC Pages: describe the design principles and implementation methods of window adaptation and page development by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the UX design of instant messaging apps, see the [social communication](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples2-0000001793536901) section in the multi-device responsive design guide for social communication apps. See the following figure for reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/8RcVwGl-SwaR3Z4_fhqjjA/en-us_image_0000002823964957.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEFED8915A75125197D30DA21ABFCD9E80792E942EC60AFE1C64F28963754E38)

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **products** (product customization layer), **features** (basic feature layer), and **common** (common capability layer). Each layer has clear responsibilities and independent functions, providing developers with a clear, efficient, and scalable design architecture. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Then, modify the project based on the development requirements of the instant messaging app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

The instant messaging app uses the recommended layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: The instant messaging management app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs. The UI layout of PCs differs greatly from that of other devices. Therefore, a hap package named pc needs to be created separately at the products layer as the app entry for PCs. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap package named default is created at the products layer as the app entry for these devices.
- Features layer: The instant messaging app consists of three core service modules: message, social, and user. A HAR package is created at the features layer for the three service modules, which can be referenced by the products layer as required. These three service modules are independent of each other, facilitating subsequent maintenance and iteration.
- common layer: stores basic capabilities such as common constants, route redirection utilities, and window management utilities in a centralized manner to implement code reuse and reduce redundancy. These capabilities can be shared and uniformly called by other modules.

The project structure is as follows:

```
├──common
│  └──commonmultidevicecommunication                                     
│     └──src/main
│        ├──ets
│        │  ├──constants                      // Common constants
│        │  ├──model                          // Common model
│        │  ├──utils                          // Utilities
│        │  └──view                           // Common service components of features
│        └──resources                         // Public resources
├──features                                   
│  ├──commonui                                // Common service component module of products
│  │  └──src/main
│  │     ├──ets
│  │     │  └──view                           // Common service components of products
│  │     └──resources                         // Static routing table resources
│  ├──message                                 // Message module
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──model                          // Data model of the message module
│  │     │  ├──view                           // Message module component
│  │     │  └──viewmodel                      // View model of the message module
│  │     └──resources                         // Message module resources
│  ├──social                                  // Social module
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──model                          // Data model of the social module
│  │     │  ├──view                           // Social module component
│  │     │  └──viewmodel                      // View model of the social module
│  │     └──resources                         // Social module resources
│  └──user                                    // Profile module
│     └──src/main
│        ├──ets
│        │  ├──model                          // Data model of the profile module
│        │  ├──view                           // Profile module components
│        │  └──viewmodel                      // View model of the profile module
│        └──resources                         // Profile module resources
└──products                                    
  ├──default                                  // Mobile phone/Tablet
  │  └──src/main
  │     ├──ets
  │     │  ├──entryability                    // Entry ability
  │     │  ├──entrybackupability              // Custom extension ability for app data backup and restoration
  │     │  └──pages                           // Entry page
  │     └──resources                          // Resource file
  └──pc                                       // PC
    └──src/main
       ├──ets
       │  ├──pages                           // Entry page
       │  ├──pcability                       // Entry ability
       │  └──pcbackupability                 // Custom extension ability for app data backup and restoration
       └──resources                          // Resource file
```

#### Mobile Pages

This section describes how to use layout capabilities to adapt a set of pages in the instant messaging app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets. It also describes the window adaptation solutions for these devices.

#### Window Adaptation

- Window Mode
  Adapted devices support full-screen, split-screen, floating window, and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system without any special design. By listening for window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes.
- Window Orientation
  You can set the window orientation using [window.setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9). There are four types of window orientations: portrait, landscape, reverse portrait, and reverse landscape. For details, see [Window Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction). In the instant messaging app, you are advised to set this attribute to **FOLLOW_DESKTOP** in the **module.json5** configuration file.
- Immersive Window
  You can implement the immersive windows in different modes (full-screen, split-screen, floating window, and freeform window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You are advised to use the component-level immersive solution to [implement the immersive effect](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section180431120426) and dynamically avoid the safe area to ensure the immersive display effect. In freeform window mode, call [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11) to hide the title bar and display only the three buttons in the upper-right corner. In this case, the app page is extended to the title bar area, implementing the immersive display effect.

#### Message Page

The message page of the instant messaging app displays the message list and message details to meet users' chat requirements. According to the function design, the message page is divided into five areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Message page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/aabpGw2vR26KyfhgRCExiA/en-us_image_0000002795564904.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD2492F8BAAAD18067B87E3E5D01278F64EBC36539D26F6850A5B5DFBD532817) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/cxpV76txQ0GBuTecDOfJ4w/en-us_image_0000002823964949.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B6314067EC94F2C52BE75387F7EBAB357F1031917979176BFB7A95CD3F81387) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/QN6jOtASRg-IpQ8Faknvhw/en-us_image_0000002795404960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6123DD921BCB59A661DEF9E2ACB7149B400AED2D0C8B323DBB05DB66DB1EAF7F) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | Use the responsive component [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) to set the [titleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlebar) attribute. The component automatically adapts to the screen on devices with different widths. |
| 2 | Message list | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. Use the [responsive environment variable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/responsive-env-system-property) to monitor changes in the window size layout breakpoint ([windowsizelayoutbreakpointinfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-observer#windowsizelayoutbreakpointinfo22)) and dynamically adjust the list margin. |
| 3 | Bottom navigation bar | Use the responsive component [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) to implement this feature. Set the floating style of the tab page using the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute. |
| 4 | Message details | Use the responsive component [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) to implement this feature. Set the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute to enable swiping to view messages when the device height is less than the content height. |
| 5 | Message input area | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to nest the media component [image](https://developer.huawei.com/consumer/en/doc/atomic-ascf/components-image) to implement this feature. **Row** is a container that arranges components horizontally. Set the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute to enable the message input box to adaptively stretch at different breakpoints. |
| 6 | Left navigation bar of the PC | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. Set the [showSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) attribute to ensure that the sidebar is always displayed. |

#### Contacts Page

The contacts page of the instant messaging app displays the contacts list and contact profile, meeting the requirements for viewing contacts. According to the function design, the contacts page is divided into five areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Contacts page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/lmq6UXjuS-aOikd9QC909w/en-us_image_0000002795404978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFC864BC7DE29EF85840EE03CF1BF52B0EF7B5F552043DBD167E06B94C1F4040) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/gVEFA31ITAivxTv9YBx7YA/en-us_image_0000002823964955.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=96A1F3B6404198D477C7377090FBEE51A8714938A029637D6A6E6D573BD24740) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/T7sf6HzVQjyoBrP92Br0yg/en-us_image_0000002795564910.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AD72733A92582EA0DCF6BF00BA91D913589736ABD1C1A505D01B53D03F570B5) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | Use the responsive component [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) to set the [titleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlebar) attribute. The component automatically adapts to the screen on devices with different widths. |
| 2 | Search bar | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement this feature. **Row** is a container that arranges components horizontally. Set the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute to enable the search bar to adaptively stretch at different breakpoints. Implement the responsive layout by monitoring breakpoint changes. |
| 3 | Contacts list | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to nest the responsive components [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) and [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer) to implement this feature. Dynamically adjust the list margin by monitoring breakpoint changes. |
| 4 | Bottom navigation bar | Use the responsive component [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) to implement this feature. Set the floating style of the tab page using the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute. |
| 5 | Contact profile | Use the responsive component [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) to nest [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) to implement this feature. Use the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) constraint of the **Grid** component and set [objectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#objectfit) of the **Image** component to implement three columns that horizontally adapt to the screen. |

#### Social circle page

The social circle page of the instant messaging app displays the social circle list, meeting the requirements for viewing friends' posts. According to the function design, the social circle page is divided into four areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Social circle page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/HF1wAoxzSGqzbknJ1G6tlQ/en-us_image_0000002823964963.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CC19407036832E08D351B26FB6896DB3597A8F4CEC4CAC6ADD762B6C653C0D7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/9sz85JP9TBGXNUQewp76tQ/en-us_image_0000002824004951.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B12BD7E08DD14D8BD67C0089D11D58552B8FF6B83781930ECF70A84FCDDFC4C4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/2JVrdIf-TGmZxuJz5ZTpWw/en-us_image_0000002795404964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F09EB6B69EEB08C63F200DEC6E732F709C6555ABB34120424A12BE81253F02E) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | Use the responsive component [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) to set the [titleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlebar) attribute. The component automatically adapts to the screen on devices with different widths. |
| 2 | Social circle list | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to nest [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) to implement this feature. Use the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) constraint of the **Grid** component and set [objectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#objectfit) of the **Image** component to implement three columns that horizontally adapt to the screen. |
| 3 | Bottom navigation bar | Use the responsive component [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) to implement this feature. Set the floating style of the tab page using the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute. |

#### PC Pages

This section describes how to reuse the layout based on the existing mobile UI development solution to efficiently develop instant messaging apps for PCs.

#### Message Page

The message page of the instant messaging app displays the message list and message details to meet users' chat requirements. According to the function design, the message page is divided into five areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/vk2zDOwPSwCvV8e7WAA9mQ/en-us_image_0000002823964951.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2FE368340C08EB46EC9A75D86DAB3CC415BC08AA966A8B8C6265B7751A3A578)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | Reuse the layout solution for mobile devices. The implementation solution is the same as that for implementing the layout of the corresponding area on the [message page](#section6120145294418) on mobile devices. |
| 2 | Message list |  |
| 3 | Message details |  |
| 4 | Message input area |  |
| 5 | Left navigation bar of the PC | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. Set the [showSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) attribute to ensure that the sidebar is always displayed. |

#### Contacts Page

The contacts page of the instant messaging app displays the contacts list and contact profile, meeting the requirements for viewing contacts. According to the function design, the contacts page is divided into five areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/1qF_QurjRO-URCVDsDg2Kg/en-us_image_0000002795404970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A22B6CF812E4A3AB62B20F0630C2C06B5F73DB2876DB099432307FFA27D6DAEA)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | Reuse the layout solution for mobile devices. The implementation solution is the same as that for implementing the layout of the corresponding area on the [contacts page](#section36831643877) on mobile devices. |
| 2 | Search bar |  |
| 3 | Contacts list |  |
| 4 | Contact profile |  |
| 5 | Left navigation bar of the PC | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. Set the [showSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) attribute to ensure that the sidebar is always displayed. |

#### Social circle page

The social circle page of the instant messaging app displays the social circle list, meeting the requirements for viewing friends' posts. According to the function design, the social circle page is divided into four areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/-DL3tr3KR8ymCbpBwn7zMA/en-us_image_0000002823964961.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=08E4EB9DDC28850B047DF5A0E5EB5926663B109CCC7CDE17147D31AF827F845B)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Left navigation bar of the PC | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. Set the [showSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) attribute to ensure that the sidebar is always displayed. |
| 2 | System operation bar in freefrom multi-window mode | Call [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11) to hide the title bar and display only the three buttons in the upper-right corner. |
| 3 | Social circle list | Reuse the layout solution for mobile devices. The implementation solution is the same as that for implementing the layout of the social circle list on the [social circle page](#section0352342123618) on mobile devices. |

#### Sample Code

- Instant Messaging
