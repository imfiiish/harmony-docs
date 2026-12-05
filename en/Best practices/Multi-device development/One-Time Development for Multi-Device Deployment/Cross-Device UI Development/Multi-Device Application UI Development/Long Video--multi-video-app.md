---
title: "Long Video"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app
fileName: multi-video-app
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:50:20"
---
# Long Video

#### Overview

This topic uses long video apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development.

The core of long video apps is immersive playback and user interaction, with main features including video recommendation, video search, video details, comment interaction, and full-screen playback. Based on these core features, the recommendation page, search page, and video details page are used as typical pages for development practice. The development process complies with the differentiation, consistency, flexibility, and compatibility principles, helping you quickly master the capabilities of one-time development for multi-device deployment and develop a long video app.

Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, PCs, and Visions.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development, helping you develop long video apps that can be deployed on multiple devices.

- UX Design: describes the interaction logic and common design points of long video apps, which can be directly referenced and reused by developers of similar long video apps.
- Project Management: describes how to build a code project of one-time development for multi-device deployment based on a layered architecture, clearly defining the logic of each layer through a clear directory structure, and provides an appropriate project configuration solution for long video services.
- Mobile Page, PC Page, and Vision Page: describe the design principles and specific implementation methods of window adaptation, page development, interactive development, and function development on mobile, PC, and Vision pages by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the UX design of long video apps, see [Long Video](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples1-0000001957369849#section10309114311327) in *Video and Music Applications*. The following figure shows the design reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/2KJo7t6-RBePp0j_WqRDsg/en-us_image_0000002795564812.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFD3C0E086C7A145D930E05C054F3AEB72E929C429E12DE0DA306D46F438854D)

#### Project Management

To improve the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **products** (product customization layer), **features** (basic feature layer), and **common** (common capability layer). Each layer has clear responsibilities and independent functions, providing developers with a clear, efficient, and scalable design architecture. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project of a layered architecture after learning how to create and configure such project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). You can then adjust the project based on the actual development requirements of the long video app to ensure that the project architecture aligns with the service scenario.

#### Project Structure

The long video app uses the recommended layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: The long video app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, PCs, and Visions. The UI layouts of Visions and PCs differ greatly from that of other devices. Therefore, HAPs named tv and pc are created separately at the products layer as the app entries of Visions and PCs. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap named default is created at the products layer as the app entry for these devices.
- features layer: The long video app mainly consists of three core service modules: recommendation (multivideorecommended), search (multivideosearch), and video details (multivideodetail). HAR packages are created at the features layer for the three service modules, which can be referenced by the products layer as required. These service modules are independent of each other, facilitating subsequent maintenance and iteration of the project.
- common layer: To implement code reuse and reduce redundancy, a basic capability HAR package (multivideobase) is created at the common layer. This package encapsulates basic capabilities shared by multiple modules, such as common constants, media playback tools, and window management tools, enabling upper-layer modules to directly call these capabilities.

The project structure is as follows:

```
├──common                                         // Basic feature layer
│  ├──multivideobase/src/main/ets                 // ArkTS source code for basic common capabilities
│  │  ├──constants
│  │  └──utils
│  └──base/Index.ets                              // External export API for basic common capabilities
├──features                                       // Common capability layer
│  ├──multivideorecommended/src/main/ets          // ArkTS source code for the recommendation module
│  │  ├──constants
│  │  ├──model
│  │  ├──utils
│  │  ├──view
│  │  └──viewmodel
│  ├──multivideorecommended/src/main/resources    // Resource files for the recommendation module
│  ├──multivideorecommended/Index.ets             // External export API of the recommendation module
│  ├──multivideosearch/src/main/ets               // ArkTS source code for the search module
│  │  ├──constants
│  │  ├──model
│  │  ├──view
│  │  └──viewmodel
│  ├──multivideosearch/src/main/resources         // Resource files for the search module
│  ├──multivideosearch/Index.ets                  // External export API of the search module
│  ├──multivideodetail/src/main/ets               // ArkTS source code for the video details module
│  │  ├──constants
│  │  ├──model
│  │  ├──utils
│  │  ├──view
│  │  └──viewmodel
│  ├──multivideovideodetail/src/main/resources    // Resource files for the video details module
│  └──multivideodetail/Index.ets                  // External export API of the video details module
└──products                                       // Product customization layer
   ├──default/src/main/ets                        // ArkTS source code for bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices
   │  ├──constants
   │  ├──defaultability
   │  ├──model
   │  ├──pages
   │  ├──view
   │  └──viewmodel
   ├──default/src/main/resources                 // Resource files for bar-type phones, bi-fold devices (Mate X series), tri-fold devices, and widescreen foldable devices
   ├──pc/src/main/ets                            // ArkTS source code for PCs
   │  ├──constants
   │  ├──model
   │  ├──pages
   │  ├──pcability
   │  ├──view
   │  └──viewmodel
   ├──pc/src/main/resources                      // Resource files for PCs
   ├──tv/src/main/ets                            // ArkTS source code for Visions
   │  ├──constants
   │  ├──tvability
   │  ├──pages
   │  └──view
   └──tv/src/main/resources                      // Resource files for Visions
```

