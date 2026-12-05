---
title: "Community Comment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-community-app
fileName: multi-community-app
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:32"
---
# Community Comment

#### Overview

This topic uses community comment apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development. The core features of a community comment app are browsing the home page and viewing hot topics. Based on these core features, the following sections describe how to implement typical pages such as the follow, hot topic, social details, image details, image viewing, and commenting pages. The following will walk you through the key layout capabilities and their implementations. Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development, helping you develop community comment apps that can be deployed on multiple devices.

- UX Design: describes the interaction logic and common design points of community comment apps. You can directly refer to the design points of similar apps.
- Project Management: describes the configurations required for a project of one-time development for multi-device deployment and recommends a clearly three-layer architecture.
- Mobile Pages and PC Pages: describe the design principles and implementation methods of window adaptation and page development by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the UX design, see the multi-device responsive design guide for [social communication apps](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples2-0000001793536901).

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **products** (product customization layer), **features** (basic feature layer), and **common** (common capability layer). Each layer has clear responsibilities and independent functions, providing developers with a clear, efficient, and scalable design solution. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Modify the project based on the development requirements of the community comment app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

The community comment app uses the recommended layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: The multi-device community comment app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs. The UI layout of PCs differs greatly from that of other devices. Therefore, a hap package named pc needs to be created separately as the app entry for PCs. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap package named default is created as the app entry for these devices.
- features layer: contains the social and content modules, which are two core service modules. A HAR package is created for each module, which can be referenced by the products layer as required. The modules are independent of each other, facilitating subsequent maintenance and iteration.
- common layer: stores basic capabilities such as common constants, the log utility class, and window management utility in a centralized manner to implement code reuse and reduce redundancy. These capabilities can be uniformly called by other modules.

The project structure is as follows:

```
├──common
│  └──commonmulticommunityapplication                                     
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
│  │     │  ├──view                           // Common service components of products
│  │     │  └──viewmodel                      // Common view model of products
│  │     └──resources                         // Common service component module resources
│  ├──contentcommunity                        // Content community module
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──model                          // Post data model
│  │     │  ├──view                           // Post component
│  │     │  └──viewmodel                      // Post view model
│  │     └──resources                         // Post module resources
│  └──socialcommunity                         // Social community module
│     └──src/main
│        ├──ets
│        │  ├──model                          // Follower/Comment data model
│        │  ├──view                           // Follower/Comment component
│        │  └──viewmodel                      // Follower/Comment view model
│        └──resources                         // Social module resources
├──product                                    
│  ├──default                                 // Mobile phone/Tablet
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──entryability                   // Entry ability
│  │     │  ├──entrybackupability             // Custom extension ability for app data backup and restoration
│  │     │  └──pages                          // Entry page
│  │     └──resources                         // Resource file
│  └──pc                                      // PC
│     └──src/main
│        ├──ets
│        │  ├──pages                          // Entry page
│        │  ├──pcability                      // Entry ability
│        │  └──pcbackupability                // Custom extension ability for app data backup and restoration
│        └──resources                         // Resource file
└──oh-package.json5                           // Project dependency declaration
```

#### Mobile Pages

This section describes how to use layout capabilities to adapt a set of pages in the community comment app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets. It also describes the window adaptation solutions for these devices.

#### Window Adaptation

- Window Mode
  Adapted devices support full-screen, split-screen, floating window, and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system. By listening for window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes.
- Window Orientation
  In the [model.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file), set the **orientation** field to **follow_desktop** (following the orientation of the home screen.). For details, see [Configuring a Rotation Policy for an App](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction#section714419371037).
- Immersive Window
  You can implement the immersive windows in different modes (full-screen, split-screen, floating window, and freeform window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You are advised to use the component-level immersive solution (component-based page immersion) to [implement the immersive effect](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section180431120426) and dynamically avoid the safe area to ensure the immersive display effect. In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the app page extends to the title bar area, achieving an immersive display effect.

#### Follow Page

The home page of the community comment app serves as the service entry. According to the function design, the follow page is divided into four areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Follow page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/XNlGzXqgR9KCZ4Wv3p3aHg/en-us_image_0000002824004953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=99EF04AE62F6A991B5ECC9F425DA1D22A7D6AD2643F304D2856BC1E2B15D7C2B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/NxT8lWiWR2mFCpXpOljsRw/en-us_image_0000002824004943.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=07D0D57EAE0C8A5E6AF9736D8E79E58EF461EFC54B21D645FDDFDCF6B388CAA1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/c2zeNQ3ETp-EEV690Oc-xQ/en-us_image_0000002823964953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBA4EFDE012B7D9937A4B6843256A219A3D61074C06B02137F1D7B411B5F1C4C) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Top tab bar | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to nest custom components. Tap or swipe left or right to switch between the **Following** and **Discovery** tabs. |
| 2 | All following (top/side) | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. |
| 3 | Social content list | Use the responsive component [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) to implement this feature. Set the number of columns in the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#columnstemplate22) layout to display different numbers of columns on different devices. |
| 4 | Bottom navigation bar | Use the responsive component [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) to implement this feature. Set the floating style of the tab page using the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute. |

#### Hot Page

The hot page is used to display the current real-time hot content. According to the function design, the hot page is divided into four areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Hot page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/5HWECPWCTPCT6Oc4LakvRQ/en-us_image_0000002795404980.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFA325E054A8642029FEF0AF4F71CA459A2F1777CF249989EAD194CC1D149A71) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/v2AX8FsvRvKbH_fa15bF6Q/en-us_image_0000002824004941.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=053B10CF83692EE54F59A593FEA5F17C3E00013D591CB160E5195DA027291B6F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/FobZ2SRKR2eTFveJtwUm0A/en-us_image_0000002824004945.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D32A4AA055FBA145AF09C790EFF473E1F983E3C879BEF305F0E2004BFFB81765) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Top tab bar | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to nest custom components. Tap or swipe left or right to switch between the **Real-time** and **Local** tabs. |
| 2 | Social content area | Use the responsive component [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) to implement this feature. Set the number of columns in the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#columnstemplate22) layout to display different numbers of columns on different devices. |
| 3 | Bottom navigation bar | Use the responsive component [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) to implement this feature. Set the floating style of the tab page using the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute. |

