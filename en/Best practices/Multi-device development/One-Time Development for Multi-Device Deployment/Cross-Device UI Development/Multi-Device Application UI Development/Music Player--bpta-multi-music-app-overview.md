---
title: "Music Player"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-music-app-overview
fileName: bpta-multi-music-app-overview
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:05"
---
# Music Player

#### Overview

This topic walks you through achieving one-time development for multi-device deployment in the development of a music player. Listening to music is one of the most popular daily entertainment activities for the general public, and music player apps are the core medium for this. The multi-device music playback case focuses on core pages such as the home page, playlist details page, and full-screen playback page, covering the entire music appreciation process from music browsing, playlist viewing, to immersive playback. The following will walk you through the key layout capabilities and their implementations. Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, PCs, Vision devices, and wearables.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development, helping you develop music player apps that can be deployed on multiple devices.

- UX Design: describes the interaction logic and common design points of music player apps. You can directly refer to the design points of similar apps.
- Project Management: describes the configurations required for a project of one-time development for multi-device deployment and recommends a clearly three-layer architecture.
- Mobile Page, PC Page, Vision Page, and Wearable Page: describe the design principles and implementation methods of window adaptation and page development by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the app UX design, see [Music/Audiobook](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples1-0000001957369849#section12973333171715). The following figure shows the design reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/CgszMy9mQjaeuUuW3pEigw/en-us_image_0000002795405334.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBA78FFF5AA2767974E1AAF9BC39CBD12387E78AE2FD06B2CE342EECF6ADF5CE)

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **products** (product customization layer), **features** (basic feature layer), and **common** (common capability layer). Each layer has clear responsibilities and independent functions, providing developers with a clear, efficient, and scalable design solution. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Modify the project based on the development requirements of the multi-device music app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

The multi-device music app uses the recommended layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: provides independent entries and page assembly for different device forms. For example, products/default is oriented to phones and tablets, while products/watch, products/tv, and products/pc are oriented to wearables, Visions, and PCs, respectively.
- features layer: contains three core service modules: home page, list page, and playback page. A HAR package is created for each module, which can be referenced by the products layer as required. The modules are independent of each other, facilitating subsequent maintenance and iteration.
- common layer: stores basic capabilities such as common constants, the log utility class, and window management utility in a centralized manner to implement code reuse and reduce redundancy. These capabilities can be uniformly called by other modules.

The project structure is as follows:

```
├── common                                                  // Common capability layer directory
│   └── musicbasic                                          // Basic HAR: song data, global status, breakpoints, and window tools
│       └── src/main                                        // Standard module source code and resource root directory
│           ├── ets                                         // Root directory of the ArkTS service source code
│           │   ├── api                                     // API DTO and mapping
│           │   ├── constants                               // Common constants
│           │   ├── data                                    // Data model of songs, playlists, and recommendation feeds
│           │   ├── db                                      // Access data such as that in the memory song library
│           │   ├── model                                   // Global playback control status, menus, and songs
│           │   └── util                                    // Tools such as logs, breakpoints, windows, and persistent facades
│           └── resources                                   // Strings, colors, media, and rawfile resources
├── features                                                // Feature HAR: split by service capability
│   ├── player                                              // Player: full-screen page, lyric, and audio playback encapsulation
│   │   └── src/main                                        // Standard module source code and resource root directory
│   │       ├── ets                                         // Root directory of the ArkTS service source code
│   │       │   ├── constant                                // Player and lyric constants
│   │       │   ├── model                                   // Playback UI model, media services, and lyric items
│   │       │   ├── util                                    // LRC, background playback, and playback intent shell
│   │       │   ├── view                                    // Playback page UI components (including adaptation for wearables)
│   │       │   └── viewmodel                               // ViewModel of the playback page
│   │       └── resources                                   // Module string, icon, and theme resources
│   ├── playlist                                            // Playlist: details page, column, and mini playback control bar
│   │   └── src/main                                        // Standard module source code and resource root directory
│   │       ├── ets                                         // Root directory of the ArkTS service source code
│   │       │   ├── model                                   // Playlist, list UI model and data source
│   │       │   ├── util                                    // Tools such as playlist demo data
│   │       │   ├── view                                    // Playlist page and mini bar UIs (including wearable route UIs)
│   │       │   └── viewmodel                               // ViewModel for the association between the playlist and playback control
│   │       └── resources                                   // Module string and icon resources
│   └── recommendation                                      // Recommendation home page, wide-screen panel, and home page mini bar
│       └── src/main                                        // Standard module source code and resource root directory
│           ├── ets                                         // Root directory of the ArkTS service source code
│           │   ├── model                                   // Recommendation block UI model and data source
│           │   ├── util                                    // Tools for recommendation demo data
│           │   ├── view                                    // UIs such as the recommendation home page, mini bar, wide-screen panel, and wearable home page
│           │   └── viewmodel                               // ViewModel of the recommendation home page
│           └── resources                                   // Module string, banner, and theme resources
└── products                                                // Entry for HAPs of different device forms
    ├── default                                             // Entry for phone/tablet apps
    │   └── src/main                                        // Standard module source code and resource root directory
    │       ├── ets                                         // Root directory of the ArkTS entry and pages
    │       │   ├── entryability                            // Entry ability
    │       │   ├── pages                                   // Page routes (main navigation and shell)
    │       │   └── phonebackupextability                   // Extended backup ability on the phone
    │       └── resources                                   // Permission declaration, page profile, icon, and multi-language support
    ├── pc                                                  // App entry for PCs/2-in-1 devices
    │   └── src/main                                        // Standard module source code and resource root directory
    │       ├── ets                                         // Root directory of the ArkTS entry and pages
    │       │   ├── pages                                   // PC home page and route page
    │       │   ├── pcability                               // PC entry ability
    │       │   └── pcbackupability                         // PC backup extension ability
    │       └── resources                                   // Layered icons, page profile, and multi-language support
    ├── tv                                                  // App entry for smart large screens
    │   └── src/main                                        // Standard module source code and resource root directory
    │       ├── ets                                         // Root directory of the ArkTS entry and pages
    │       │   ├── pages                                   // TV home page and route page
    │       │   ├── tvability                               // TV entry ability
    │       │   └── tvbackupability                         // TV backup extension ability
    │       └── resources                                   // Layered icons, page profile, and multi-language support
    └── watch                                               // App entry for wearables
        └── src/main                                        // Standard module source code and resource root directory
            ├── ets                                         // Root directory of the ArkTS entry and pages
            │   ├── pages                                   // Wearable home page and route page
            │   ├── watchability                            // Wearable entry ability
            │   └── watchbackupability                      // Wearable backup extension ability
            └── resources                                   // Watch face icons, route profile, and multi-language support
```

#### Mobile Page

This section describes how to use layout capabilities to adapt the home page, playlist details page, and full-screen playback page to different device forms such as bar-type phones, foldables, and tablets based on the same set of service logic. It also outlines the key points of window adaptation related to this example.

#### Window Adaptation

- Window mode
  Adapted devices support full-screen, split-screen, floating window, and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system. By listening for window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes.
- Window orientation
  On bar-type phones, only the portrait mode is recommended. On large screens, such as bi-fold (unfolded), tri-fold (unfolded), and tablets, rotation in four orientations controlled by the rotation switch in the control panel is recommended. For mobile apps, it is recommended that the **orientation** field in the [module.json5](https://gitcode.com/HarmonyOS_Samples/MusicHome/blob/master/products/default/src/main/module.json5) configuration file be set to **follow_desktop** (following the rotation mode of the home screen). For details, see [Configuring a Rotation Policy for an App](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction#section714419371037).
- Immersive window
  You can implement the immersive windows in different modes (full-screen, split-screen, floating window, and freeform window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You are advised to use the component-level immersive solution (component-based page immersion) to [implement the immersive effect](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section180431120426) and dynamically avoid the safe area to ensure the immersive display effect. In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the app page extends to the title bar area, achieving an immersive display effect.

#### Home Page

The home page of the music app displays the recommended information flow and quick entries to meet the requirements of previewing and browsing playlists. In this example, the main content of the home page is organized in **RecommendPage** and assembled by multiple partition components.

The following figures show the effect.

| Horizontal/Vertical Breakpoint | sm/md | sm | md | lg, xl |
| --- | --- | --- | --- | --- |
| Home page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/dVH26AvTQw-iQLI_dPclkw/en-us_image_0000002795565286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=901D9B59E17C39E0FC99004B56EB90D3247B115650EF942E6DD451FBFF57B013) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/51EryGYMRmaXMinn97hryQ/en-us_image_0000002795565280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=168F0DECA79BA0B3648E82FF5D1612D6C5FC3F3486FE0BC7319F2B5DDADDF515) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/eFUm2DscTECzIoEM-biZlA/en-us_image_0000002795405346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B721E743E753D7A7B4B3A0582C32C9793EF1B3B8551380F43E3FDC1B3F7F3D1F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/6TAhIkltQtaSWQ6-OqRkOw/en-us_image_0000002795405336.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=50953810D3F2333A40495E967B764234A9FFDBEC15D630B09FC7190D0CB322EA) |

