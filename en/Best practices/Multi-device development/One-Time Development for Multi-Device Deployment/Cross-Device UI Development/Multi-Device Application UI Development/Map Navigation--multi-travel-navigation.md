---
title: "Map Navigation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-travel-navigation
fileName: multi-travel-navigation
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:15"
---
# Map Navigation

#### Overview

This topic uses map navigation apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development.

The core of a map navigation app is to implement smooth switching and stable collaboration among four modules: map canvas, place search, route planning, and navigation status. It is important to ensure that users have a consistent search and navigation experience when opening the app on different devices. This includes preventing the search panel from blocking the map logo, location button, or route information. Additionally, the large window capabilities of foldable devices, tablets, and PCs should be fully utilized to provide a better visual and interactive experience.

Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs.

Before developing a map navigation app, you need to make the following preparations:

- Apply for the required location permissions. For details, see Applying for Location Permissions (ArkTS).
- Enable Map Kit. For details, see Preparations in the Map Kit guide.
- To enable the live view feature, see Preparations in Live View Kit.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development, helping you develop map navigation apps that can be deployed on multiple devices.

- UX Design: describes the interaction logic and design points of map navigation apps on different devices. It can be directly referenced and reused for developing map navigation apps of the same type.
- Project Management: uses a layered architecture of one-time development for multi-device deployment and uses a clear directory structure to organize the map container, place exploration, live view, and product entry.
- Mobile Pages and PC Pages: describe the design principles and specific implementation methods of window adaptation, page development, interactive development, and function development on mobile and PC pages by following the actual app development process, with pages as the basic unit.

#### UX Design

Travel navigation scenarios usually include core functions such as location information query, route suggestion, navigation, and ride hailing. Users can experience the interaction between the panel and the bottom-layer map through the floating panel. Based on this core scenario, this type of applications features the following:

- The semi-modal panel at the bottom is used on the phone, and the semi-modal side panel is used on other devices.
- Multi-Level Height Adjustment
- The default height of the panel needs to be differentiated based on the screen size to give full play to the screen size advantage.
- Users can drag the semi-modal side panel of a foldable screen or tablet to the left or right.
- It is recommended that tabs be placed in semi-modal panels on wide-screen devices such as foldable screens and tablets.

For details about the UX design of map navigation apps, see the multi-device responsive design guide for [travel and navigation](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/travel-and-navigation-0000001957391017). See the following figure for reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Vd6FLUeRR4CiLSYoLAQmNA/en-us_image_0000002795564934.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF900CE20DE8DBC03CF72A1EC7D5640E3663D078F814672CB8A505331836A4C4)

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **common** (common capability layer), **features** (basic feature layer), and **products** (product customization layer). Each layer has clear responsibilities, providing developers with a clear, efficient, and scalable design architecture. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Then, modify the project based on the development requirements of the map navigation app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

When creating a project, you may encounter the problem of how to divide the project structure directory. Considering the reusability and maintainability of the project, this topic uses the map navigation app as an example to provide a recommended solution for reference.