#### Mobile Page

This section describes how to use layout capabilities to adapt a set of pages in the long video app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets. In addition, this section describes the window adaptation solutions for the preceding devices, as well as the interaction and function development of each page.

#### Window Adaptation

- Window mode
  Long video apps support four window modes on mobile devices: full-screen, split-screen, floating window, and freeform window. For details about the implementation, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes do not require special design and can be directly accessed through system capabilities. By monitoring window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for various window modes.
- Window orientation
  You can set the window orientation using [window.setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) in the app. For details, see [Window Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction). In a long video app, specific window orientation settings are applied only when the user switches to full-screen mode on the video details page. For details about the implementation logic, see [Video Details Page & Full-Screen Playback Page](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction#section0224819173914). In other scenarios, the app should follow the [rotation mode of the home screen](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-rotation#other-orientation-types). It is recommended that the **orientation** attribute under the [abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) tag in the **module.json5** file of the HAP be set to **follow_desktop**.
- Immersive window
  According to the UX design specifications, the immersive effect needs to be implemented in multiple window modes (full-screen, split-screen, and floating window modes). For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You can implement immersive windows in full-screen, split-screen, and floating window modes using [window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) and dynamically avoid the safe area to ensure a complete display effect.

#### Recommendation Page

The recommendation page is designed to recommend featured content to meet users' viewing needs. Based on the functional design, the content on the app recommendation page is divided into six areas, as shown in the following figures.

| Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg, xl |
| --- | --- | --- | --- | --- |
| Recommendation page - Featured tab page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/y_fF_lXIRsKrtnqqnkDYew/en-us_image_0000002795564838.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE8B7EA136F90AD033DE7514A5652A809E3BDC985E03F0647796082B73459239) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/dciJ_fiCQ4mE0OGke11DHQ/en-us_image_0000002795564858.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F382FE278FA2C508ABB02ABE1BEA5CC1BC63313E7E8081A6E9BC2274B9B119B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/Adf1nkODR4ukHPrsgfFDKg/en-us_image_0000002824004893.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DF73BA674382895017F04EFA3FA19C97CF32365AAAADCF515332D845120BE5B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/R6u0esisSWmPuAGQZ-PtXw/en-us_image_0000002824004897.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=215793FA6C95C220E64D1A1255EA42F758CA75DC4DD96CB262FFA599324D0B40) |

**UI development**

The recommendation page uses the extension capability and scaling capability of the adaptive layout of one-time development for multi-device deployment, as well as the responsive layout grid system, to implement the layout effect at different breakpoints. The following table describes the details and implementation scheme.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Banner | Use the responsive component [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) to implement this feature. The [displayCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#displaycount8) attribute is used to control the number of elements displayed in the viewport. When the horizontal breakpoint is sm or md, one element is displayed in the viewport. When the horizontal breakpoint is lg or xl, two elements are displayed in the viewport. With the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute, the adaptive scaling of banners at different breakpoints is implemented. |
| 2 | Icon list | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. Dynamically adjust the icon spacing by listening for breakpoint changes. |
| 3 | Popular videos | Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component to implement these features. Use the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) attribute to dynamically adjust the number of columns displayed at different breakpoints. With the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute, the adaptive scaling of video preview images at different breakpoints is implemented. |
| 4 | New video release |  |
| 5 | Daily top videos | Use the grid system of the responsive layout to implement these features. Use the orientation layout to implement adaptive switching between the top-bottom layout and the left-right layout at different breakpoints. With the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute, the adaptive scaling of video preview images at different breakpoints is implemented. |
| 6 | Previous videos |  |

In actual development, areas 1–6 are parallel in the recommendation page. Therefore, the corresponding development sequence is areas 1–6. To further improve user experience, the recommendation page implements [immersive design of the community tab](#li12646116102317) and [innovative layout of banners](#li1330641852313). The following figure shows the effect.

- Immersive design of the community tab
  | Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg, xl |
  | --- | --- | --- | --- | --- |
  | Recommendation page - Community tab page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/nBuWt7fDSs6FICMv-2kHbA/en-us_image_0000002824004879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=70BFED1516CEAB652D0B581EBE4B31F80F5F3882D2F441BFCA2648F148001DFE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/Aphav3tDRnC2cMBZlgl_9w/en-us_image_0000002795404884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8FBB2ECF5D35D9F904F6250354ADA28EEE7EE206B7F2EAC5852499FBCF9D80D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/Mk6DiE4oRC6Qxp8cJ4A_fA/en-us_image_0000002823964875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=61569E6B0FEE1E2F318CF7F641E60BA5AF47F034C52EA56533533DA7631CCA59) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/UJgKLF2BTYG4uzW_UO1yYQ/en-us_image_0000002823964849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BD2AF318AE4DBE76A4B4027804A5457AE628D41B988DCA7721FF3D1C3E4D5C0) |
