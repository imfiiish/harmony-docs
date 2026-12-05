---
title: "Shopping"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-shopping-price-comparison
fileName: multi-shopping-price-comparison
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:08"
---
# Shopping

#### Overview

This topic uses shopping apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development.

The core of shopping apps is the product browsing and purchase experience, with main features including product recommendation, product search, product details, price comparison, and live shopping. Based on these core features, the home page, product category page, product details page, and live streaming page are used as typical pages for development practice. The development process complies with the differentiation, consistency, flexibility, and compatibility principles, helping you quickly master the capabilities of one-time development for multi-device deployment and develop a shopping app.

Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, architecture design, and page development, helping you develop shopping apps that can be deployed on multiple devices.

- UX Design: describes the interaction logic and common design points of shopping apps, which can be directly referenced and reused by developers of similar shopping apps.
- Project Management: describes how to build a code project of one-time development for multi-device deployment based on a layered architecture, clearly defining the logic of each layer through a clear directory structure, and provides an appropriate project configuration solution for shopping services.
- Mobile Page and PC Page: describe the design principles and specific implementation methods of window adaptation, page development, interactive development, and function development on different device pages by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the UX design of the shopping app, see [E-Commerce Shopping Applications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples5-0000001930419478). The following figure shows the design reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/DhInzdFjTn6nSHPXeT26EA/en-us_image_0000002795405198.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F34F3346BE95EA3DF0C30A65471AD27DF76CAF56C5B1990FBB02B9C7F3FB09E9)

#### Project Management

To improve the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **products** (product customization layer), **features** (basic feature layer), and **common** (common capability layer). Each layer has clear responsibilities, providing developers with a clear, efficient, and scalable design architecture. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project of a layered architecture after learning how to create and configure such project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). You can then adjust the project based on the actual development requirements of the shopping app to ensure that the project architecture aligns with the service scenario.

#### Project Structure

The shopping app uses the recommended layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: The shopping app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs. The UI layout of the PC differs greatly from that of other devices. Therefore, a HAP named pc is created at the products layer as the app entry of the PC. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap named default is created at the products layer as the app entry for these devices.
- features layer: The shopping app mainly consists of four core service modules: recommendation (multishoppingrecommend), product (multishoppingproduct), lives treaming (multishoppinglive), and payment (multishoppingpay). HAR packages are created at the features layer for the four service modules, which can be referenced by the products layer as required. These service modules are independent of each other, facilitating subsequent maintenance and iteration of the project.
- common layer: To implement code reuse and reduce redundancy, a basic capability HAR package (multishoppingbase) is created at the common layer. This package encapsulates basic capabilities shared by multiple modules, such as common constants, media playback tools, and window management tools, enabling upper-layer modules to directly call these capabilities.

The project structure is as follows:

```
├──common                                                        // Directory of common modules (such as HAR and source code)
│  └──multishoppingbase                                          // HAR of the common capability layer (breakpoints, windows, picture-in-picture, tabs, etc.)
│     └──src                                                     // Root directory of the module source code
│        └──main                                                 // Main source code set
│           └──ets                                               // Source code of ArkTS services and common capabilities
│              ├──constants                                      // Common constants such as breakpoints
│              ├──model                                          // Data models such as the home page, category, and tab
│              ├──utils                                          // Tools such as windows, picture-in-picture, player, and logs)
│              ├──view                                           // Common UI components (such as top and bottom tabs)
│              └──viewmodel                                      // Common status (such as tabs and headers)
├──features                                                     // Basic feature layer
│  ├──multishoppingrecommend                                    // Home page recommendation and category display
│  │  └──src
│  │     └──main
│  │        └──ets
│  │           ├──components                                     // Home page/Category UI components
│  │           ├──model                                          // Recommendation, discount, and banner data
│  │           └──viewmodel                                      // Corresponding page status
│  ├──multishoppingproduct                                      // Product details and list
│  │  └──src
│  │     └──main
│  │        └──ets
│  │           ├──components                                     // UIs such as product details, carousel, and comments
│  │           ├──model                                          // Product and category data
│  │           └──viewmodel                                      // Status of each block on the product details page
│  ├──multishoppinglive                                         // Live streaming
│  │  └──src
│  │     └──main
│  │        └──ets
│  │           ├──components                                     // Live streaming images, comments, product list, etc.
│  │           ├──model                                          // Live streaming comments and product data
│  │           └──viewmodel                                      // Lives streaming header
│  └──multishoppingpay                                          // Shopping bag and payment
│     └──src
│        └──main
│           └──ets
│              ├──components                                     // UIs such as the shopping bag and half-screen payment
│              ├──model                                          // Shopping bag and payment data
│              └──viewmodel                                      // Shopping bag/Payment UI status
└──products                                                     // Product customization layer
   ├──default                                                   // Default product (phone/foldable/tablet)
   │  └──src
   │     └──main
   │        └──ets
   │           ├──constants                                      // Default product constants and route names
   │           ├──defaultability                                 // Default entry ability
   │           ├──defaultbackupability                           // Backup extension ability
   │           ├──pages                                          // Pages (home page, category page, product details page, live streaming page, etc.)
   │           └──shopsecondability                              // Entry ability of the split-screen secondary window
   └──pc                                                        // PC product
      └──src
         └──main
            └──ets
               ├──pages                                          // PC page
               ├──pcability                                       // PC entry ability
               ├──pcbackupability                                 // PC backup extension
               └──shopsecondability                                // Entry ability of the split-screen secondary window on the PC
```