**UI development**

The following table describes the implementation solutions for each area.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Bottom tab | Use [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) to implement this feature. In addition, use the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component on devices with an earlier API version. |
| 2 | Top tab and search box | Use the responsive layout to implement this feature. Implement the line-breaking display by listening for breakpoint changes. When the horizontal breakpoint is sm, the component is displayed in two lines. When the horizontal breakpoint is md, lg, or xl, the component is displayed in a single line. |
| 3 | Playlist card list | Use the responsive component [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) together with the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement horizontal scrolling. |
| 4 | Category tag area |  |
| 5 | Recommended for You area |  |
| 7 | Music list | Use the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component together with [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) to render the list, and use the **lanes()** attribute to set the number of responsive columns. Display one column when the horizontal breakpoint is sm, two columns when the horizontal breakpoint is md, and three columns when the horizontal breakpoint is lg or xl. |

#### List Page

The list page displays the playlist header image and track list, and provides a mini playback bar on the page to continue playback control. The corresponding implementation is concentrated in the **PlaylistDetailPage** and related **Section** components.

The following figures show the effect.

| Horizontal/Vertical Breakpoint | sm/md | sm | md | lg, xl |
| --- | --- | --- | --- | --- |
| List Page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/mHQeUAcbQQyMa2k9cGtl2A/en-us_image_0000002824005311.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F80E7EA81DF807C4FCEAC37BEC117FC4F96E5D4A36676999A7FF312E48121BF7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/9x0HXnkiT_WQ_YJ5Y0iyNg/en-us_image_0000002795565278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E97202D6D6CD162A05A7528B236E0C8EF34ACF9B5438C494AD935353E86DD2F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/oe1cNU3PThmPdpJz7f9YZA/en-us_image_0000002795565282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A89AE8FDEF902A2FCBB692CB68E185A059FF42C4F02C49F012E97E5C9BC1A6C5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/NzRfoDcmRca_X29OsJWUig/en-us_image_0000002823965335.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=47E9B6E5C014EB2DC737441C24E08A7DDB933ED84A7838234672B83024182624) |