- Innovative layout of banners
  | Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg, xl |
  | --- | --- | --- | --- | --- |
  | Recommendation page - Video tab page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/I-1Evwf4SHiv5UdlGHaoGQ/en-us_image_0000002795564828.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E76A1AC532448448FFF0BFCF9BF6E9408886F3AB5AA3F8B32ADABCAE7084BB9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/0vUAQbzgSRWeXuOjzsclUQ/en-us_image_0000002824004875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BB51926C8ED52BA343B34F4970FA884814EA7165619B05AF7FEBF1054F5634A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/LwBZNp-BSZaAwotsfHX31w/en-us_image_0000002795404902.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D385B4CB64899BA6CE18DC1D5AF94436B63F7E24FD40EC5220B0509F9C9C705) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/9NLTBtPMSFGw0H0mAvNIMQ/en-us_image_0000002795564854.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=38DC466A6BD7AE7BDB6F21973596702E116BF19FFE5D4DD7E675AD649C40F98E) |

**Interactive development**

To improve user browsing experience on the recommendation page of a long video app, interactive development needs to be performed based on potential user scenarios. During browsing, users usually need to quickly preview video content and dynamically adjust the number of popular videos. Therefore, in addition to basic operation adaptation for [multi-device interaction](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction) development, two additional interaction functions are implemented: [press and hold for preview in the popular video area](#li202846476502) and [scaling control in the popular video area](#li16567125118).

- Press and hold for preview in the popular video area
  The mobile video app adapts to phones and tablets, and supports input devices such as touchscreens, styluses, and mice.
  The press and hold for preview operation of the preceding input devices is implemented in the [LongPressGesture()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture) callback of the first image in the popular video area. The interaction is completed by displaying a custom dialog (using [CustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box)) to play the video. The following figures show the effect.
  | Horizontal/Vertical Breakpoint | sm/lg | md | lg, xl |
  | --- | --- | --- | --- |
  | Recommended page – Press and hold for popular video preview | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/yGRE-iQqQxO-pRt8fZqywA/en-us_image_0000002795564818.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AF9BC81256A4A2AD76A527067830752068762E2684D36294AC447F502382119) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/iUSZeaduR5OWvbQZFx_szQ/en-us_image_0000002795564836.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=584AEE32603161A32B834B6CEE0C6208FF90903F18A72AFB7E224CC91B5A03A9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/ITLCAIo3Ryy0NKoPcsXTVA/en-us_image_0000002795404918.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B13A6F029161633B3725EA1ED2873D3CE7C738968AE47458A29DFA080A1B005) |
- Scaling control in the popular video area
  The mobile long video app adapts to phones and tablets, and supports input devices such as touchscreens, mice, and keyboards. The scaling control can be triggered by a two-finger operation on the touchscreen or by pressing the **Ctrl** key on the keyboard and scrolling the mouse wheel.
  The scaling operations of the preceding input devices are implemented in the [PinchGesture()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pinchgesture) callback of the popular video area. The layout effect is dynamically adjusted by modifying the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) attribute of the grid layout. The following figures show the effect.
  | Horizontal Breakpoint | md | lg, xl |
  | --- | --- | --- |
  | Recommended page – Scaling control in the popular video area | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Wq3Q4byISCe6Wf7jkBrsHA/en-us_image_0000002795564856.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E492DF5EFBDB5B404E7DD10CB1B7F43C59465526DB916014A260C1EEC1D759E1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Y8ByPMzWSMutaOKJQMMscQ/en-us_image_0000002824004881.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=39C4CE7D706A3B2D562A072D6CD69B3E963292CB4625A89EB242B17195BA02AE) |

#### Search Page

The search page responds to user input and displays search suggestions and results. Based on the functional design, the content on the app search page is divided into five areas, as shown in the following figures.

| Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg, xl |
| --- | --- | --- | --- | --- |
| Search page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/WU_LFTv5SUSw5eR6w9-Jig/en-us_image_0000002824004841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=04310310D296CEC0632BDF13081F638FCACDA000B117DB7D7AAF5C54652C4A6E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/UgEAEN_4Q3GVWXISwQJDBA/en-us_image_0000002795404882.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DB191E76AC83495A40B9F410CDF0507722B363147911C04201227B6E107A912) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/6z_yU4rUSL6ScnenrzviCg/en-us_image_0000002823964883.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FB1C11B1E759ACDA3A46EBBA1B9EAEFD3023C8E8B3284F1CFABED5727099B24) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/bVL1r_UMRzqx270smhlVBA/en-us_image_0000002824004863.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7133B4A37D561160DEF808A078E1A7D19C8B172A29C1F7C313BD4815AFF0A883) |
| Search page - Smart tips | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/Pf6cNk6ES2Swtg51xMmYFQ/en-us_image_0000002795564830.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F6F3F342B9232CA850ED4B49E90BA4F2A583C0C959A64201D1339EE00AA65C0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/BJvZfvTtTVuHkoAOcrvLpg/en-us_image_0000002824004851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B26F939B806F4FA10FCFB502DD391746874506BC97E004E3EA8392F7484F09F8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/XPQZ2ih_R8KfvXfhvzWMqg/en-us_image_0000002795404908.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3490575E37F710C22A3F7E0A9B1C0C14929FA41DA21D695471D807155C95DF0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/N4m_7mr-QSev6Knf0cC_nQ/en-us_image_0000002824004843.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=18169FD9E745454E78FB9E4D212C622A854F8565F3165F8202FA6B7F19B3A448) |
| Search page - Search result | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/VwsPZaTOQ9ylycYrcG4V0A/en-us_image_0000002823964893.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FB54B9E6B1B0A9E2305611C0BC048FC8F26B9F99699B1B880E45E7C70D109B7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/1bjxh_g6TD6egDRzdIxVYQ/en-us_image_0000002795404886.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6FF17C3831771EAEC96B9593F40095EBA9E9735AFB3D42608FB9C3B0344034B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/Mm_ZKcKqTbi91Wbn1IaIpA/en-us_image_0000002823964911.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=56FDC9CE8A63823218E0569A967CE46C0A72530EC3D2884BCE134A37347565A6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/JpVPRKmEQj2G_21gXSe1BA/en-us_image_0000002795564860.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9EB51F3F3B901C175EEA6CD2FB0B1F7AD435DF5ACD0095B73D6A1A015EACA1A) |

**UI development**