#### Mobile Page

This section describes how to use layout capabilities to adapt a set of pages in the shopping app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets. In addition, this section describes the window adaptation solutions for the preceding devices, as well as the interaction and function development of each page.

#### Window Adaptation

- Window mode
  The shopping app adapts to devices that support full-screen, split-screen, floating window, and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system. The app listens for window size changes and uses [@Env](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-env-system-property) to listen for breakpoint changes, automatically adapting the layout in full-screen, split-screen, floating window, and freeform window modes.
- Window orientation
  Set the **orientation** attribute to **follow_desktop** under [abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) in the **module.json5** file of the HAP. For details, see [Window Rotation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-rotation).
- Immersive window
  According to the UX design specifications, the immersive effect needs to be implemented in multiple window modes. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You can implement immersive windows in full-screen, split-screen, and floating window modes using [window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) and dynamically avoid the safe area to ensure a complete display effect. In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the page content extends to the title bar area, achieving an immersive display effect.

#### Home Page

The home page usually provides various page redirection entries (including entry icons and product widgets), allowing you to browse and select products. Based on the UX design diagrams for the home page on different devices, you can design the page as follows.

- Divide the home page into six areas, as shown in the following figures.
  |  | sm | md | lg |
  | --- | --- | --- | --- |
  | Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/N_2mJy4kS3-ocTCjX3vZzg/en-us_image_0000002824005169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D30DC28ECF9C8062B8CD561802B34429A13C6686C285D2B17E43EC6D46118C7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/KAQr4iYHSFyvArZq6wAGrQ/en-us_image_0000002795405186.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A7FE737FBAE32E856A6E71CC50B5169B0A5024D841909245F37AE14DC8855BF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/1Ft4WdcET4-xe6frXW6VRw/en-us_image_0000002823965173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F3D926449F4DD6B2ECEE6CCACE227C1EACBE2B56C4FBF21C8F42344B8AF3515) |

**UI development**

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Bottom/Side tab | Use the [HdsTabs()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component to implement this feature. |
| 2 | Top tab and search box | Use the [grid layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-grid-layout) to listen for breakpoint changes to implement the line-breaking display, use the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component to implement the extension capability, and use the **layoutWeight** component to implement the stretching capability. |
| 3 | Product category icon | Use the **List** component to implement the extension capability. Ad the parent container resizes, the number of icons displayed on the page changes accordingly. |
| 4 | Product widget | Use the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component to implement this feature, specify the **displayCount** attribute to implement the proportion capability, and set the **aspectRatio** attribute to implement the scaling capability. |
| 5 | Benefits zone | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement this feature, and set the **justifyContent** attribute to **FlexAlign.SpaceBetween** to implement the equal space distribution capability. |
| 6 | Featured recommendation | Use the responsive grid layout, and set the [aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio) attribute to implement the scaling capability. |

#### Product Category Page

The product category page is used to quickly search for target products. Based on the UX design diagrams for the news details page on different devices, you can design the page as follows:

- Divide the product category page into four areas, as shown in the following figures.
  |  | sm | md | lg |
  | --- | --- | --- | --- |
  | Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/3-9mnQwUSiKeaGDxgSE4GA/en-us_image_0000002824005175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B43B873D70499E42AA056E8251AD04283D4F61E1A2BB9E84251C35FF0270E31) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/vCNFaGUvSHGUs7jYc_Ndng/en-us_image_0000002823965193.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=35FEC5A590D4DAAC5EC5001483AF8BA7D71836753F01FB329A0F6E1ABCE418E3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/bZ6sRWGeRWawkm9txxQRhw/en-us_image_0000002795565142.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=68D2FE26082A29001E415F7610844B2B1A84865B57EFBFDE3641269926672799) |