#### Social Details Page

On the social details page, the content is divided into four areas according to the function design, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Social details page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/7UF9Y8oWQG23yxO6zWB2ZA/en-us_image_0000002795564902.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F8F19F2AD8289CBEEB2BEA84EA332ED75CA3CFF8A8A08005A6E99A21E26A5EA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/K5q5lyZlR1CBEGMTPG-kLw/en-us_image_0000002823964969.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=45BB627EBA8FCFA6E7DA4C4D5C2A86F87D3AA3FEC975B9C5DA5F59B979C5FA42) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/NCYIIlXSSaShE3tmFi4zog/en-us_image_0000002795404972.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4E6AE22248E80DC0A62AA8F17A6B30834433719E0FF55FE6AB04D36DB44A9FF) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | Use the responsive component [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination) to set the [title](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#title) attribute. The component automatically adapts to the screen on devices with different widths. |
| 2 | Social content + Image display area | Use basic common components and the nested grid container [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) to implement this area. Set the number of columns in the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#columnstemplate22) layout to display different numbers of columns on different devices. |
| 3 | Social comment area | Use the scrollable container component [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) to implement this area. |
| 4 | Bottom interaction bar | Use the responsive component [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) to implement this feature. Set the floating style of the tab page using the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute. |

#### Image Details Page

On the image details page, the content is displayed in a separate area according to the function design. The following figure shows the effect.

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Image details page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/eH0sbywuSAul0fWus71Y6Q/en-us_image_0000002795564912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E8EFD1051CD9A2B72DF2C629D339F672DD2C0C8AD751A7096715303BFE8B840) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/ZRkV6huuSx-eej5Z8ajg5w/en-us_image_0000002795404962.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=10A5212EE11F7297793D83365B76C3DF1691D711695EB0E0E921F7A53E7AAB75) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/6EZkp_-GS9SHuvVkDu4xgA/en-us_image_0000002795564920.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E80F5BCC86FB5C2D7DF7DCDA7A391664486F77B962558821740CF77782341ED) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Image display page | The image is automatically adapted and occupies the entire page. |

#### PC Pages

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop community comment apps for PCs.

#### Follow Page

The home page of the community comment app serves as the service entry. The follow page is divided into four areas, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/srsD7zJxTIKjXVsrz86qGQ/en-us_image_0000002795404982.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DE27B270856DA4CB34F98DC94BC080CF80DF607C8DDCC3556FB871F847682AD)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Top tab bar | The implementation solution is the same as that for implementing the layout of the corresponding area on the mobile [follow page](#section39686592025). |
| 2 | All following |  |
| 3 | Social content list |  |
| 4 | Left navigation bar of the PC | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. Set the [showSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) attribute to ensure that the sidebar is always displayed. |

#### Hot Page

The hot page is used to display the current real-time hot content. According to the function design, the hot page is divided into four areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/ygkk_cGjTVG8JJtgm3spbA/en-us_image_0000002824004949.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CBE182AE2833AF89B3FB4757B40777DD4912A7DDF20ECA23825DBBDB48BDB49)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Top tab bar | The implementation solution is the same as that for implementing the layout of the corresponding area on the mobile [hot page](#section58391300412). |
| 2 | Social content + Community comment area |  |
| 3 | Left navigation bar of the PC | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. Set the [showSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) attribute to ensure that the sidebar is always displayed. |

#### Social Details Page

According to the function design, the social details page is divided into five areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/oRj7xwAgTNSqbJ18E3zCUg/en-us_image_0000002823964971.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CD68126DF27EA59DBF5D6A4E816FEE23A6F8E9238EA07DB67E97CAE0CA594B5)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | The implementation solution is the same as that for implementing the layout of the corresponding area on the mobile [social details page](#section2083195216419). |
| 2 | Social content + Image display area |  |
| 3 | Social comment area |  |
| 4 | Bottom interaction bar |  |
| 5 | Left navigation bar of the PC | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. Set the [showSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) attribute to ensure that the sidebar is always displayed. |

#### Image Details Page

Divide the image details page into one area, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/kaY5McrzTeGGPaPrgnXRhg/en-us_image_0000002795404976.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CCFC85AE0BD7994412C4E9ACAC87573CB84B042B9796C82A56240F70163F662)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Image display page | The implementation solution is the same as that for implementing the layout of the corresponding area on the mobile [image details page](#section12721617619). |

#### Sample Code

- Community Comment
