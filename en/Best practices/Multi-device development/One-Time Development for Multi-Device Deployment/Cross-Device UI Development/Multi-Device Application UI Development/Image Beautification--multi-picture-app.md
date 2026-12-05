---
title: "Image Beautification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-picture-app
fileName: multi-picture-app
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:40"
---
# Image Beautification

#### Overview

This topic uses image beautification apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development.

The core feature of an image beautification app is user interaction. The main function modules include chatting, contact management, and social networking. You may face challenges in adapting to different screen sizes and formats when developing apps. This topic provides recommended solutions to common multi-device adaptation issues of image beautification apps.

Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development, helping you develop image beautification apps in multi-device development.

- UX Design: describes the interaction logic and design points of image beautification apps. You can refer to similar design points in other projects.
- Project Management: uses a layered architecture for projects with one-time development for multi-device deployment, clearly defining the logic of each layer. In addition, this section describes the three-layer architecture configuration applicable to image beautification apps.
- Mobile Pages and PC Pages: describe the design principles and implementation methods of window adaptation and page development by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the UX design of image beautification apps, see the [photo and video](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples3-0000001746498074) section in the multi-device responsive design guide for social communication apps. See the following figure for reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/GWMo949AS8G9XtWx8XIY_w/en-us_image_0000002795405020.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=17321D3812F043352708A6E70518A70C63A40C70A2E40267078B437C14AB2028)

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **products** (product customization layer), **features** (basic feature layer), and **common** (common capability layer). Each layer has clear responsibilities and independent functions, providing developers with a clear, efficient, and scalable design architecture. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Then, modify the template project based on the development requirements of the image beautification app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

The image beautification app uses the recommended layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: The image beautification app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs. The UI layout of PCs differs greatly from that of other devices. Therefore, a hap package named pc needs to be created separately at the products layer as the app entry for PCs. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap package named default is created at the products layer as the app entry for these devices.
- features layer: The photo beautification app consists of two core service modules: photo browsing (multipicturebrowsing) and photo editing (multipictureediting). A HAR package is created at the features layer for the two service modules, which can be referenced by the products layer as required. These two service modules are independent of each other, facilitating subsequent maintenance and iteration.
- common layer: stores basic capabilities such as common constants, route redirection utilities, and window management utilities in a centralized manner to implement code reuse and reduce redundancy. These capabilities can be shared and uniformly called by other modules.

The project structure is as follows:

```
├──features                                   
│  ├──multipicturebrowsing                    // Photo browsing module
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──constants                      // Photo browsing constants
│  │     │  ├──datasource                     // Photo data source
│  │     │  ├──model                          // Data model of the photo browsing module
│  │     │  ├──view                           // View of the photo browsing module
│  │     │  └──viewmodel                      // View model of the photo browsing module
│  │     └──resources                         // Photo browsing module resources
│  └──multipictureediting                     // Photo editing module
│     └──src/main
│        ├──ets
│        │  ├──constants                      // Photo editing constants
│        │  ├──model                          // Data model of the photo editing module
│        │  ├──view                           // View of the photo editing module
│        │  └──viewmodel                      // View model of the photo editing module
│        └──resources                         // Photo editing module resources
├──multipicturecommon                                     
│  └──src/main
│     ├──ets
│     │  ├──constants                         // Common constants
│     │  └──utils                             // Utilities.
│     └──resources                            // Public resources
└──products                                    
  ├──multipicturedefaultsample                // Mobile phone/Tablet
  │  └──src/main
  │     ├──ets
  │     │  ├──constants                       // Constants
  │     │  ├──defaultability                  // Entry ability
  │     │  ├──defaultbackupability            // Custom extension ability for application data backup and restoration
  │     │  ├──model                           // Data model
  │     │  ├──pages                           // Entry page
  │     │  ├──view                            // View
  │     │  └──viewmodel                       // View model
  │     └──resources                          // Resource file
  └──multipicturepcsample                     // PC
    └──src/main
       ├──ets
       │  ├──constants                        // Constants
       │  ├──model                            // Data model.
       │  ├──pages                            // Entry page
       │  ├──pcability                        // Entry ability
       │  └──pcbackupability                  // Custom extension ability for app data backup and restoration
       │  ├──view                             // View
       │  └──viewmodel                        // View model
       └──resources                           // Resource file
```