UI development

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Search box on the top | The line width is fully occupied at the sm breakpoint, and **justifyContent** is set to **End** at md, lg, and xl breakpoints. |
| 2 | Side navigation | Use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component to implement this feature, set the **mode** attribute to **Split**, and use **navBarWidthRange** to restrict the fixed navigation bar width at different breakpoints. |
| 3 | Ad widget | Use the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component to implement this feature, set **displayCount** to 1, 2, and 3 at different horizontal breakpoints to specify the number of widgets to be displayed, and set **nextMargin** at the md breakpoint to specify the margin of the next widget, implementing the proportion capability of the adaptive layout. |
| 4 | Small product image | Use the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component and [grid](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545) layout to display a fixed number of product images in each row. |

#### Product Details Page

The product details page displays the large product images and details. Based on the UX design diagrams for the product details page on different devices, you can design the page as follows.

- Divide the product details page into four areas, as shown in the following figures.
  |  | sm | md | lg |
  | --- | --- | --- | --- |
  | Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/QPNqo1W8SdOYoD7ho_NxKw/en-us_image_0000002823965163.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=19C0589B4D11330A0381B83C861316D90250DC3EF678670A7E1026089756A223) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/RPu6MJztSni5nOfRi33Kbw/en-us_image_0000002795405194.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B59BC64019ED6A4DFEA9C809C54F5D4B313C41B8C491BFED9533790F84172B17) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/pCyTyKY_QB--IVGAw3r8XA/en-us_image_0000002824005179.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C982849437F9F9534C8C6F3C0085551EBBA2F8074899DB468EE73F1DA4FE4E32) |

The following table describes the four basic areas on the product details page and their implementation solutions.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Large product image | Use the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component to implement this feature, specify the **displayCount** attribute to implement the extension capability, and set the **aspectRatio** attribute to implement the scaling capability. |
| 2 | Product details | The large product image area and product details area are arranged vertically using the **Column** component at the sm and md breakpoints, and horizontally using the **Row** component at the lg and xl breakpoints. |
| 3 | Buy toolbar | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to implement this feature. The remaining space is proportionally allocated to the **Add to bag** and **Buy** buttons. The **layoutWeight** attribute is used to implement the adaptive layout proportion capability. |
| 4 | PiP mode for live streaming | Use [PiPWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pipwindow) to implement the PiP feature, allowing users to start and stop the live streaming in a small window and control video playback. |

On foldables, the product details page offers a split-screen feature, allowing users to view the detailed parameters of two products side by side for easy price comparison. You can create a **UIAbility** and set the window to be displayed in split-screen mode. The width of the left and right screens is 1:1 after screen splitting. The following figure shows the effect on a bi-fold phone.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/L1eSH43ERWi1j1bUv0YURQ/en-us_image_0000002824005171.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6C43D1A9AC959C187BEDB4434F2DD9985E35034A2AE7B3C975A791A100064AF)

#### Product Payment Page

The product payment page uses a shallow window to display product payment information. Based on the UX design of the payment page on different devices, the display effect is shown as below.

|  | sm | md | lg |
| --- | --- | --- | --- |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/HF3XgzYbRli1pWZUiCqIsA/en-us_image_0000002824005159.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=32276AAE40D634D2B82EEBF0624FC0E0106B95D60833B408BE6A4BCD6C54D8EF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/v6rKRI4rQdmiHylVVJGygA/en-us_image_0000002795565132.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=440A6CCD03B13971FA70375BD4DA6A334911056188BAE032B98B66756B6C058C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/KuZdbdVXQg6l7QlMb_bLWA/en-us_image_0000002824005167.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6CD6ACD557F4459302BF015725D69D8BB2D88EBA81D6CF5B66E667B73274FD5) |

The shallow window on the product payment page uses the [sheet transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition) to bind a sheet page to the purchase button. By setting **SheetOptions**, the pop-up window is displayed at the bottom of the screen at the sm breakpoint and in the center of the screen at the md or lg breakpoint.

#### Live Streaming Room Page

The live streaming images and recommended product information should be responsively adapted to the screen sizes of different devices. Based on the UX design diagrams for the live streaming room page on different devices, you are advised to design the page as follows.

|  | sm | md | lg |
| --- | --- | --- | --- |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/f4l_5quMTY6nHe44dIkkZA/en-us_image_0000002795405180.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DF08F548FE6316ADDD2D02D5F74DFE2AA32D9B6C80D5911B83748B4F820B49F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/G_NB2sYqSAWI4I_Odc7KbQ/en-us_image_0000002823965167.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DBC1731211C4CF9CF0E4482792B88AFAAA2C24121F4F2AF82F9E344B1F6006C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/z_3Z-_5RQauqYQdPbVWWHw/en-us_image_0000002823965165.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ADD0D73B6E6E4B004594A2291D60F41E459AF7EB5B6C1DF64F5D403EF08535F) |