**UI development**

The list page uses the grid system to distinguish between narrow-screen stacking and wide-screen column division.

- Narrow screen (for example, the column width is fully occupied at the horizontal breakpoints sm and md): The cover information area and list area occupy the full column in GridRow, presenting an image on top and text below layout.
- Wide screen (for example, horizontal breakpoints lg and xl): The cover information area and list area in the same GridRow are divided into four columns and eight columns based on the column span, implementing left-right column division.

The following table describes the implementation solutions.

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Title bar | Use [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) to implement this feature and support the scrolling gradient effect (**IMMERSIVE_GRADIENT_BLUR**). |
| 2 | Cover information | Use the responsive component [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex) to implement this feature. When the horizontal breakpoint is sm or md, use the horizontal layout. When the breakpoint is lg or xl, use the vertical layout. |
| 3 | List area | Use [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) and [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) to implement list rendering, and use the **lanes()** attribute to set the number of responsive columns. When the horizontal breakpoint is sm, one column is displayed. When the breakpoint is md, lg, or xl, two columns are displayed. |
| 4 | Playback bar | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement the playback bar, which consists of the cover area and music control area. The cover area uses the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to stack the circular progress bar. |

#### Playback Page

The playback page is used to display the cover, progress bar, and lyrics in an immersive manner, and provides interactive functions such as gesture-based collapse.