#### Mobile Pages

This section describes how to use layout capabilities to adapt a set of pages in the image beautification app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets. It also describes the window adaptation solutions for these devices.

#### Window Adaptation

- Window mode
  Adapted devices support full-screen, split-screen, floating window, and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system. By monitoring window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes.
- Window Orientation
  On bar-type phones, only the portrait mode is recommended. On large screens, such as bi-fold (unfolded), tri-fold (G state), and tablets, rotation in four orientations controlled by the rotation switch in Control Panel is recommended. For image beautification apps, you are advised to set **orientation** to **FOLLOW_DESKTOP** in the **module.json5** file. For details, see [Window Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction).
- Immersive Window
  You can implement the immersive windows in different modes (full-screen, split-screen, floating window, and freeform window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You are advised to use the component-level immersive solution (component-based page immersion) to implement the immersive effect and dynamically avoid the safe area to ensure the immersive display effect. In freeform window mode, call window.[setWindowDecorVisible()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11) to hide the title bar and display only the three buttons in the upper-right corner. In this case, the app page is extended to the title bar area, implementing the immersive display effect.

#### Photo Browsing Page

The photo browsing page of the photo beautification app displays photos and provides category navigation, meeting users' requirements for viewing photos in different albums. Based on the function design, the photo browsing page is divided into four areas, as shown in the following figure.

| Horizontal Breakpoint | sm/md (Horizontal and Vertical Breakpoints) | sm | md | lg, xl |
| --- | --- | --- | --- | --- |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/6dCHP8yoSHmh-AvuD4Ip6A/en-us_image_0000002795564964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=08023723C1B59C81F25A7F7866FE1FA9AFB1914D9BA8C4537B86148C70CF2C39) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/Ktkol-wYRK6Z-beIrutt2g/en-us_image_0000002823965015.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B073D0A77BD37884C85B8223421F23CA72BC899412B35BFE27E370D863BDABB3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/FKH_VjuEQF--mfvzEJKEBw/en-us_image_0000002823965017.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2E18821B4A5FD3A9C85901CF98FE08FFE9D673B921DA2C0B8A937CB1F365962) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/4C-yxThtQvOPQ_KW8Y3TPA/en-us_image_0000002823965005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A26D639924519FB2EBD3424B5A5D04771A3B8DDD64AAFE268D10DC30488C879) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Side navigation bar | Use the [HdsNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation) component to implement this feature. Monitor the window change based on the window's width-to-height ratio. Switch between single-column and dual-column display by setting **mode**. |
| 2 | Title bar on the top | Use the [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) component to set the [titleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlebar) attribute to implement this feature. The component automatically adapts to the screen on devices with different widths. |
| 3 | Bottom navigation bar | Use the [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component to implement this feature. Set the floating style of the tab bar using the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute. |
| 4 | Image area | Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component to implement this feature. Modify **columnsTemplate** at different breakpoints using the [@Env environment variable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property) to display different numbers of columns, and set the [aspectioRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute of the image to a fixed aspect ratio. |

#### Photo Editing Page

The photo editing page of the photo beautification app is mainly used to apply preset filters with one tap, meeting users' personalized requirements. Based on the function design, the photo editing page is divided into four areas, as shown in the following figure.

| Horizontal Breakpoint | sm/md (Horizontal and Vertical Breakpoints) | sm | md | lg |
| --- | --- | --- | --- | --- |
| Message page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/jb5KLnGTRNm2_9Is2-u1Qg/en-us_image_0000002795564954.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=699EF41E27E02DA9FDA9CD4DBD34AEB4A45A68FEC10594F15A3A99499411E337) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/P6TvVbxdRi6VFcwTNNj8Jg/en-us_image_0000002795405024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BE32C8DAE41379FCA7A95C891A8DAA4778AF50A36CA07F410EADE39A8AF466E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/wy2vB9-ITWCsYVNftMrIrA/en-us_image_0000002795564960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E306F7AA5E6CD5FF974A290EF38CD1AC2DE31FA487BA559D1B319FE401D86B5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/XPQKtpv6SmW_vONkugBGSQ/en-us_image_0000002795405014.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=90A5CE34BF04901485F655EA0B073C300064FA7A3862AB34FDDCB79AC1CAAB31) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to customize TitleView to implement this feature. The component automatically adapts to the screen on devices with different widths. |
| 2 | Bottom/Side toolbar | Use the [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex) component to implement this feature. Monitor the window change based on the window's width-to-height ratio. Set the child component layout direction to **Row** or **Column**. |
| 3 | Image area | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to nest the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) component. Set the [aspectioRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute of the image to a fixed aspect ratio. Dynamically adjust the margins on both sides by monitoring breakpoint changes. |
| 4 | Alert Dialog Box | Use the [Alert Dialog Box (AlertDialog)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box) component to implement this feature. It is displayed only on small screens such as the PuraX cover screen. |

#### Interactive Development

On the photo browsing page, users can use two fingers to zoom in or out to dynamically adjust the display size of the image grid layout. Spread with two fingers to zoom in grids, and the number of images in each row decreases. Pinch with two fingers to zoom out grids, and the number of images in each row increases. The display effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/KnT5SaBiRIS74y0qNm6dkw/en-us_image_0000002795566096.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=11E4C8784AEBB3788A19743534CE036856F9F75D09BDFB2120386EDCFFB79E18)

