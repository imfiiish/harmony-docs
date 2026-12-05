---
title: "Settings"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-settings-application-page
fileName: bpta-multi-settings-application-page
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:41"
---
# Settings

#### Overview

This topic uses settings apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development. The settings app mainly demonstrates how the navigation page and content page are displayed on different devices, and introduces the route redirection functions.

Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs.

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development for mobile devices and PCs, helping you develop settings apps.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

- UX Design: describes the interaction logic and common design points of settings apps. You can directly refer to the design points.
- Project Management: describes the configurations required for a project of one-time development for multi-device deployment and recommends a clearly three-layer architecture.
- Mobile Pages and PC Pages: describe the design principles and implementation methods of window adaptation, page development, and functionality development by following the actual app development process, with pages as the basic unit.

#### UX Design

The following figure shows the design reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/cm4ASqRjRzOiiWUcnufs2Q/en-us_image_0000002823965301.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D430BF85E62A4EE6B002A11F71AF2323C1CB4EE663959B54FF4FDDB5BC415E29)

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **products** (product customization layer), **features** (basic feature layer), and **common** (common capability layer). Each layer has clear responsibilities and independent functions, providing developers with a clear, efficient, and scalable design solution. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Modify the project based on the development requirements of the settings app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

The settings app uses the recommended layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: The app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs. The UI layout of PCs differs greatly from that of other devices. Therefore, a package named pc needs to be created separately as the app entry for PCs. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a package named default is created as the app entry for these devices.
- features layer: contains one core service module multisettinglink for network connection. A HAR package is created for the module, which can be referenced by the products layer as required.
- common layer: stores basic capabilities such as common constants, the log utility class, and window management utility in a centralized manner to implement code reuse and reduce redundancy. These capabilities can be uniformly called by other modules.

The project structure is as follows:

```
├──common                                          // Common module layer
│  └──multisettingbase                             // Common capability module
│     ├──src/main/ets                              // Code area
│     │  ├──model                                  // Data model
│     │  ├──utils                                  // Utilities
│     │  └──view                                   // Common view component
│     └──src/main/resources                        // Resource directory
├──features                                         // Feature module layer
│  └──multisettinglink                             // Network connection module
│     ├──src/main/ets                              // Code area
│     │  ├──model                                  // Data model
│     │  ├──view                                   // View component
│     │  └──viewmodel                              // View model
│     └──src/main/resources                        // Resource directory
└──products                                        // Product layer
   ├──default                                      // Entry for mobile phones/tablets
   │  ├──src/main/ets                              // Code area
   │  │  ├──common                                 // Common constants
   │  │  ├──entryability                           // App entry ability
   │  │  ├──entrybackupability                     // Backup ability
   │  │  ├──pages                                  // Pages
   │  │  ├──view                                   // View component
   │  │  └──viewmodel                              // View model
   │  └──src/main/resources                        // Resource directory
   └──pc                                           // Entry for PCs
      ├──src/main/ets                              // Code area
      │  ├──common                                 // Common constants
      │  ├──pages                                  // Pages
      │  ├──pcability                              // PC application entry ability
      │  ├──pcbackupability                        // PC backup ability
      │  ├──view                                   // View component
      │  └──viewmodel                              // View model
      └──src/main/resources                        // Resource directory
```

#### Mobile Pages

This section describes how to use layout capabilities to adapt a set of pages in the settings app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets. It also describes the window adaptation solutions for these devices.

#### Window Adaptation

- Window mode
  Adapted devices support full-screen, split-screen, floating window, and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system. By listening for window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes.
- Window orientation
  In the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file), set the **orientation** attribute of [abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) to **FOLLOW_DESKTOP** to follow the rotation of the home screen.
- Immersive Window
  You can implement the immersive windows in different modes (full-screen, split-screen, floating window, and freeform window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You are advised to use the component-level immersive solution (component-based page immersion) to [implement the immersive effect](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section180431120426) and dynamically avoid the safe area to ensure the immersive display effect. In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the app page extends to the title bar area, achieving an immersive display effect.

#### Navigation and Details Page

The navigation and details page of the settings app mainly displays the list buttons and corresponding details pages. Users can tap a navigation button to jump to the details page. According to the function design, the app home page is divided into six areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg, xl |
| --- | --- | --- | --- |
| Home page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/oNtEkOBJSKyHVcZ_8mMWsg/en-us_image_0000002823965297.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=07FE4B4A5ED87348D5F6A53DD120EC0E07FD6AF6482723E37066A8FEB6C7A5BB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/gZayYpQ8SF6J2uh5LOppcg/en-us_image_0000002795405316.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8082E50C31BA6A2D3CF1B9BC53A775B8ACC42683A24ABE4B222FD426794B1D8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/4NfNKmOiS0i8eD61RJExiw/en-us_image_0000002823965299.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=69FA8B5FDE6043752EC542B573C705D3139C983B2619AA4276D94FC48FA45DBD) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar of the navigation page | Use the [HdsNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation) component to implement this feature. Set the [titleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlemode) attribute to the subtitle mode and set [titleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlebar) to implement the blur style and immersive light effects. |
| 2 | Search bar | Use the [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) component to implement this feature, which supports text input. |
| 3 | List of navigation buttons | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the list. You can customize a single button component, pass different parameters to display different styles, and use the system routing table to implement redirection to the target page. |
| 4 | Title bar of the content page | Use the [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) component to implement this feature. Set the [titleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlemode) attribute to the subtitle mode and set [titleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlebar) to implement the blur style, immersive light effects, and title bar buttons. |
| 5 | List of setting buttons on the WLAN page | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the list. You can customize a single button component, and pass different parameters to display different styles. The [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle) component is used to implement the switch button. |
| 6 | WLAN list | The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is used to implement the list. The **WLAN** component is customized to display WLAN information and icons. |

**Route Redirection**

Implement page route redirection using the [HdsNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation) component, [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) object, [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) component, and system routing table.

- Use the HdsNavigation component to display a list of navigation buttons. Call the pushPathByName method of the NavPathStack object through a button tapping event to redirect to the specified page.
- The HdsNavDestination component is used to build the subpages of the HdsNavigation component. The @Builder external instantiation method needs to be declared in the component to register the system routing table.
- Register the subpage instantiation method, source code path, and unique identifier in the system routing table. The file path of the system routing table is entry/src/main/resources/base/profile/router_map.json.

For more information, see [Page Routing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-jump).

#### PC Pages

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop settings apps for PCs.

#### Navigation and Details Page

The navigation and details page of the settings app mainly displays the list buttons and corresponding details pages. Users can tap a navigation button to jump to the details page. According to the function design, the app home page is divided into six areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/hkezsC3hTVWkYsnu6SXvgw/en-us_image_0000002795405318.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1415223B935308E11F8E11AB4AC3409FA32B4151B5842A962AC1911FADD3B0CA)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar of the navigation page | Use [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11) to hide the title bar and use a custom component to implement the title function. |
| 2 | Search bar | Reuse the layout implementation solution of the corresponding area on the mobile navigation and details page. |
| 3 | List of navigation buttons |  |
| 4 | Title bar of the content page |  |
| 5 | List of setting buttons on the WLAN page |  |
| 6 | WLAN list |  |

**Route Redirection**

The method to implement route redirection on the [navigation and details page](#section16469195751520) is the same as that for mobile devices.

#### Sample Code

[Multi-device Settings Page](https://gitcode.com/HarmonyOS_Samples/NavigationSettings/blob/master/README.en.md)