The following figures show the effect.

| Horizontal/Vertical Breakpoint | sm/md | sm | md | lg, xl |
| --- | --- | --- | --- | --- |
| Playback page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/GUHLMfDISxy0_Esb1CF0hg/en-us_image_0000002824005315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=79D510A56B8DACB4CBA6FF6D8F9D8B91C3C5EFC4C12781D8A2755FA5F6163235) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/mUg-0oxKTc6zQd2SqvP7xg/en-us_image_0000002795565292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1D81B15D575EBE5DAFA3DB3F4516EDB9338865295DD01697758F292AFB33227) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/CWUGyqnATCCPKLXA9Lqv1w/en-us_image_0000002823965339.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B36141832F0681524A6B1519AD40EA69B057B45EE7B750A2F17ACC7280CA277) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/NlCRQaoeRCSJsf7-VifWjw/en-us_image_0000002823965321.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FA2E7CE6DE8F81EDEEEFBDD4B3C4996018BF08AAF90B123F22419D07E498776) |
| Lyrics page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/1seqVpUnTXWrceITvnoCbg/en-us_image_0000002823965319.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE09B33A9F15A73530ECCBE4B42BB39F80D045A3B6483D8A3D820FB5864BF3B3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/nE2kIhnsR3eNDrPffPwRNg/en-us_image_0000002795565288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5EC6A26D3A588F7D3693110390EAFC3DCC7994E7EBE959296691E29F6DDE425) |  |  |

**UI development**

The full-screen playback page uses [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) and [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) to switch between narrow and wide screens.

- Narrow screen (for example, the column width is fully occupied at the horizontal breakpoint sm): Use the Swiper component to display the cover, song information, and lyrics on different pages.
- Wide screen (for example, horizontal breakpoints md, lg, and xl): Use the GridRow component to arrange the song information control area and lyrics area in two columns.

The following table describes the implementation solutions.

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Top bar | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement the top bar, which contains the back icon and share button. |
| 2 | Cover area | Use the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) component to implement this feature, and use the **scale()** attribute to implement the scaling animation when the user swipes down to close the cover. |
| 3 | Control area | Use the [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) component to implement the vertical layout, and the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement the progress bar. |
| 4 | Lyrics area | Use the [Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) component to draw lyrics line by line. |

#### PC Page

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop music apps for PCs.

#### Home Page

The home page on the PC is divided into eight areas.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/LV_fl_zOQV-ZmMvjEkuZFg/en-us_image_0000002795405356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=52CCD35552C791BC254633D1B7E6C64924A9A578FC5E224F55C414820EBC193E)

**UI development**

The following table describes the implementation solutions for each area.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Tab navigation | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. |
| 2 | Top tab and search box | Same as the implementation solution in [Home Page](#section29721612105717). |
| 3 | Playlist card list |  |
| 4 | Category tag area |  |
| 5 | Recommended for You area |  |
| 7 | Music list |  |
| 8 | Playback bar | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement the playback bar, which consists of the cover area and music control area. The cover area uses the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to stack the circular progress bar. |

#### List Page

The list page on the PC is divided into five areas.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/kJ7CfXaYRdOveVGw04tFtg/en-us_image_0000002824005313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DB67F3086760BAE35190B214138672ECDBE1D01F82D4170660B50EA0A5E29CF)

**UI development**