The HarmonyOS project architecture uses a tiered architecture encompassing three layers: product customization layer, basic feature layer, and common capability layer. It provides a clear, efficient, and scalable design architecture. For details, see the logical design in [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

The map navigation app organizes its directories based on the three-layer project architecture of **common** (common capability layer), **features** (basic feature layer), and **products** (product customization layer). The design of each layer is as follows:

- common layer: stores content that needs to be referenced by different pages, such as window management, breakpoint tools, location statuses, map statuses, and common constants, to enable code reuse and reduce redundancy.

- features layer: provides three independent service modules with different responsibilities, which are the map container (mapcontainer), place exploration (poiexplore), and live view (maplive) modules, respectively.
- products layer: The multi-device map navigation app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs. The UI layout of PCs is different from that of other devices. Therefore, a hap package named pc needs to be created separately as the app entry for PCs. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap package named default is created as the app entry for these devices.

The project structure is as follows:

```
├──commons                                // Common capability layer
│  └──multitravelbase                     // Common basic module
│     └──src
│        └──main
│           ├──ets
│           │  ├──constants               // Common constants
│           │  ├──model                   // Cross-module sharing state and data model
│           │  └──utils                   // Common utilities for logs, locations, views, map scenarios, and resource text
│           └──resources                  // Public resources
├──features                               // Basic feature layer
│  ├──mapcontainer                        // Map container module
│  │  └──src
│  │     └──main
│  │        ├──ets
│  │        │  ├──model                   // Map container models such as the map viewport and margin
│  │        │  ├──pages                   // Entry to the main map page
│  │        │  ├──view                    // Views such as the map canvas, panel container, and PC decoration toolbar
│  │        │  └──viewmodel               // Status management of the main map page
│  │        └──resources                  // Map container resources
│  ├──maplive                             // Live view module
│  │  └──src
│  │     └──main
│  │        ├──ets
│  │        │  ├──constants               // Live view constants
│  │        │  └──viewmodel               // Live view control logic
│  │        └──resources                  // Live view resources
│  └──poiexplore                          // Point of interest (POI) exploration module
│     └──src
│        └──main
│           ├──ets
│           │  ├──constants               // POI exploration constants
│           │  ├──model                   // Data models for home page display, location details, search, and route planning
│           │  ├──view                    // Views for the home page, search, details, and route planning
│           │  └──viewmodel               // View models for search, location details, and route planning
│           └──resources                  // POI exploration resources
└──products                               // Product customization layer
   ├──default                             // Default product (phone/tablet)
   │  └──src
   │     └──main
   │        ├──ets
   │        │  ├──defaultability          // Default product entry
   │        │  └──pages                   // Default product pages
   │        └──resources                  // Default product resources
   └──pc                                  // PC product
      └──src
         └──main
            ├──ets
            │  ├──pages                   // PC product pages
            │  └──pcability               // PC product entry
            └──resources                  // PC product resources
```

#### Mobile Pages

This section describes how to use layout capabilities to adapt a set of pages in the map navigation app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets. In addition, this section describes the window adaptation solutions for the preceding mobile devices, as well as the interaction and function development of each page.

#### Window Adaptation

- Window Mode
  The multi-device map navigation example provides the full-screen, split-screen, floating window, and freeform window modes for different devices. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system without any special design. By monitoring window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes, such as the full-screen, split-screen, floating window, and freeform window modes.

- Window Orientation
  You can set the window orientation of your app by using [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9). For a map navigation app, set the [Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#orientation9) parameter to **FOLLOW_DESKTOP** so that the app rotates with the desktop. With this rotation policy, on bar-type phones, only the portrait mode is recommended. On large screens, such as bi-fold (unfolded), tri-fold (unfolded), and tablets, rotation in four orientations controlled by the rotation switch in Control Panel is recommended. For details, see [Configuring a Rotation Policy for an App](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction#section714419371037).

- Immersive Window
  For better visual experience, the map canvas at the bottom of map navigation app is usually set to be globally immersive. You can implement the immersive windows in different modes (full-screen, split-screen, and floating window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You can implement the immersive windows in full-screen, split-screen, and floating window modes using [setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) and dynamically avoid the safe area.

#### Map Container Page

The map container page is the basic page of the map navigation app, which includes the map canvas, operation buttons, and service content panel. Below shows the effects on different devices.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Horizontal/Vertical Breakpoint** | **sm/md** | **sm/lg** | **md** | **lg, xl** |
| Map container | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/fDh_5u2cQ1SKiDafTfrBhA/en-us_image_0000002795404996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=92B988D3826ECD067ED0EED0DDECDF5FFC9F3CAAECA2CD420C252A6AF9467555) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/1Q91QSS-RNWqucGcc9r75g/en-us_image_0000002795405028.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=860E7BD35B92318DE98763A58B3012FA7677B2512A2EBA2D5254B6F1890ACE47) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/xbD3YuLlQFWW2zFY_s9CNg/en-us_image_0000002824004975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=35C3639AE363737967759B0C09EBF64DD6989D95DB4D5D13B926DE513412FCBD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/r_ClC1BaQ5i_p9FHk5qLCw/en-us_image_0000002823965021.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=71DB5E9BA3A6C2D25FBB1FD103FBE68172E710E7FA9FABE44A48AF4325B9693A) |

