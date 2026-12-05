---
title: "Short Video"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-short-video-app
fileName: multi-short-video-app
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:42"
---
# Short Video

#### Overview

This topic uses short video apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development.

Short video apps are mainly used for video release, browsing, and user interaction. The main functional modules include home page recommendations, immersive video browsing, comment area details, and personal profiles. Based on these core features, the recommendation page, comment area, and personal profile are used as typical pages to describe how to develop these core features by complying with the differentiation, consistency, flexibility, and compatibility principles, helping you quickly master the capabilities of one-time development for multi-device deployment and develop a short video app.

Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, PCs, Vision devices, and watches.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development, helping you develop short video apps in multi-device development.

- UX Design: describes the interaction logic and common design points of short video apps, which can be directly referenced and reused by developers of similar short video apps.
- Project Management: uses a layered architecture of one-time development for multi-device deployment and uses a clear directory structure to organize the project and clearly define the logic of each layer. In addition, this section describes the architecture configuration applicable to short video apps.
- Mobile Pages, PC Pages, Vision Pages, and Wearable Pages: describe the design principles and implementation methods of window adaptation, page development, interaction development, and function development by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the UX design of short video apps, see [Short Video](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples1-0000001957369849#section286164710457) in the multi-device responsive design guide for audio and video apps. See the following figure for reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/3T-3r8M9TLqIdK-b0CBJFQ/en-us_image_0000002823964073.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F4E49098E8126B54B5210B0939629AFBC7115E9F4F0E1B5A11A134809B7F1AF)

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **common** (common capability layer), **features** (basic feature layer), and **products** (product customization layer). Each layer has clear responsibilities, providing developers with a clear, efficient, and scalable design architecture. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Modify the project based on the development requirements of the short video app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

The short video app uses the layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: The short video app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, PCs, Vision devices, and watches. The UI layouts of watches, PCs, and Vision devices differ greatly from that of other devices. Therefore, hap packages named wearable, pc, and tv need to be created separately at the products layer as the app entries for watches, PCs, and Vision devices. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap package named default is created at the products layer as the app entry for these devices.
- features layer: The short video app consists of three core service modules, which are the video playback page (adaptive_video), comment area (comment), and personal profile (individual) modules. A HAR package is created at the features layer for each service module, which can be referenced by the products layer as required. These service modules are independent of each other, facilitating subsequent maintenance and iteration.
- common layer: A basic capability HAR package (base) is created at the common layer to implement code reuse and reduce redundancy. This package stores basic capabilities that need to be shared by multiple modules, such as common constants, breakpoint utilities, blank page components, globally encapsulated navigation components, image and text components, and window management utilities. These capabilities can be uniformly called by other modules.

The project structure is as follows:

```
├
├── common                                                 // Common capability layer
│   └── multishortvideobase
│       └── src
│           └── main
│               ├── ets
│               │   ├── components
│               │   │   ├── MSVEmptyComponent.ets          // Common component for empty pages
│               │   │   ├── MSVTabs.ets                    // Common component for tabs
│               │   │   └── MSVTextIcon.ets                // Common component for images and text
│               │   ├── constants
│               │   │   └── CommonConstants.ets            // Common constants
│               │   ├── model
│               │   │   └── MSVDataModel.ets               // Common data model
│               │   └── utils
│               │       ├── AdaptiveImmersion.ets          // Immersive algorithm files
│               │       ├── ImmersionConstants.ets               
│               │       ├── ImmersionManager.ets                 
│               │       ├── ImmersionRules.ets                   
│               │       ├── Logger.ets                     // Logger
│               │       ├── WidthBreakpointType.ets        // Breakpoint utility
│               │       └── WindowUtil.ets                 // Window utility
│               └── resources
├── features                                               // Basic feature layer
│   ├── multishortvideoadaptivevideo                       // Video playback layer
│   │   └── src
│   │       └── main
│   │           ├── ets
│   │           │   ├── model
│   │           │   │   └── AvDataSourceModel.ets          // Video playback data model
│   │           │   ├── view
│   │           │   │   ├── AdaptiveAVPlayer.ets           // Core file for video playback
│   │           │   │   └── AdaptiveVideo.ets              // Video playback and control layer
│   │           │   └── viewModel
│   │           │       └── AvDataSourceViewModel.ets      // Video playback data
│   │           └── resources                              // Video playback resource file
│   ├── multishortvideocomment                             // Comment area
│   │   └── src
│   │       └── main
│   │           ├── ets
│   │           │   ├── model
│   │           │   │   ├── CommentDataModel.ets           // Comment area data model
│   │           │   │   └── ReplyDataModel.ets             // Reply data model in the comment area
│   │           │   ├── view
│   │           │   │   └── Comment.ets                    // Core service of the comment area
│   │           │   └── viewmodel
│   │           │       └── CommentViewModel.ets           // Comment area data
│   │           └── resources                              // Resources of the comment area
│   └── multishortvideoindividual                          // Personal works page
│       └── src
│           └── main
│               ├── ets
│               │   ├── components
│               │   │   ├── Builders.ets                 
│               │   │   └── Individual.ets                 // Personal works page
│               │   ├── model
│               │   │   └── WorksDataModel.ets             // Data model of the personal works page
│               │   ├── view
│               │   │   ├── IndividualByRouter.ets         // Personal works page route
│               │   │   └── Works.ets                      // Works on the personal works page
│               │   └── viewmodel
│               │       ├── IndividualTabsViewModel.ets  // Personal works page data
│               │       └── WorksViewModel.ets             // Works data
│               └── resources                              // Resources for the personal works page
└── products                                               // Product customization layer
    ├── default                                            // Default product (mobile phone and tablet)
    │   └── src
    │       └── main
    │           ├── ets
    │           │   ├── components           
    │           │   │   ├── Builders.ets                   // Common builder
    │           │   │   └── SubTabsComponent.ets           // Sub-tab component
    │           │   ├── defaultability
    │           │   │   └── MultiShortVideoDefaultAbility.ets
    │           │   ├── view
    │           │   │   ├── Index.ets                      // Home page
    │           │   │   └── SplitComment.ets               // Comment on the panel at the side
    │           │   └── viewmodel
    │           │       ├── MainTabsViewModel.ets          // Data on the main tab page
    │           │       └── SubTabsViewModel.ets           // Data on the sub-tab page
    │           └── resources                              // Resource file
    ├── pc                                                 // PC product
    │   └── src
    │       └── main
    │           ├── ets
    │           │   ├── components
    │           │   │   └── Builders.ets                   // Common builder
    │           │   ├── model
    │           │   │   └── ContentParamsModel.ets         // Content data model
    │           │   ├── pcability
    │           │   │   └── MultiShortVideoPcAbility.ets   // Default entry
    │           │   ├── view
    │           │   │   ├── Index.ets                      // Home page
    │           │   │   └── SplitComment.ets               // Comment on the panel at the side
    │           │   └── viewmodel
    │           │       └── MainTabsViewModel.ets          // Data on the main tab page
    │           └── resources                              // Resource file
    ├── tv                                                 // Vision product
    │   └── src
    │       └── main
    │           ├── ets
    │           │   ├── components
    │           │   │   ├── Builders.ets                   // Common builder
    │           │   │   └── TvTabs.ets                     // Vision tabs
    │           │   ├── model
    │           │   │   └── ContentParamsModel.ets         // Content data model
    │           │   ├── tvability
    │           │   │   └── MultiShortVideoTvAbility.ets   // Default entry
    │           │   ├── view
    │           │   │   ├── Index.ets                      // Home page
    │           │   │   └── SplitComment.ets               // Comment on the panel at the side
    │           │   └── viewmodel
    │           │       └── MainTabsViewModel.ets          // Data on the main tab page
    │           └── resources                              // Resource file
    └── wearable                                           // Wearable
        └── src
            └── main
                ├── ets
                │   ├── components
                │   │   ├── Builders.ets                   // Common builder
                │   │   └── SubTabsComponent.ets           // Vision tabs
                │   ├── view
                │   │   └── Index.ets                      // Home page
                │   ├── viewmodel
                │   │   ├── MainTabsViewModel.ets          // Data on the main tab page
                │   │   └── SubTabsViewModel.ets           // Data on the sub-tab page
                │   ├── wearableability
                │   │   └── MultiShortVideoWearableAbility.ets
                └── resources                              // Resource file
```

#### Mobile Pages

This section describes how to use layout capabilities to optimize a short video app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets, adapting a set of code to multiple devices at the page level. In addition, this section describes the window adaptation solutions for the preceding devices, as well as the interaction and function development of each page.

#### Window Adaptation

- Window mode
  Adapted devices support full-screen, split-screen, floating window, and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system. By monitoring window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes.
- Window orientation
  Set the **orientation** attribute to **follow_desktop** under [abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) in the **module.json5** file of the HAP. For details, see the description of **FOLLOW_DESKTOP** in the [Other Orientation Types](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-rotation#other-orientation-types) section of **Window Rotation**.
- Immersive window
  You can implement the immersive windows in different modes (full-screen, split-screen, floating window, and freeform window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You can implement immersive windows in full-screen, split-screen, and floating window modes using [window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9). In addition, dynamic safe area avoidance is required to ensure the display effect. In freeform window mode, use [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11) to hide the title bar and display only the three buttons in the upper-right corner. In this way, the app page extends to the title bar area, achieving an immersive display effect.

#### Home Page

The home page of the short video app is designed for users to quickly browse recommended short videos. According to the function design, the app home page is divided into four to five areas, as shown in the following table.

| Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg |
| --- | --- | --- | --- | --- |
| Home page - Recommendation tab page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/fDLeKdy2TBGHCbDkBNB_DQ/en-us_image_0000002795564016.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C80090A98D891F11A03574ECAB4B17369E6395C5CE8189C25F6F33C1548B5E5D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/5O8IIuUpQ-G8TLiU63eu_w/en-us_image_0000002795404068.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EEF06AD01190C2F9ECC41C8396D8AE90727EE20C4FA4E1D937166F96FD738A8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/wJ4KTmatQrWAdpNQbaCSzw/en-us_image_0000002795564020.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C31BF6860EE6F8F43D230E1C2D2363835C9BACFF68F6A86BDBBFD23A2D1BEDF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/T3J-tbUiT52v4EtaWHTWkQ/en-us_image_0000002824004053.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E2F784B873EBA850AF522AB8CE7F11A85D4C0FBB3F963F3DB8DA1426E89E067) |

**UI Development**

The home page uses the extension capability and scaling capability of the adaptive layout of one-time development for multi-device deployment, as well as the responsive layout grid system, to implement the layout effect at different breakpoints. For details and implementation solutions, see the following table.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Short video playback area | Use the responsive component [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) to embed the third-party library [adaptive_video](https://gitcode.com/openharmony-sig/hadss_adaptive/tree/master/adaptive_video) to implement this feature. Videos are automatically played in immersive mode at different breakpoints. |
| 2 | Top tab and search box | Use the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) and [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#image-1) components to implement this feature. The image is fixed on the right, and the navigation bar is fixed in the middle. |
| 3 | Information and interaction area | Nest the basic container components [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) and [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) and combine them with basic components to implement the author and video introduction on the left, and the profile picture, like, comment, and share interaction area on the right. |
| 4 | Music area | Use the basic container components [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) and [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress) to implement this feature. Set the width to 100% so that the area automatically expands horizontally to fill the entire screen. |
| 5 | Bottom Tab Bar | Use the [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component to implement the floating style for tabs. Set **systemMaterialEffect** of the **barFloatingStyle** attribute to the immersive light effect. |

#### Comment Page

The comment page of the short video app is mainly used for user interaction. The content on the comment page is divided into three areas, as shown in the following table.

| Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg |
| --- | --- | --- | --- | --- |
| Comment page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/lxqXqtf_TFCXX6vgB6bPPg/en-us_image_0000002795404078.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=45CC15BD74A96FAB2F3DC314FA879AA924C3D586A4D6D2906A6721B934A64F85) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/zo1khcFQTP2T8hjzLNWCMQ/en-us_image_0000002824004057.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=70A5B80CEFF74B27A5D90F8E1F9421DDCF4CF65AE36F62EDBBFECFDFB6D4B5ED) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/B-IvOTrcTrWrvCOdgW9xxg/en-us_image_0000002795404084.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAFEAEFC8F862D140479DE43CE6449E228FC899DE83E125D3ABEF673A3C5C5D9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/dPoh-JU7TUKYsywP-tSJlA/en-us_image_0000002795564022.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=042C08348FBAED7D5EE78D2303A32E4133F1B069407E7A96FF0CD7FAA3CD51D6) |

**UI Development**

The comment page is displayed in different forms on bar-type phones, unfolded foldable devices, and tablets. On bar-type phones, after a user taps the button to leave a comment, the comment area pops up from the bottom of the screen in [sheet transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition) mode. On unfolded foldable devices and tablets, the comment area is displayed in the split-screen mode of the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component. See the following table for details and implementation solutions.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title area | On bar-type phones, the title area provided by [sheet transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition) is used. On other types of devices, the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) and [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#image-1) components are used to implement this area. |
| 2 | Comment area | Use the responsive components [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) and [Repeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat) for repeated rendering to display comments. |
| 3 | Input area | Use the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component to implement this feature. The [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute is used to implement adaptive stretching to ensure that the search box is horizontally stretched across the screen at different breakpoints. |

#### Personal Works Page

- Personal works page

The personal works page mainly displays information such as the number of likes, followers, works, friends, personal profile, and published works of an author. According to the function design, the personal works page is divided into two to three areas, as shown in the following table.

| Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg |
| --- | --- | --- | --- | --- |
| Accessing the personal works page by switching tabs | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/h0DSyuG0SvGE880q5eVeCg/en-us_image_0000002824004055.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=93693565B2E38E1FC4D6A8253D13A80944C50690E3D6A62315C4656548B0F5D1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/3lybC_WMRm-TUON6U_jBeA/en-us_image_0000002824004051.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=42A2EAC9E7C356E4C1F3267D496E8D92C8EB173F1170221A775BA662F4661884) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/5R7qZpmHSYGm7lLCpngKzg/en-us_image_0000002795404076.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4D08591B81023DE0C198D1F2B6DBACF359B98C10CDA15AC9431410BE1400585) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/kmgfisdWQ5ys7ewus5Or7w/en-us_image_0000002795404082.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFF72485BB327E84065E682F887ABF844D23ABBD492970E4A4B6CD3C725297CA) |
| Accessing the personal works page by tapping the profile picture | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/lnkur_3bTQicgrT143MEkQ/en-us_image_0000002824004043.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EAE4CE18D4620912596F79338C318523C65713DA3FA70F4D76610E41C79D0EB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/9UpFrmfOTEaVMRSzW3I7_Q/en-us_image_0000002795564012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=44ECEF336A74F67CAF0B80853217C41AEF652F78BE1F46309CA663D7BFCA486E) |  |  |