The following table describes the three basic areas on the live streaming room page and their implementation solutions.

| No. | Description | Implementation |
| --- | --- | --- |
| 1 | Live streaming content | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component controls the display levels of its child components. At the sm breakpoint, the **aspectRatio** attribute controls the proportional zoom-in of a livestreaming image to implement adaptive scaling. At md and lg breakpoints, the size is fixed, which is the same as that of the [large product image on the product details page](#section112893356386). |
| 2 | Live bullet screen and recommended products | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) and [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) components to implement this feature. At the sm and md breakpoints, the layout is in a top-down structure, with two lists displayed below. At the lg breakpoint, the layout is in a left-right structure, with the lists displayed on both sides and aligned at the bottom. |
| 3 | Publishing bullet comments | Use the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component to implement this feature. Set **layoutWeight** to implement the stretching capability of the adaptive layout, which is the same as that of the [tab and search box on the top of the home page](#section1976644133811). |

#### Live Streaming Room Page - Side Panel

While watching a live stream, you may need to multitask by browsing product information simultaneously with the product introduction. To facilitate this, you can utilize the auxiliary side panel to access product details, product showcase, and payment pages seamlessly. The following figures show the UX design of the live streaming side panel page on different devices.

|  | sm | md | lg |
| --- | --- | --- | --- |
| Side panel - Product showcase page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/Wh5a2FDxSj-KY4kk0PDEEg/en-us_image_0000002823965191.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E288ECA389C599948876846B1BC6643135A10C6108C6782E89FB0D17E88DA70) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/svVPqgBvSGOnXMYVb5wOzQ/en-us_image_0000002795405192.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA4786A4AE8C85C7E8CB51A59CC393703B8ACDECE3BD7C027ADE2CD4E3ED8090) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/7NErID_oTUiOIBC7v8xDwA/en-us_image_0000002823965177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAD85BB2AB28D25B617329D8CF9680156DE8059AC951606176BFECF50423AE8F) |
| Side panel - Payment page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/83T160pIQhiReztPGxrDkQ/en-us_image_0000002824005155.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F136ECEEE2628BE23F29FC5C546FCA4B61C39822B3181B073EAE89B51CA1E7EF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/rGFFPCXOTlqrWsLjn0V_EQ/en-us_image_0000002795405200.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAACDD750CAEF677F5F3183D761C1D201987EC84442F64B3F915CE26065C1A4A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/ad0wvwVSQTCTpnIKPPjVsw/en-us_image_0000002824005173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=16E56F82E8A628A44EE3A1E4BF719B3B2E5E36F2EC8C829997EBC35ECFEEBEA3) |

- On the product details page of the side panel, the sheet is displayed at the sm breakpoint. At the md and lg breakpoints, the Row component is used to display the content in a left-right layout. The layoutWeight attribute is set to implement the proportion capability of the adaptive layout. At the md breakpoint, the product details area and side panel share equal width, while at the lg breakpoint, they occupy a 5:3 proportion, with the product details area taking up more space.
- On the product showcase page and payment page of the side panel, sheet transition is used to bind the component to the sheet at the sm breakpoint, which is the same as that of the product payment page. Row component is used to display a left-right layout at the md and lg breakpoints, and the layoutWeight attribute is set to implement the proportion capability of the adaptive layout.

#### PC Page

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop PC apps for PCs. In addition, this section describes the interaction development implementation solution for each page in detail. Compared with mobile app development, PC app development has the following differences:

- On PCs, Navigation is used instead of Tabs for navigation.
- On PCs, the immersive freeform window mode needs to be adapted.

#### Window Adaptation

- Window mode
  Long video apps support full-screen and freeform window modes on PCs. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). By monitoring window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes, such as the full-screen and freeform window modes modes.
- Immersive window
  According to the UX design specifications, the immersive effect needs to be implemented in both full-screen and freeform window modes. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). In full-screen mode, the immersive effect is implemented by calling [window.setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9). In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the page content extends to the title bar area, achieving an immersive display effect.

#### Home Page

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/fNZf_TxhQJ-7C0Rw0Tb3_w/en-us_image_0000002824005163.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4A07A89D4290951F3D66E2C5B3CA493A75D5471935A70D442BA8497D3A42545)

[Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) is used to replace [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) for navigation. The code at the **feature** layer is reused. The layout of the freeform window is adapted by reusing breakpoints, ensuring a good layout effect at any time.

#### Sample Code

[Shopping Price Comparison](https://gitcode.com/HarmonyOS_Samples/MultiShoppingPriceComparison)