**UI Development**

On the mobile map container page, the information panel covers the map canvas and consists of the following areas:

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Map canvas | Use [MapComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-mapcomponent#mapcomponent) of [Map Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-kit-guide) to create a map, and use [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) to update the location, marker, and route. |
| 2 | Information panel | The custom information panel carries service content and is displayed on the map using the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component. |

On different types of device, the device type and breakpoints can be mapped to different layouts of the map panel, shielding the direct perception of breakpoints by services. The overlay layout is further divided into the bottom panel, bottom mini panel, and floating panel based on breakpoints.

|  |  |  |  |
| --- | --- | --- | --- |
| **Device or Window Scenario** | **Horizontal/Vertical Breakpoint** | **Content Panel** | **Design Description** |
| Bar-type phone and Pura X internal screen | sm/lg | Bottom panel | Three levels of height are designed. The horizontal space of the map is limited. The panel is expanded from the bottom, retaining the main information of the map. |
| Pura X external screen | sm/md | Mini panel at the bottom | Two levels of height are designed. For small square screens, the panel needs to be reduced to avoid blocking the screen, and core information is displayed preferentially. |
| Bi-fold, tri-fold, tablet | md, lg, xl | Floating panel | The panel floats on the side of the map, allowing users to view both the information panel and sites on the map at the same time. |

**Interactive Development**

The map container page mainly processes container-level interactions and does not carry the interaction logic of specific service pages. The interactions include:

- Panel level/location switching: The bottom panel can be dragged up and down to adjust height. In addition to height adjustment, the floating panel can also be dragged left and right to switch the attachment position. After the panel interaction is complete, the map container recalculates the visible area of the map based on the panel height, side position, and visibility status to ensure that the map logo, location control, and route content are not overlapped by the panel area.

The bottom panel uses [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) to listen for vertical dragging, while the floating panel uses **PanGesture** to listen for both vertical and horizontal dragging. After the panel height or position changes, the map container recalculates the map padding and calls [MapController.setPadding()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setpadding) of Map Kit to update the visible area of the map.

The following table shows the panel level/position switching (using the home page as an example).

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Horizontal/Vertical Breakpoint** | **sm/md** | **sm/lg** | **md** | **lg, xl** |
| Low level | / | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/zJ8NFIHcRFakUqsUrfIOkQ/en-us_image_0000002795564968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE75731093A029391B53C7601844248927098AAAD066AFD65F362B4B25B788A6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/my8ec5r8SNaQgyDuzyds5Q/en-us_image_0000002795564962.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E60B0239D3647A33547ABF79542FC9DF683968944EC155AB1A0DF8D10D0973DE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/2DXoWuJdRZa0hrBkg8mW0w/en-us_image_0000002823964985.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A408527A65183446160927D3878431CA2B30B5203A5E512966C008928D16FDDF) |
| Middle level | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/BduMQamdQs6unva7ZdVsCQ/en-us_image_0000002795405036.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=085E15628BD4946147043D08D9B593DB63E610FA2020E136FE01B2DBF866BBD7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/b2XCYEiJTvi6sE_8-ugfMQ/en-us_image_0000002823965013.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCDD3EC3DA0A1F80A02A608D799814BBFCE7DE1C36E448E4388751909CF7FDB2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/Cx0NussKQEmteFBIq7yP1Q/en-us_image_0000002824004989.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C88FF71ECB1AE1D698589E9AABABF043CB78889B8D8453D71AC9873B94197D5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/eITV82eaR2KeGg3zXinI3A/en-us_image_0000002823964981.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7E6418D6D08829D017D5AF06CE625DF0F409574F13D49805CFEFF9875830468) |
| High level | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/_AqnYDDGRAWKgaMgvQxqMw/en-us_image_0000002823965007.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2FCE6220F73B085E23953F6C2B4A29E2CB726451BE525012B7C5907AB12CC2A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/hKSg-FExSY-bv-JshqBK4Q/en-us_image_0000002823964995.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=747CF6C9518B2101166F6AA26836D2CD2D8C6DA56F8ECC2AFE1BA942B4D7EF3D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/QTA-LodzQHWXpeuZOHlleA/en-us_image_0000002795405002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=06458AB0857FFBDD0E9C8C8C7422C18DD5F1C372B8A7BF6C19556D540FD22824) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/lA0XSjp9ROqQYrqFBRyHlg/en-us_image_0000002795564970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=804F46B8850CA1BD6E779696989A772EB389A8B2E4F189116C2E23334BAD7606) |
| Location switching | / | / | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/ePmIzAX5QYy3n2ho9G7U5w/en-us_image_0000002795405022.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1B65A81B2A6579F6228E5AF98A8FEF1EEA12CECB3CEA3FC6828F8007DAB965C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/DvJnLRv0SDWihMmvV0AZYw/en-us_image_0000002823964993.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=53FBF64B1C5C85A8BBC2F1C314F8E7819D8FB8487BF075519A43880A047F67F0) |