**UI Development**

Users can access the personal works page by tapping the profile picture or the **Mine** tab. When a tab is tapped, tab switching is implemented using **tabContent**. When the profile picture is tapped, the display mode varies depending on the device type. On bar-type phones, the new page is displayed in full-screen mode through route redirection. On unfolded foldable devices and tablets, the new page is displayed in the side panel in split-viee mode using the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component. Components are displayed or hidden based on different breakpoints and entry conditions to adapt to multiple devices. The following table describes the implementation scheme.

**Personal Works Page**

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Account information and interaction | The interaction buttons and account information are displayed at different positions at different breakpoints. When a user taps the profile picture to access the personal works page, the personal works page is displayed with a close button. When a user taps the **Mine** tab to access the personal works page, the personal works page is displayed with the search and more buttons. |
| 2 | Author introduction | Use the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component to display author information. |
| 3 | Works area | Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component to implement this area. Use the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) attribute to dynamically adjust the number of columns displayed at different breakpoints. Combine the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute to image adaptive scaling of video preview images at different breakpoints. |

At the md or lg breakpoint, when a user taps the profile picture, their personal works are displayed in the side panel, and the author introduction in area 2 is not displayed.

#### PC Pages

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop short video apps for PCs. In addition, this section describes the interaction development implementation solution for each page in detail.