Use the [PinchGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pinchgesture) component to dynamically change the number of columns displayed in the **Grid** component when the two-finger pinch gesture is triggered. For details, see [Interactions Across Devices](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction) or [Sample Code](#section23671643329).

#### PC Pages

This section describes how to reuse the layout based on the existing mobile UI development solution to efficiently develop photo beautification apps for PCs. It also introduces the window adaptation solution for PCs.

#### Window Adaptation

- Window Mode
  Adapted devices support the full-screen and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). By monitoring window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes.
- Window Orientation
  The window orientation of an app on a PC follows the screen orientation and cannot be customized by developers. For details, see [Window Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction).
- Immersive Window
  According to the UX design requirements, the immersive effect needs to be implemented in freeform window mode. You are advised to use **window.setWindowDecorVisible(false)** to hide the title bar and display only the three buttons in the upper-right corner. You can also set the size and position of the three buttons. In this case, the app page is extended to the title bar area, implementing the immersive display effect. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive).

#### Photo Browsing Page

The photo browsing page of the photo beautification app displays photos and category navigation, meeting users' requirements for viewing photos in different albums. Based on the function design, the photo browsing page is divided into three areas, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/VRul9IQ-SnWAT8BHGwAIoA/en-us_image_0000002795406154.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=51D945F9D408742135F15205E9004902868139BEAF11A0AA3CA24DE8B2FC1028)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Side navigation bar | The implementation solution is the same as that for implementing the layout of the corresponding area on the mobile [photo browsing page](#section6120145294418). |
| 2 | Title bar on the top |  |
| 3 | Image area |  |

#### Photo Editing Page

The photo editing page of the photo beautification app is mainly used to apply preset filters with one tap, meeting users' personalized requirements. Based on the function design, the photo editing page is divided into three areas, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/daGiyCKyR8i9b8dEjbJgXA/en-us_image_0000002824004993.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BA7DCC954E6BDA5F8C6946A55F64F9B786FDC35C23E26FDA0BB96CD30437BAD)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar on the top | The implementation solution is the same as that for implementing the layout of the corresponding area on the mobile [photo editing page](#section36831643877). |
| 2 | Bottom/Side toolbar |  |
| 3 | Image area |  |

#### Interactive Development

On the PC photo browsing page, users can use two fingers to dynamically zoom in or out image grids on the touchscreen or touchpad. Both interaction events can be implemented using **PinchGesture**. For details, please refer to the [interactive development](#section4985124512505) for mobile devices.

#### Sample Code

- Image Beautification