**Functionality Development**

The map container page initializes map instances and basic map capabilities, and maintains the association between the statuses of the map and the service panel. Service pages, such as the home page, place search, place details, and route planning pages, only update the service status. The map container updates the map content based on the current status in a unified manner, preventing map markers, selected places, and route drawing from being processed separately on each service page.

The process of developing the map container page is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/4HVY1DR4S2OtyvJFkZPMbg/en-us_image_0000002823964987.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E93FD1D7174CEBA1623D2A6599A9191CC36191656CD6ABC49C748D4F4EF1628D)

The map container page provides the following functions:

- Creating a map component: Use MapComponent of Map Kit to create a map instance and obtain MapComponentController through a callback, providing a control entry for subsequent location, marking, route drawing, and map avoidance. After obtaining MapComponentController, enable basic map capabilities such as my-location, reset button, real-time traffic, and building display. The reset button is used to quickly return to the current location. For the bottom panel, the zoom control can be hidden to prevent the control from overlapping with the panel.
- Setting the current location: After the location is successfully obtained, the map container uses MapController.setMyLocation() to set the current location and uses MapController.animateCamera() to move the map camera after coordinate conversion. This ensures that users can quickly view the map content near the current location after opening the page.
- Updating the service status: The service page updates the current map status, selected place, search result, and route data. The map container listens for status changes and triggers map content update in a unified manner.
- Refreshing map content: The map container distinguishes between the home page, search results, place details, and route planning scenarios based on the current service scenario.

#### Home Page

The home page is the default service panel displayed when a user opens the app. It mainly provides the search entry, common travel functions, place recommendations, and quick operations. This page enables users to quickly initiate a search or select a destination without compromising the map browsing experience. Below shows the effects on different devices.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Horizontal/Vertical Breakpoint** | **sm/md** | **sm/lg** | **md** | **lg, xl** |
| Panel type | Mini panel at the bottom | Bottom panel | Floating panel | Floating panel |
| Home page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/w7JgJCHST5SDIl-8GJnNfg/en-us_image_0000002823965019.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA103204E1EFABF2C6AC290D572730379E8D083525BE3F9EC9F66BE02982DB81) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/RhD6s7rmRrS5EKi9QYEXfQ/en-us_image_0000002824004981.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=16F1A4D836E2F49A3C7058095100C9A2BF123F762C50F64A44B9EB7A322F844C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/Wfo0UMSvQhOiXJQXwIJ53A/en-us_image_0000002795564942.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6B0C95C2F175ABAC8DA537B04D9FE47A5282D23AEC464D0DCFD5EF90BD48135) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/JC8CS60jTNO6IahNRcTR2A/en-us_image_0000002795564978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AE9AEF50FBBEEEDD60E77FD27BA5A83359D7B398477914CB44BDA631710D800) |

**UI Development**

On bar-type phones and the Pura X internal screen, the home page content is placed in the bottom panel. At the low level, the search entry and core functions are displayed. At the high level, more recommendeations are displayed. On the Pura X external screen, the content density on the mini panel is reduced and only the search entry and key operations are retained. On bi-fold devices, tri-fold devices, and tablets, the home page panel is displayed in floating mode on the side of the map. Users can browse recommended places while observing map sites.