The search page uses the extension capability of the adaptive layout of one-time development for multi-device deployment and the responsive layout grid system to implement the layout effect at different breakpoints. The following table describes the details and implementation scheme.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Search box | Use the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component to implement this feature. The [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute is used to implement adaptive stretching to ensure that the search box is horizontally stretched across the screen at different breakpoints. |
| 2 | Suggested searches | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. Use the [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9) attribute to control the number of columns: two columns are displayed at the sm and md breakpoints, and three columns are displayed at the lg and xl breakpoints. The [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to stretch the blank area of the title bar. |
| 3 | Most searched | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. Use the [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9) attribute to control the number of columns: one column is displayed at the sm breakpoint, two columns are displayed at the md breakpoint, and three columns are displayed at the lg and xl breakpoints. The spacing between the top tabs is automatically adjusted based on the breakpoint. |
| 4 | Smart tips for "Hua" search | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. Use the [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9) attribute to control the number of columns: one column is displayed at the sm and md breakpoints, and two columns are displayed at the lg and xl breakpoints. |
| 5 | Search results | Use the grid system of the responsive layout to implement this feature. Use the orientation layout to implement switching between the top-bottom layout and the left-right layout. In addition, use the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute to implement adaptive scaling of video preview images. |

In actual development, area 1 is the navigation bar, and areas 2, 3, 4, and 5 are parallel search page content. The development sequence is area 1 and then areas 2–5. To improve user experience on the search page, the page dynamically switches the displayed content based on the user's input in the search box. In this example, the suggested searches and most searched content are displayed by default. When the user enters "Hua", the smart tip list is displayed. When the user enters "Huawei launch event" or selects "Huawei launch event" from the smart tips, the search results are displayed. You can customize the trigger conditions and display styles for suggested searches, most searched content, smart tips, and search results as needed.

#### Video Details Page

The video details page is mainly used for video playback, comment interaction, and display of related information. Based on the functional differences of the page, it is divided into two parts: [commenting-while-viewing page](#li790319142255) and [full-screen playback page](#li3446284253).

- Commenting-while-viewing page

The commenting-while-viewing page is mainly used to display video details and provide users with the comment interaction function. Based on the functional design, the content on the commenting-while-viewing page is divided into five areas, as shown in the following figures.

| Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg, xl |
| --- | --- | --- | --- | --- |
| Video Details Page - Commenting while viewing | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/kiCVrPMKSoK8l2RQ5WTuXA/en-us_image_0000002795564846.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EDAF43DA87B1E48CA01C67B63BF1FB586A0251C5879ACC3073808F97FEE7DF9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/LVgZVffDQrWjxJZ9UevLzg/en-us_image_0000002824004869.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=988CE4973437ACAE1E59FF585B3554F68B35D31A2EA5C606B6143F56D80FA79B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/APpHMiUYS7OTnUA2NKtdnQ/en-us_image_0000002823964865.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5377D59C8B7AB1BED0DBA17DD126CA205470E4C1F1558D3968530A7F8A508E11) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/b00DcxHWT3at4ZL6ml5M8g/en-us_image_0000002823964901.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A128A4021E6B7289895C1D909DABA81C5E54BE14863354BB12EA632D8840178) |

**UI development**

The commenting-while-viewing page uses the extension and scaling capabilities of the adaptive layout of one-time development for multi-device deployment, as well as the display and hiding control of some components at different breakpoints, to implement layout adaptation at multiple breakpoints. The following table describes the details and implementation scheme.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Video playback | Use video playback components such as [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) and [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) to implement this feature. For details about the implementation logic, see [Sample Code](#section18854194463114). |
| 2 | Related list | The [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component is used to stretch the blank area of the title bar. The video list area uses the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component to implement the extension capability and displays the video list horizontally. |
| 3 | All comments | At the sm and md breakpoints, this area is displayed at the bottom. At the lg and xl breakpoints, this area is displayed on the side. With the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute, the adaptive scaling of images in the comment area at different breakpoints is implemented. |
| 4 | Comment | Use the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component to implement this feature. The [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute is used to implement adaptive stretching, ensuring that the input box horizontally occupies the remaining space of the container at different breakpoints. |
| 5 | Video introduction | The icons in the video introduction area are implemented using the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component. The icons are evenly arranged by setting the [justifyContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row#justifycontent8) attribute to **FlexAlign.SpaceBetween**. The episode list and surrounding video area use the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component to implement the extension capability and display related content horizontally. At the sm and md breakpoints, this area is hidden. At the lg and xl breakpoints, this area is displayed. |

In actual development, at the sm and md breakpoints, area 5 is not displayed, and areas 1–4 are displayed below the video. Areas 1–3 and area 4 are parallel content on the commenting-while-viewing page. The development sequence is area 4 and then areas 1–3. At the lg and xl breakpoints, the page is divided into two parts: the sidebar and the main content area. The main content area includes areas 1, 2, and 5, while the sidebar includes areas 3 and 4. These two parts are parallel content on the commenting-while-viewing page. The development sequence is areas 3 and 4, followed by areas 1, 2, and 5.

- Full-screen playback page

The full-screen playback page provides users with an immersive viewing experience and supports the episode selection function. Based on the functional design, the content on the full-screen playback page is divided into three areas, as shown in the following figures.

| Horizontal/Vertical Breakpoint | sm/md | sm/lg | md | lg, xl |
| --- | --- | --- | --- | --- |
| Video details page - Full-screen playback | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/_uACpA2eQuG5JP49msBpdQ/en-us_image_0000002795564804.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=45D8CE9BC0754B7F8B4A07F0C52D6E6A40B4955FFC127B15B9D47CB29B27230D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/Uv_tNBjhR7Krbu9EaISFdg/en-us_image_0000002795404916.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAE65839495164FE0C84C23D6F81104AE6A23978E6E62B4FA555511D809AABE4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/5EfjK4VDT56qolD17n9Rgg/en-us_image_0000002795564814.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4F69CF2156F581D722F1D37C51B51599339342F258F4D1725D6F369F777921B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/kKYrGT2IScG-dP51MPsjqw/en-us_image_0000002823964877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C6A3FA01CD0550987AAE509B63BB8DFE81C131C7597373BA33A1DCA79BBC25A) |
| Video details page - Episode selection | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/9mICFjF_R6Ktz7emhXTgWA/en-us_image_0000002823964873.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FFB7D2FD7C131873F27998A628C46A4E95B331D117FA924D055D4AD691861E3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/8ZootGFYTkqlP3p-SiWqeQ/en-us_image_0000002824004891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E20CEB43CB0058970717887A82A3B19F81984FE30DA74983E6C85E101ADA61B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/dSfjcoiETw2OchvFz4ns6Q/en-us_image_0000002795404854.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=13EDC2F9C593BBA0B41AEAFF6CE16AC559155159C577FD1045B029F5C1247A44) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/m9H7PAlhSXqILyFe8zyZoQ/en-us_image_0000002795564832.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D21A11EC1609D9215916AC7F111D9F63202011997F7354191BF98EEE28F02417) |

**UI development**

The full-screen playback page uses the proportion capability of the adaptive layout of one-time development for multi-device deployment to implement adaptive layout adjustment at different breakpoints. The following table describes the details and implementation scheme.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Full-screen video playback | Use video playback components such as [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) and [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) to implement this feature. For details about the implementation logic, see [Sample Code](#section18854194463114). |
| 2 | Progress bar and toolbar | Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement the progress bar. Use the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute to ensure that the progress bar horizontally occupies the remaining space of the parent component at different breakpoints. |
| 3 | Episode list | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. Use the [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9) attribute to control the number of columns in the episode list to adaptively change at different breakpoints. At different breakpoints, this area is displayed on the side or at the bottom. When the breakpoint changes, the size of this area can be configured in two ways: set to a fixed size, or use the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute to allocate space to area 1 and area 2 based on a fixed proportion. |

In actual development, areas 1 and 2, and area 3 are parallel content on the full-screen playback page. The development sequence is area 1 and 2, and then area 3. For details about window adaptation on the full-screen playback page, see [#EN-US_TOPIC_0000002795403802__li672514218397](#li672514218397). To further improve user experience, the full-screen playback page supports [video playback on foldable devices in semi-folded state](#li4648122318619).

- Video playback on foldable devices in semi-folded state
  1. Triggering condition: When users browse a commenting while viewing page or full-screen playback page on a bi-fold or tri-fold device, the page automatically enters the video playback mode if the device is rotated to the landscape mode and switched to the semi-folded state, providing an immersive video viewing experience.
  2. Page layout: The video image is displayed in the upper half of the screen. The middle of the screen is set as the foldable screen's crease area to be avoided. The progress bar and other operable components are arranged in the lower half of the screen. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/U5loR9-7RXyFlnCEGY2ELQ/en-us_image_0000002824004855.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=10239F91D8EC9D120981BA0D37E8904F21C227CA74BACD52C4A165FC005AB3E0)

For more information on how to develop a page in semi-folded state, see [Semi-Folded State of Foldable Screens](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-folded-hover).

**Interactive development**

The full-screen playback page of a long video app provides users with an immersive video watching experience. Therefore, in addition to basic operation adaptation for [multi-device interaction](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction) development, the interaction development of [video playback control](#li12864112272313) is implemented.

- Video playback control
  The mobile long video app adapts to phones and tablets, and supports input devices such as touchscreens, styluses, mice, and keyboards. Event processing mechanisms need to be adapted based on the interaction modes of the preceding input devices.
  For example, to implement playback/pause control, the [onClick()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick12) event is listened for on the playback/pause component in the video playback area for touchscreens, styluses, and mice to implement playback and pause control. For keyboards, the [onKeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#onkeyevent) event of the space key is listened for to implement playback and pause control. For details about the interaction logic for video playback control, see [Sample Code](#section18854194463114).

#### PC Page

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop long video apps for PCs. In addition, this section describes the interaction development implementation solution for each page in detail.

#### Window Adaptation

- Window mode
  Long video apps support full-screen and freeform window modes on PCs. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). By monitoring window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes, such as the full-screen and freeform window modes modes.
- Immersive window
  According to the UX design specifications, the immersive effect needs to be implemented in both full-screen and freeform window modes. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). In full-screen mode, the immersive effect is implemented by calling [window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9). In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the page content extends to the title bar area, achieving an immersive display effect.

#### Recommendation Page

The recommendation page on the PC has the same functional positioning as that on the mobile device. Based on the functional design, the recommendation page is divided into six areas, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/RgZ0-b-IRdOnaIr6zQTUWw/en-us_image_0000002795404862.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D27C8D3BFCE82D805119A3D9C9732EF5D6080BEBB0A61C82913E507D8FCE9C39)

**UI development**

The recommendation page uses the extension capability and scaling capability of the adaptive layout of one-time development for multi-device deployment, as well as the responsive layout grid system, to implement the layout effect at different breakpoints.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Banner | Same as the implementation solution in [Recommendation Page](#section109591922155720). |
| 2 | Icon list |  |
| 3 | Popular videos |  |
| 4 | New video release |  |
| 5 | Daily top videos |  |
| 6 | Previous videos |  |

In actual development, the development sequence of each area on the PC is the same as that on the mobile [recommendation page](#section109591922155720). In addition, to ensure consistent user experience with the mobile version, the recommendation page on the PC also adapts to the [immersive design of the community tab](#li143831112164610) and [innovative layout of banners](#li638321294617). The following figures show the effect.

- Immersive design of the community tab
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/4bsiuPx8RF24heuIABPihA/en-us_image_0000002824004865.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD4170B1AB69D70B4250EF5135884E46716400C5DCB58299BFB3D7393873910B)
- Innovative layout of banners
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/3o-hVZZWSem1ibmdrVmd0Q/en-us_image_0000002795404870.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=639D948D0E52ED0CC4AA9C4A6D01260F9A8DA175D7FC029A4D790D397F1B8974)

**Interactive development**

To ensure consistent interaction experience between the recommendation page of the long video app on the PC and that on the mobile device, the recommendation page on the PC also implements two interaction functions: press and hold for preview in the popular video area and scaling control in the popular video area.

The long video app of the PC version needs to support input devices such as touchscreens, mice, keyboards, and touchpads. The press and hold and scaling operations reuse the implementation solution of the mobile device. The following figures show the effect.

| Interaction Function | Effect |
| --- | --- |
| Press and hold for preview in the popular video area | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/l0YMprRJTOi6YIvNenGT0w/en-us_image_0000002824004839.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=24A912DAF3A599F7461C1E450ABF3406B3BECE86AED4A1F2A78BB9DF19752381) |
| Scaling control in the popular video area | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/EosddvZQTve7URv622JHIg/en-us_image_0000002824004835.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=42569CA4E04DA0ED4450606E2EF319D5E8F7700970EF163BE95B43467DE48090) |

#### Search Page

The search page on the PC has the same functional positioning as that on the mobile device. Based on the functional design, the search page is divided into five areas, as shown in the following figures.

|  |  |
| --- | --- |
| Search page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/9yRdUreGQvGr77RlnmLOPg/en-us_image_0000002795404876.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1394510D9A76277F4E7EB4FDEC1D067816CDB4255F37723B9B8EE3564B58EE37) |
| Search page - Smart tips | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/KcotFn_UT16-2G2eX-VECQ/en-us_image_0000002795564808.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8462426379F8D8B8B51C25F54E030728AFADD5AB6B84C1DD3327F1390090E8A) |
| Search page - Search result | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/YS8levJmR7OuFCI_0Y9lWw/en-us_image_0000002823964889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B6327C2FB8F324F7E1C9A941CEC8068FB68CA14583CCD67D985F045B2AC5806) |