The following table describes the implementation solutions.

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Tab navigation | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. |
| 2 | Title bar | Same as the implementation solution in [List Page](#section15311254145716). |
| 3 | Cover information |  |
| 4 | List area |  |
| 5 | Playback bar |  |

#### Playback Page

The implementation effect of the playback page on the PC is the same as that on the mobile device. For details, see [Playback Page](#section143891320165811).

#### Vision Page

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop music apps for Visions.

#### Home Page

The home page of the Vision is divided into four areas.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/d-A3uEcjSPquAD_MWxA8Cg/en-us_image_0000002795405352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F691D0C17CBF443E72FB2D79BA199EA08C84396098EFD5626392B4C8123B600)

**UI development**

The following table describes the implementation solutions for each area.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Capsule navigation bar on the top | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement the horizontal layout and the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component to implement capsule navigation. |
| 2 | Playlist card list | Same as the implementation solution in [Home Page](#section29721612105717). |
| 3 | Recommended for You area |  |
| 4 | Music list |  |

#### List Page

The display effect of the list page on the Vision is greatly different from that on the mobile device. It is recommended that the list page on the Vision be developed separately and divided into two areas.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/s02T06JXRMi_8_e364YkRg/en-us_image_0000002824005317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA57477575FCEA60C73CCF74FFEEB1C3E6678C77B2FAA326640F412B7C7AE150)

**UI development**

The following table describes the implementation solutions.

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Playlist information | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement horizontal layout. |
| 2 | List area | Use [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) and [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) to implement list rendering. |

#### Playback Page

The implementation effect of the playback page on the Vision is the same as that on the mobile device. For details, see [Playback Page](#section143891320165811).

#### Wearable Page

This section describes how to use layout capabilities to develop independent apps on wearables. The following will show you the designs and implementations for typical pages such as the home page, music list page, and playback page one by one.

#### Home Page

The home page on the wearable uses [ArcSwiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper) to implement horizontal switching between the home page and the playlist page, and displays the currently playing music on the home page for easy user operations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/UFHuIsDeTh-l7vYjTMcFaA/en-us_image_0000002823965341.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EF34E936EFF3568FC23ADED0637688161FAF0CBD91FFFF3CFF1FBDB7A56B9F5)

The following table describes the implementation solutions.

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Title bar on the top | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement horizontal layout of the title and search button. |
| 2 | Playback control bar | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement the playback bar, which consists of the cover area and music control area. |
| 3 | Recommendation area | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to implement the image stacking effect. |

#### Playlist and Track List

The list page on the wearable mainly displays the song list.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/SiHuXdfNSkCwaMG-A0ragg/en-us_image_0000002824005305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=64B51852D2F9D808E4404D4C5B9AFF387A25FC67CD9C5D4E59596E94707FCD44)

The following table describes the implementation solutions.

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Playlist page | Use the [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) component to display the list. |

#### Playback Page

The playback page on the wearable is divided into three areas.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/Bs2I8bFHR5mkhiL7N5fD6Q/en-us_image_0000002795405358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5716CF507D0FB58A1A24D17E0A993A8D9C433D914FC656B1D167DBBBA9F0E9CF)

The following table describes the implementation solutions.

|  |  |  |
| --- | --- | --- |
| **No.** | **Description** | **Implementation** |
| 1 | Song information | Use the [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) component to implement vertical layout of the song name and artist name. |
| 2 | Control area | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement horizontal layout of the previous song, play/pause, and next song buttons. |
| 3 | Auxiliary functional area | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement horizontal layout. |

#### Interactive Development

Due to limited screen space, it is inconvenient to directly add the volume adjustment function to the music app on wearables. Therefore, the crown listening function can be used to adjust the volume.

- Crown volume adjustment
  Wearables support the [onDigitalCrown](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown#ondigitalcrown) event, which is triggered when the crown is rotated after the component is focused. The music app can listen for this event on the playback page and adjust the volume by rotating the crown. For details about the interaction logic, see [Sample Code](#section520865982117).

#### Sample Code

- Music Album