The home page consists of the following areas:

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Search entry | The [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component is used to implement the search box. The search box is combined with the search icon, clear icon, and submission event to complete the place search entry. |
| 2 | Travel function area | The grid container [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) is used to display the travel function entry. The number of grid columns is set using the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) attribute. In addition, the panel can be switched between the thumbnail display mode and the full display mode based on the panel level. |
| 3 | Frequent location area | The responsive component **Column** is used and displayed as a widget. |
| 4 | Scenic spot recommendation area | The responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) is used to display recommended places, and the [listDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#listdirection) attribute is used to implement horizontal browsing. |
| 5 | Bottom tab bar | The [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component is used to implement the transparent bottom tab bar. |

**Interactive Development**

The home page mainly involves the following interactions:

- Search entry interactions: When a user taps the search box, a callback is triggered through the tap event to automatically raise the panel to a higher level. Below shows that the search box panel automatically rises when the it is tapped on a bar-type phone.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/e9qgYevYT9CvC7fkCmBTzQ/en-us_image_0000002824005001.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=47AE38BDCB9C8A182EB46960BD34DE7E777262F97778F369355D9CF870527C4F)

#### Place search page

The place search page displays the result after a user enters a keyword. In the map navigation app, the search result list must be consistent with the map markers. The places in the list view must be displayed on the map. After a user selects an item in the list, the map should focus on the corresponding location. The following figure shows the effect.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Horizontal/Vertical Breakpoint** | **sm/md** | **sm/lg** | **md** | **lg, xl** |
| Panel type | Mini panel at the bottom | Bottom panel | Floating panel | Floating panel |
| Default Panel | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/EN-78U5CTuCiGHKT6gDq_g/en-us_image_0000002823964997.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4B132DB1F0A2EF1A4D81BB8BB3E1B53CA060C70DBA017D4E74B765B5AF68A2C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/rQeh-UHfTSWhNasm_0vYDw/en-us_image_0000002795405000.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA9BD3067CCB23D1A44AC462A9296AF9122B934A05CE13CDD222128F45FBCAC8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/N8YDS5vQQkiQNw___PdShA/en-us_image_0000002823965025.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1540C0E5578DFD450FD64FEB3253FD83EE9FD9F2F0278F47F27E3DD69AD631F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/ZnHKEaogQzGkMgLZg37I6w/en-us_image_0000002795405016.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FBF6F2A10B0B07B2D245428EC32E28159515F6F80A4A4D2D6FF9C07EC0C5743) |

**UI Development**

In the bottom panel scenario, the search result is expanded with the panel level. At the middle level, the main result is displayed. At the high level, a more complete list is displayed. In the mini panel scenario, the result should be simplified to avoid excessive blocking of the map on the square screen. In the floating panel scenario, the search result list is fixed on the side of the map, allowing users to view both the list and the markers. The place search page consists of the following areas:

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Search input area | Reuse [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) in the search bar to display the search keyword and start place search again through a submission event. |
| 2 | Result list | Use the **List** component to display the search result. Vertical scrolling is supported at the high level. |
| 3 | Map marker | Use [MapController.addMarker()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addmarker) to add a marker for the search result, and use [MarkerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#markeroptions) to configure the icon, position, and title of the marker. |

#### Place Details Page

The place details page connects place search and route planning. It is an intermediate page for users to confirm the destination, view address information, and start navigation. On this page, the name, address, and navigation entry of the place should be displayed preferentially in limited space, and more details should be displayed in wide-screen space. Below shows the effects on different devices.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Horizontal/Vertical Breakpoint** | **sm/md** | **sm/lg** | **md** | **lg, xl** |
| Panel type | Mini panel at the bottom | Bottom panel | Floating panel | Floating panel |
| Place details page (including long screenshots) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/hP5QPG8GS4avF7OvwtxeKg/en-us_image_0000002795404994.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=139ECAD97A0FF4168DF9866C9FB56AFA1436C0DBCDA431EB88FC3229F08CD4B9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/1vgdWG5hT4eFxucaM6Flcg/en-us_image_0000002824005009.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2478E16FD0BACB7834CD80715D353D57E5177ACEA2064C80781AADF3D59EE19) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/aPsyzs2sRjeJ-TUdQT6f3g/en-us_image_0000002795405038.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5FA557DDE8150DA308C9ED27D06D4D6E5094552076FEB5190DE7220C2266F1E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/tHERIX4MQc2EEhbkLTskZA/en-us_image_0000002823965001.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=38923A18F8A797DA6E8530C79AFFC52715744FCC79267BC6A0DCEBEB5A5301ED) |