**UI development**

The search page uses the extension capability of the adaptive layout of one-time development for multi-device deployment and the responsive layout grid system to implement the layout effect at different breakpoints.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Search box | Same as the implementation solution in [Search Page](#section1733591819510). |
| 2 | Suggested searches |  |
| 3 | Most searched |  |
| 4 | Smart tips for "Hua" search |  |
| 5 | Search results |  |

In actual development, the development sequence of each area on the PC is the same as that on the mobile [search page](#section1733591819510).

#### Video Details Page

The video details page on the PC has the same functional positioning as that on the mobile device. It can be divided into two parts: [commenting-while-viewing page](#li9736151011198) and [full-screen playback page](#li19738151011916).

- Commenting-while-viewing page

Based on the functional design, the commenting-while-viewing page is divided into five areas, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/I03TH1j9Rf2q1lPEIrYggg/en-us_image_0000002795564798.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=21F31CB8D450842F319830A0089CE6EAC648EE984DC421F21E19CD1F33FC33F5)

**UI development**

The commenting-while-viewing page uses the extension and scaling capabilities of the adaptive layout of one-time development for multi-device deployment, as well as the display and hiding control of some components at different breakpoints, to implement layout adaptation at multiple breakpoints.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Video playback | Same as the implementation solution in [#EN-US_TOPIC_0000002795403802__li790319142255](#li790319142255). |
| 2 | Related list |  |
| 3 | All comments |  |
| 4 | Comment |  |
| 5 | Video introduction |  |

In actual development, the development sequence of each area on the PC is the same as that on the mobile [commenting-while-viewing page](#li790319142255).

- Full-screen playback page

Based on the functional design, the full-screen playback page is divided into three areas, as shown in the following figures.

|  |  |
| --- | --- |
| Video details page - Full-screen playback | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/HdfMxNfjTxyq-cRU5wT2Hg/en-us_image_0000002824004889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAFD8D877B3FE1594311DBDC7A5C0778962091BAB5CE36345A6B1501506D36F4) |
| Video details page - Episode selection | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/Ty8d52G3TW6aeXryoAzPqw/en-us_image_0000002795564816.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCEA69DC4827BC8488B4893F738B1F914D4D4F76F38AEB40415952DFC748A757) |

**UI development**

The full-screen playback page uses the proportion capability of the adaptive layout of one-time development for multi-device deployment to implement adaptive layout adjustment at different breakpoints.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Full-screen video playback | Same as the implementation solution in [#EN-US_TOPIC_0000002795403802__li3446284253](#li3446284253). |
| 2 | Progress bar and toolbar |  |
| 3 | Episode list |  |

In actual development, the development sequence of each area on the PC is the same as that on the mobile [full-screen playback page](#li3446284253).

**Interactive development**

To ensure consistent interaction experience between the full-screen playback page of the long video app on the PC and that on the mobile device, the full-screen playback page on the PC also implements the [video playback control](#li8739110151918) interaction function.

- Video playback control
  The long video app adapts to PCs and supports input devices such as touchscreens, mice, touchpads, and keyboards. Event processing mechanisms need to be adapted based on the interaction modes of different input devices.
  For example, to implement playback/pause control, for touchscreens, mice, and touchpads, the [onClick()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick12) event is listened for on the playback/pause component in the video playback area to control playback and pause. For keyboards, the [onKeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#onkeyevent) event of the space key is listened for to control playback and pause. For details about the interaction logic for video playback control, see [Sample Code](#section18854194463114).

#### Vision Page

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop long video apps for Visions. In addition, this section describes the interaction development implementation solution for each page in detail.

#### Recommendation Page

The recommendation page on the Vision has the same functional positioning as that on the mobile device. Based on the functional design, the recommendation page is divided into six areas, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/PFWRoROFRRSjpcuNXqWYfA/en-us_image_0000002824004871.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F77A6FD31FAE0DC8C2A7F13BC041CF43A8D27E0041367DCB069FB62D3957D42F)

**UI development**

The following table describes the details and implementation solution of each area on the recommendation page.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Banner | Use the responsive component [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper). Use the [displayCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#displaycount8) attribute to control the display of five elements in the viewport at the same time. When the positions of elements in the viewport change, different layout effects are displayed, improving visual interaction experience. |
| 2 | Top tab | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. Switch the content displayed in the lower area by changing the index. |
| 3 | Popular videos | Same as the implementation solution in [Recommendation Page](#section109591922155720). |
| 4 | New video release |  |
| 5 | Daily top videos | Same as the implementation solution in [Recommendation Page](#section109591922155720). |
| 6 | Previous videos |  |

In actual development, areas 1–6 are parallel in the recommendation page. Therefore, the corresponding development sequence is areas 1–6.

#### Search Page

The search page on the Vision has the same functional positioning as that on the mobile device. Based on the functional design, the search page is divided into five areas, as shown in the following figures.

|  |  |
| --- | --- |
| Search page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/BzUasoGrTKKTZUbz3LRLAg/en-us_image_0000002795564806.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=83662EC543F875306BABC76929175EFF1AA97874E89EB2F18F67649EB290C473) |
| Search page - Search result | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/PxB246z5Rhig5yUrfNok6g/en-us_image_0000002795404910.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5932A8B3E9367508B7D3C3AEA0255F604841DC3540E98E79FF6BC370ABA07840) |

**UI development**

The following table describes the details and implementation solution of the search page.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Search box | Use the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component to implement this feature. Set a fixed width and center the search box horizontally in the window. |
| 2 | Custom keyboard | Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component to implement two custom keyboards for letter input and number input. |
| 3 | Smart tips for search | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. |
| 4 | Search recommendation | The title bar at the top is implemented using the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component or responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), and the video area at the bottom is implemented using the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list). The implementation solution is reused in the same layout area. |
| 5 | Search results |  |

In actual development, areas 1 and 2 are the keyboard input operation areas, and areas 3 to 5 are parallel content on the search page. The development sequence is areas 1 and 2, and then areas 3 to 5. To improve user experience on the search page, the page dynamically switches the displayed content based on the user's input in the search box. In this example, the trending searches and most searched content are displayed by default. When the user enters "H", the search results are displayed. You can customize the trigger conditions and display styles for trending searches, most searched content, and search results as needed.

#### Video Details Page

The video details page on the Vision is mainly used for video playback and display of related information. Based on the functional design, the content on the video details page is divided into six areas, as shown in the following figures.

|  |  |
| --- | --- |
| Video details page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/oUCL0UD_SBG11gZNnvM6tQ/en-us_image_0000002824004895.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDEB5829804AD64ABF7B22D63CD0EBDF7D783D257486416BBC4F7C2D80ADD928) |
| Video details page - Full-screen playback | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/Yu4AR8W0Rw-jZhmOieV-bA/en-us_image_0000002823964907.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5925CA30018D753530EFDB0DC34FB9166714ED3E1903F291182E3DC72C2A3A09) |
| Video details page - Episode selection | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/hXs-t4XCRgCnXR7ZOK-h3Q/en-us_image_0000002823964869.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC7334BDCB00EB5021E13F88E7BAF229571090D2BB0F97463A2ACA48F1DC1373) |

**UI development**

The following table describes the details and implementation solution of the video details page.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Video playback | Use video playback components such as [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) and [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) to implement this feature. For details about the implementation logic, see [Sample Code](#section18854194463114). |
| 2 | Title bar | Implement the title and episode selection areas in the parent component [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row). Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to control the component hierarchy on the video details page, ensuring that the title bar is always displayed at the top of the page. |
| 3 | Video introduction | Use the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component to implement this feature. This area is displayed by default when the video details page is accessed and is hidden when the video is playing. |
| 4 | Episode list | Use the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) to implement this feature. This area is displayed by default when the video details page is accessed and is automatically hidden when the video is playing. It is displayed again when the user selects an episode. |
| 5 | Progress bar | Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement this feature. This area is hidden by default when the video details page is accessed and is automatically displayed when the video is playing. It is hidden again when the user selects an episode. |
| 6 | Video recommendation | The title bar at the top is implemented using the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component, and the video area at the bottom is implemented using the responsive component [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list). This area is displayed by default when the video details page is accessed and is automatically hidden when the video is playing. It is displayed again when the user exits the video playback. |

In actual development, area 1 displays the main video content, areas 2 to 5 display video-related information, and area 6 displays recommended videos. The three areas are parallel display modules on the video details page. The development sequence is area 1, areas 2 to 5, and area 6.

**Interactive development**

To ensure consistent interaction experience between the full-screen playback page of the long video app on the Vision and that on the mobile device, the full-screen playback page on the Vision also implements the [video playback control](#li98341811145013) interaction function.

- Video playback control
  The long video app adapts to the Vision and supports input devices such as the Ultra remote, Hover touch, keyboard, and mouse. Event processing mechanisms need to be adapted based on the interaction modes of different input devices.
  For example, to implement playback/pause control, the [onClick()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick12) event is listened for in the video playback area for the Ultra remote, Hover touch, and mouse to control playback and pause. For the Ultra remote and focus-moving remote control, the [onKeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#onkeyevent) event of the OK button is listened for to control playback and pause. For keyboards, the [onKeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#onkeyevent) event of the space key is listened for to control playback and pause. For details about the interaction logic for video playback control, see [Sample Code](#section18854194463114).

#### Sample Code

- Long Video