#### Home Page

The home page of the short video app is designed to recommend high-quality short videos. According to the function design, the app home page is divided into five areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/l5_32TwLSNOYy9V_8IDVyg/en-us_image_0000002823964061.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=64A6629D8E30ADB07F222433E37A10BB2B9384814E5350FCD3C8807627E5F990)

**UI Development**

The tabs on the PC home page use the sidebar layout. Components in other areas reference the HAR package of the core module in the **features** directory.

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Short video playback area | Reuse the mobile UI. For details, see the section about developing the [home page](#section11727449133819) on mobile devices. |
| 2 | Search box | Use the [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) component to fix the search box on the right. |
| 3 | Information and interaction area | Nest the basic container components [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) and [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) and combine them with basic components to implement the author and video introduction on the left, and the profile picture, like, comment, and share interaction area on the right. |
| 4 | Music area | Use the basic container components [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) and [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress) to implement this feature. Set the width to 100% so that the area automatically expands horizontally to fill the entire screen. |
| 5 | Side tab | Use the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component to implement the side tab on PCs. |

The PC page uses the side tab design for navigation, which requires separate adaptation. Both the comment page and personal works page reference the HAR package of the core module in the **features** directory to share the same core module code across multiple devices.

#### Vision Page

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop short video apps for Vision devices. In addition, this section describes the interaction development implementation solution for each page in detail.

#### Home Page

The home page of the short video app is designed to recommend featured videos to meet users' viewing needs. According to the function design, the app home page is divided into four areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/62D3kEghR0-Z3K7mOL2TWw/en-us_image_0000002795564028.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=60D5F649421E6030E76B5BA8A571A784D20B53CFF79BD66128AA0E6A24563F4C)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Short video playback area | Reuse the mobile UI. For details, see the section about developing the [home page](#section11727449133819) on mobile devices. |
| 2 | Top tab and search box | Use repeated rendering and the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#image-1) component to implement this feature. The search box is fixed on the left, and the navigation bar is fixed in the middle. |
| 3 | Information and interaction area | Nest the basic container components [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) and [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) and combine them with basic components to implement the author and video introduction on the left, and the profile picture, like, comment, and share interaction area on the right. |
| 4 | Music area | Use the basic container components [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) and [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress) to implement this feature. Set the width to 100% so that the area automatically expands horizontally to fill the entire screen. |

The Vision page requires only one level of tab and floats on the top of the screen. Therefore, separate adaptation is required. Both the comment page and personal works page reference the HAR package of the core module in the **features** directory to share the same core module code across multiple devices.

#### Wearable Pages

This section describes how to efficiently develop the UI of a short video app on wearables. In addition, this section describes the interaction development implementation solution for each page in detail.

#### Home Page

The home page of the short video app is designed to recommend featured videos to meet users' viewing needs. According to the function design, the app home page is divided into four areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/RIg-hnYWRD6rIk4d8GKZSw/en-us_image_0000002795404072.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=67CF375E798B31ECEC8EE1E8CC296A8D8AD55D11B22279A97BEBAD7E8C3FD5F5)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Short video playback area | Reuse the mobile UI. For details, see the section about developing the [home page](#section11727449133819) on mobile devices. |
| 2 | Top tab | Use the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component to display the navigation bar in the middle. |
| 3 | Information and interaction area | Nest the basic container components [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) and [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) and combine them with basic components to implement the author and video introduction on the left, and the like and comment interaction area on the right. |
| 4 | Bottom tab | Use the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component to display the navigation bar in the middle. |

#### Sample Code

- Multi-device Short Video Page