**UI Development**

On bar-type phones and the Pura X internal screen, the details page is displayed in the bottom panel. At the low level, the place name and route button are retained. At the high level, complete details are displayed. On the Pura X external screen, the level of details needs to be controlled to avoid occupying too much map area. On bi-fold devices, tri-fold devices, and tablets, the details panel floats on the side of the map, allowing users to confirm both the place details and map location at the same time.

The place details page contains the following areas:

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Basic place information area | Place the place name, business status, distance, address, entry label, and place image at the top of the details content. Use fixed padding, fixed line height, and [maxLines](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#maxlines) to control the information density on the first screen, ensuring that core place information is displayed preferentially on the bottom panel, floating panel, and sidebar. |
| 2 | Extended content area | Place content such as ticket recommendations, Q&A, and recommended places in the same [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) container. When the panel is at the high level or the sidebar on a PC, enable vertical scrolling. When the panel is not at the high level, disable content scrolling and prioritize panel position switching through vertical dragging. |
| 3 | Bottom operation area | Fix the favorites, share, route, and navigation operations at the bottom of the page. Allocate the remaining height to the details content area using [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight). The bottom operation area maintains a fixed height and avoids the safe area to ensure that key operations are always reachable. |

#### Route Planning Page

The route planning page is the core service page of the map navigation app. After a user selects a destination, the page needs to display the start and end points, travel methods, and route solution list, and draw the route on the map. On this page, ensure that the route information is clear and sufficient map space is reserved for observing the route direction. Below shows the effects on different devices.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Horizontal/Vertical Breakpoint** | **sm/md** | **sm/lg** | **md** | **lg, xl** |
| Panel type | Mini panel at the bottom | Bottom panel | Floating panel | Floating panel |
| Route planning page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/OTJ3776VTo--PICRL9rkKQ/en-us_image_0000002795405034.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=057C94DF9CCB9426916BD72D3118B0F803E77967F5F555FE0BDBDDB642377E63) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/xbls8l7jQm6kR8c504dmkA/en-us_image_0000002824005007.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=84FEA8F6634AB1C858E5D9664839A348FAAE0BEC02A9AFCEA7196BA3D4DE0E20) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/Xy9ArNMKQeCp-HdKGwnmIQ/en-us_image_0000002795564956.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D041F57C9596562A17781CFDFB1DE98DA9AA53D1BE951D9F0C7926F7CB60E06) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/vvjWetRdQ_Kiuke5hW_0cQ/en-us_image_0000002795564950.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D83853C7015A2045C0EC534134A8A2F0C0978BC5E6FBE7A8A946054ACC278EBF) |

**UI Development**

In the bottom panel scenario, the start and end points, current route summary, and route list are preferentially displayed at the middle level of the route planning page. In the mini panel scenario, the route information should focus on the start and end points to reduce the blocking of the map by the multi-solution list. In the floating panel scenario, the route panel is located on the side of the map, allowing users to view both the route summary and map route.

The following table describes the details and implementation solution of the route planning page.

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Map route area | Call [MapController.addPolyline()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolyline) to draw the route polyline and use **MapController.animateCamera()** to focus the map camera on the route. |
| 2 | Start and end point information | Use the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component to display the start and end points. The name of the selected place is displayed as the end point. |
| 3 | Travel method area | Use the [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) container to display the travel method entry horizontally and distinguish the current travel method by the selected state. |
| 4 | Route solution list | When the panel is at the high level, use the **List** component to display the route solution list vertically. When the panel is at the middle level or is a mini panel, use a horizontal widget to display the first three routes. |
| 5 | Bottom action button area | Fix the favorites, share, and start navigation buttons at the bottom of the page. The bottom operation area maintains a fixed height and avoids the safe area to ensure that key operations are always reachable. |
| 6 | Back button | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to place the back button on top of the map canvas so that the map container focuses on the route information. |

**Interactive Development**

The route planning page mainly involves the following interactions:

- Returning to the place details page: When the user taps the back button, the page triggers the return logic through the button tap event, calls the route clearing callback, restores the map status to place details, and returns to the previous page through NavPathStack.pop(). After the route is cleared, the map displays the current location marker again to prevent the route polyline from remaining in the details scenario.
  Take a bar-type phone as an example. The following figure shows how to return to the previous page by clearing the route and restore the location marker.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/NT_iVL8zQUCs7Gl-oRVXgg/en-us_image_0000002823965023.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=21F29AC97D5FB0AB134846BAF1643ED77849127FFCF34C604864F4C6777AC9EB)

**Functionality Development**

The route planning page is responsible for route request, route result processing, and map route synchronization.

- Route request: When the page is displayed, the map status is switched to route planning, and the old route is cleared. Then, the current location is preferentially used as the start point. If the current location is not ready, the app waits for the location result. The coordinates of the start point are converted using map.convertCoordinateSync(), and then navi.getDrivingRoutes() of Map Kit is used to start driving route planning. Parameters such as origins and destination are passed through DrivingRouteParams.
- Route result processing: After the route planning is successful, the page saves the route RouteResult.routes and extracts RouteRoad data from the steps of the first route to draw the route on the map. In addition, the total duration and distance are obtained based on the values of duration and distance in the route steps, and different route options are displayed in the route solution list.
- Route map synchronization: After the route road data is prepared, the page passes RouteRoad to the map container through the route ready callback. The map container converts RouteRoad.polyline into a route site set, calls the MapComponentController.addPolyline() API to draw the route polyline, and configures the polyline style and arrow texture using MapPolylineOptions. Then, the container calculates the northeast and southwest corners based on the route sites, passes the coordinates to map.newLatLngBounds() to generate a camera update object, and calls MapComponentController.animateCamera() to display the entire route within the visible area of the current map.

#### Live view

After the navigation app is switched to the background, the user may still want to view the distance, vehicle information, or navigation status. The live view can display key status in the notification center and capsule area, reducing the need for users to frequently return to the app.

Before reading this topic, you need to be familiar with the [introduction to Live View Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-introduction) and [applicable scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-introduction#applicable-scenarios) and make [preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-preparations). The following describes how to develop the live view.

**UI Development**

The live view page can be displayed in a widget or a capsule. The live view widget is displayed in the notification panel, and the live view capsule is displayed in the status bar. After a user taps the live view capsule, the live view widget is displayed. On bar-type phones and foldable devices, the following designs are available:

|  |  |  |
| --- | --- | --- |
| Scenario | Live Widget | Live Capsule |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/jgu3ZAS7TWC6I8NR58Pl5A/en-us_image_0000002795405010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A2296FB05CC44110215E6A549FED43237749A89A8B86BD63B5083F6884E69E7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/kvJJ0XnuQ0Kq-KkWo2Nfpg/en-us_image_0000002795405012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB1298FFD68CFB7695BD23A693CED638D1C7E695287247BF1BB2CA4547EAFD69) |

The following table describes the details and implementation solution of the live view in different scenarios.

|  |  |  |
| --- | --- | --- |
| No. | Description | Implementation |
| 1 | Widget | By default, the live view widget can be displayed on multiple devices. This app uses the [navigation template](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-create-locally#navigation-template). When the live view widget is started, it is displayed on the notification panel. When you tap the live capsule, it is displayed on the status bar. |
| 2 | Capsule | By default, the live view capsule can be displayed on multiple devices. This app implements the [TextCapsule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#textcapsule) effect. |

#### PC Pages

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop map navigation apps for PCs. Most of the interaction logic of map navigation apps on PCs is similar to that on mobile devices. This section only describes the differences.

#### Window Adaptation

- Window mode
  Mapping navigation apps support full-screen and freeform window modes on PCs. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). By using responsive components within the app, the layout can automatically adapt to the window size in both full-screen and freeform window modes.
- Immersive Window
  According to the UX design specifications, the immersive effect needs to be implemented in both full-screen and freeform window modes. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). In full-screen mode, the immersive effect is implemented by calling [window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9). In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the page content extends to the title bar area, achieving an immersive display effect.

#### Map Container Page

The map container page on the PC has the same functions as that on the mobile device. The information panel is fixed in the sidebar, and the map canvas and PC decoration toolbar are displayed on the right of the panel. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/1i4XCb4zTiealHh2lVzzkw/en-us_image_0000002823964999.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=853B0D27327E719EEF411129B20C43BD304563D667FB329C88AD8044C7527428)

**UI Development**

The map container page on the PC uses an embedded layout to organize the sidebar, map canvas, and toolbar. It consists of the following areas:

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Fixed sidebar | [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) is used to fix the width of the sidebar. The information panel inside the container is reused to display the service page. |
| 2 | Map canvas | The implementation solution is the same as that for implementing the layout of the map canvas area on the [map container page](#section1728173982316). |
| 3 | Map operation area | The [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component is used to overlay the toolbar area on the main map area. |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/42n6lQJgSVKS19DJjA6EIQ/en-us_image_0000002824004995.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E7201CA2525FB3281B9AA98E9EFAC0A417D4B647225D9FF2DC7566B7F19528D)

#### Home Page

The home page on the PC is always displayed in the sidebar, and the main area of the map is complete and can be browsed. The running effect is as follows:

**UI Development**

The home page on the PC is always displayed in the sidebar, which consists of the following areas:

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Search entry | The implementation solution is the same as that for implementing the layout of the [home page on mobile devices](#section1813183410226). |
| 2 | Travel function area |  |
| 3 | Place recommendation area |  |

#### Place search page

On the place search page on the PC, the search result list is displayed in the sidebar, and the search result markers are displayed in the main map area. The running effect is shown in the figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/80MiW6fmSQ2806UwV_tiTA/en-us_image_0000002795405008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B24AA999704B745D0620397004C9C6A93C7FE543B0336EC678CC3C332A83841)

**UI Development**

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Search input area | The implementation solution is the same as that for implementing the layout of the [place search page on mobile devices](#section12545345162216). |
| 2 | Result list |  |
| 3 | Map marker |  |

#### Place Details Page

The place details page on the PC is fixed in the sidebar. Users can view the destination location on the map while confirming the location information. The running effect is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/dWX6pG7VSouKhUgtsO2-dw/en-us_image_0000002795405040.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=10FD3B9AF9785EF8747DF7B9A27819A67877E0EA7EA93B46F7D8015C24CBDBC6)

**UI Development**

The PC location details page contains the following areas:

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Basic place information area | The implementation solution is the same as that for implementing the layout of the [place details page on mobile devices](#section6685652152210). |
| 2 | Extended content area |  |
| 3 | Bottom operation area |  |

#### Route Planning Page

On the route planning page on the PC, the start and end points and route solutions are displayed in the sidebar, and the complete route is displayed in the main map area. The running effect is shown in the figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/AdCtvgqwT7ivzfTgMiwkew/en-us_image_0000002824005015.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=83BE5834186D9BBFC550E7EAC3B68C00B9D5345B5CC59CA2F3C8B828B46351AB)

**UI Development**

The route planning page on the PC mainly consists of the following areas:

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Start and end point information | The implementation solution is the same as that for implementing the layout of the [route planning page on mobile devices](#section35318452315), except for the position of the back button. |
| 2 | Travel mode area |  |
| 3 | Route solution list | Use a vertical list to display the route solutions, including the route policy, total distance, and total time required. |
| 4 | Map route area | The implementation solution is the same as that for implementing the layout of the[route planning page on mobile devices](#section35318452315). |

#### Sample Code

[Map Navigation (ArkTS)](https://gitcode.com/HarmonyOS_Samples/multi-travel-navigation/blob/master/README_EN.md)
