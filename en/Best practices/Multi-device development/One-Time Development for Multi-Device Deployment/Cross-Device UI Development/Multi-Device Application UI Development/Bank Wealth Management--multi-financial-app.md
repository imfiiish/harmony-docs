---
title: "Bank Wealth Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-financial-app
fileName: multi-financial-app
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Application UI Development"
updated: "2026-11-23 13:51:28"
---
# Bank Wealth Management

#### Overview

This topic uses bank wealth management apps as a typical example to detail how the feature of one-time development for multi-device deployment is applied in actual development. When used on large-screen devices, bank wealth management apps need to ensure that users can use them to smoothly handle financial services, as well as improve the interaction efficiency on the large screens. A bank wealth management app that can be deployed on multiple devices focuses on the home page, account overview, wealth management details, and purchase process, covering the core link from asset browsing, product viewing, to purchase confirmation.

Currently, this app is compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs.

Before reading this topic, you are advised to learn the [ArkUI framework](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview) and the capabilities of [one-time development for multi-device deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

The following practices will focus on these product forms and provide examples from the perspectives of UX design, project management, and page development, helping you develop wealth management apps that can be deployed on multiple devices.

- UX Design: describes the interaction logic and common design points of wealth management apps. You can directly refer to the design points of similar apps.
- Project Management: describes the configurations required for a project of one-time development for multi-device deployment and recommends a clearly three-layer architecture.
- Mobile Pages and PC Pages: describe the design principles and implementation methods of window adaptation and page development by following the actual app development process, with pages as the basic unit.

#### UX Design

For details about the UX design, see the multi-device responsive design guide for [bank wealth management](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples6-0000001793536905). See the following figure for reference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/_tJZfdZvQy6AuX0_3BSmCg/en-us_image_0000002824005521.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFFFF991A5AC351DA5933B0963AC56BC5D5CF23260A34BABF2E57D960C53F8A1)

#### Project Management

To ensure the reusability and maintainability of the project to implement one-time development for multi-device deployment, it is recommended that developers use a layered architecture to organize code projects. The architecture consists of three layers: **products** (product customization layer), **features** (basic feature layer), and **common** (common capability layer). Each layer has clear responsibilities and independent functions, providing developers with a clear, efficient, and scalable design solution. For details about the layered architecture design, see [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Project Creation

You are advised to create a template project after learning how to create and configure a layered architecture project by referring to [Cross-Device Project Deployment and Release](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-ide). Modify the project based on the development requirements of the bank wealth management app to ensure that the project architecture meets the actual service requirements.

#### Project Structure

The bank wealth management app uses the recommended layered architecture, organizing the code project into three layers: **products**, **features**, and **common**. The design of each layer is as follows:

- products layer: The bank wealth management app needs to be compatible with the following devices: bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, tablets, and PCs. The UI layout of PCs differs greatly from that of other devices. Therefore, a hap package named pc needs to be created separately as the app entry for PCs. The UI layouts of bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets are similar. Some differences can be adapted through the adaptive layout and responsive layout of one-time development for multi-device deployment. Therefore, a hap package named default is created as the app entry for these devices.
- features layer: contains the four core service modules of account, investment, wealth, and recommend. A HAR package is created for each module, which can be referenced by the products layer as required. The modules are independent of each other, facilitating subsequent maintenance and iteration.
- common layer: stores basic capabilities such as common constants, the log utility class, and window management utility in a centralized manner to implement code reuse and reduce redundancy. These capabilities can be uniformly called by other modules.

The project structure is as follows:

```
├──commons/financialbase                                 
│  └──src/main
│     ├──ets
│     │  ├──constants                         // Common constants
│     │  └──utils                             // Encapsulate utilities and window capabilities.
│     └──resources                            // Public resources
├──features                                   
│  ├──account                                 // Account module
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──components                     // Account module components
│  │     │  ├──constants                      // Account module constants
│  │     │  ├──model                          // Data model of the account module
│  │     │  └──viewmodel                      // View model of the account module
│  │     └──resources                         // Account module resources
│  ├──investment                              // Investment module
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──components                     // Purchase module components
│  │     │  ├──model                          // Data model of the purchase module
│  │     │  └──viewmodel                      // View model of the investment module
│  │     └──resources                         // Investment module resources
│  ├──wealth                                  // Wealth management module
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──components                     // Product and selling point display components
│  │     │  ├──model                          // Data model of the product module
│  │     │  └──viewmodel                      // View model of the product module
│  │     └──resources                         // Product module resources
│  └──recommend                               // Recommended content
│     └──src/main
│        ├──ets
│        │  ├──components                     // Recommendation module components
│        │  ├──model                          // Data model of the recommendation module
│        │  └──viewmodel                      // View model of the recommendation module
│        └──resources                         // Recommendation module resources
└──products                                    
   ├──default                                 // Mobile phone/Tablet
   │  └──src/main
   │     ├──ets
   │     │  ├──entryability                   // Entry ability
   │     │  ├──model                          // Data model
   │     │  ├──pages                          // Pages
   │     │  ├──view                           // Components
   │     │  └──viewmodel                      // View model
   │     └──resources                         // Resource file
   └──pc                                      // PC
      └──src/main
         │  ├──model                          // Data structure
         │  ├──pages                          // Pages
         │  ├──pcbackupability                // Data backup and restoration extension ability
         │  ├──view                           // Components
         │  └──viewmodel                      // View model
         └──resources                         // Resource file
```

#### Mobile Pages

This section describes how to use layout capabilities to adapt a set of pages in the bank wealth management app across different devices, such as bar-type phones, bi-fold devices (Mate X series), tri-fold devices, widescreen foldable devices, and tablets. It also describes the window adaptation solutions for these devices.

#### Window Adaptation

- Window Mode
  Adapted devices support full-screen, split-screen, floating window, and freeform window modes. For details, see [Window Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-mode). The split-screen and floating window modes can be easily accessed through the system. By listening for window size changes, the app [refreshes the UI based on the breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617) to automatically apply layouts suitable for distinct window modes.
- Window Orientation
  In the [model.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file), set the **orientation** field to **follow_desktop** (following the orientation of the home screen.). For details, see [Configuring a Rotation Policy for an App](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction#section714419371037).
- Immersive Window
  You can implement the immersive windows in different modes (full-screen, split-screen, floating window, and freeform window modes) based on the UX design. For details, see [Immersive Window](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive). You are advised to use the component-level immersive solution (component-based page immersion) to [implement the immersive effect](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section180431120426) and dynamically avoid the safe area to ensure the immersive display effect. In freeform window mode, the title bar is hidden by calling [window.setWindowDecorVisible(false)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11), and only the three buttons in the upper right corner are retained. In this way, the app page extends to the title bar area, achieving an immersive display effect.

#### Home Page

The home page of the wealth management app mainly displays the service entry, message bulletin, widget content, and wealth recommendation in an aggregated manner. According to the function design, the app home page is divided into six areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg, xl |
| --- | --- | --- | --- |
| Home page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/Rknlm_s-RwqCL7y9tdSbZA/en-us_image_0000002823965519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0D3B866E3FD501C6EE27893A2492F36849871EEE6BF7ABA2E04FD4CC9676986) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/suoMuMjwSX2jw2wvT6amqg/en-us_image_0000002824005519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2865ACD542DEF027CED513FFC0E655CE0B150CBE5E8514F550C7958BD9465BCD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/exsZQ1afTsaMscb_vokT9A/en-us_image_0000002795565484.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=30A672199EDC07B68AD81FE703B0DE8640FE583C7E593B65BBB5BFA071559DBB) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Bottom tabs | Use [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) to implement bottom tabss. Use the [barfloatingstyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute to set the floating style for tabs, and make sure that tabs on the bottom can be easily reached on mobile devices. |
| 2 | Top bar | Display the city, search box, and common operations. Use the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute of the component to implement the adaptive stretching effect of the city on the left at different breakpoints. On small screens, the search function is collapsed into a search icon. On medium and large screens, the search function is expanded into a search box, and the left and right padding changes with the breakpoint. |
| 3 | Main service shortcut area | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component for horizontal layout and dynamically adjust the left and right padding by monitoring the changes of different breakpoints. At sm and md breakpoints, icons and text are arranged vertically. At the lg and xl breakpoints, they are arranged horizontally. |
| 4 | Service grid area | Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component to implement this area. Use the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) attribute to dynamically adjust the number of columns displayed at different breakpoints. |
| 5 | Message widget, bank card information, and personal pension | Use the responsive grid system ([GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) and [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol)) to implement these features. Implement the responsive layout by monitoring breakpoint changes. At the sm horizontal breakpoint, the three widgets are stacked vertically. At the md breakpoint, the message widget occupies a single row, and the bank card information and personal pension widgets are displayed side by side. At breakpoints above lg, the three widgets are evenly distributed in the same row. |
| 6 | Featured fortune | Use the responsive grid system ([GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) and [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol)) to implement this feature. When the breakpoint changes, adjust the number of lists and the extended content on the right accordingly to ensure balanced information density on different devices. |

#### Account Overview

The account overview page displays the user's total assets, yesterday income, and different asset modules such as the demand deposit, investment, and liability modules. According to the function design, the account overview page is divided into six areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg, xl |
| --- | --- | --- | --- |
| Account overview | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/Hw6IGHmuQ5mVRJ8YdTXp3Q/en-us_image_0000002795405538.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=675F42FF3A0AAD649983F568A8B5B9026AF53A5AA39F5C5806344E53B3C8EEE8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/EJqtTBIaQ1-SnEc5s9ltMg/en-us_image_0000002795405530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=22F5488224645A3D6441BFCCFA129F3B9E141C6D908FE4CBFD89F9A19F57A5D5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/mVp3b4SOTo2ZxNK4XZc9hQ/en-us_image_0000002823965527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE5BC3D56E83354533237D1712859AABB96197E1D7589440F1211725FCAB2854) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar | Use the [titleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination#titlebar) attribute of the [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) component to set the immersive style and dynamic blur style for the title bar. |
| 2 | Overview panel | A two-column layout is implemented using the responsive grid system ([GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) and [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol)). Use the **columns** attribute to define the number of grid columns at different breakpoints. For details, see the [description of the GridRowOptions object](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions). Use the [span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#span) attribute to control the proportion of each area at different breakpoints. |
| 3 | Product recommendation (personal pension) | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component for horizontal layout and dynamically adjust the left and right padding by monitoring the changes of different breakpoints. |
| 4 | Demand deposits | sm breakpoint: Use the [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) component for vertical stacking.md breakpoint: Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component for horizontal arrangement and add a vertical divider in the middle.lg and larger breakpoints: Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to arrange three widgets horizontally. Use the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute to evenly distribute the width of each widget. |
| 5 | Investment (wealth management widget and fund widget) | Use the responsive grid system ([GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) and [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol)) to implement these features. Implement the responsive layout by monitoring breakpoint changes.sm breakpoint: Each widget occupies the entire row.md and larger breakpoints: Two widgets are displayed side by side. |
| 6 | Liabilities | sm breakpoint: The widgets are stacked vertically, including the remaining amount due, unpaid bills, and available credit.md breakpoint: Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component for horizontal layout. The remaining amount due and unpaid bills are displayed as one group, and the available credit is displayed as another group. A vertical divider is added in the middle.lg and larger breakpoints: Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component for horizontal layout. The available credit and remaining amount due are displayed side by side, with a vertical divider in the middle, creating a more diverse layout. |

#### Wealth Management Details Page

The wealth management details page displays key information, transaction timeline, and product highlights of a wealth management product, and provides the **Follow**/**Buy** entry at the bottom. According to the function design, the app home page is divided into five areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg, xl |
| --- | --- | --- | --- |
| Wealth Management Details Page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/ToDMu45kSLixRzK5zqcKvQ/en-us_image_0000002795405542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A35C3F126C0F1DEFBF58F85CAF669190F35F37D1ED625898F1D79EBB8B03F17E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/Vvavk7Z5TmGYWv0d2eCdTA/en-us_image_0000002824005507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F3B7E05832217053280F14B10BFBD51A0D37F0472A720648C245DBFC54C9CCE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/m28wvrtvRnGb00nx3qiqRg/en-us_image_0000002823965517.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0A3273FC2D2142079D1CE08CE1BBA129DE1E40B14FF4B0381E5ABFFC9A3C357) |

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar | Implement the back button and title text in the parent component [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row). Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to control the component hierarchy on the wealth management details page, ensuring that the title bar is always displayed at the top of the page. |
| 2 | Product information widget | Use the [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex) layout and conditional rendering. Dynamically adjust the inner padding by monitoring breakpoint changes. sm breakpoint: Product metadata (product code, sales type, and company name) is arranged vertically.md and larger breakpoints: Use horizontal arrangement and add a divider in the middle. |
| 3 | Timeline widget | Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) container to define a four-column grid with a fixed ratio. Dynamically adjust the inner padding by monitoring breakpoint changes. Use the [constraintSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-securitycomponent-attributes#constraintsize11) attribute to limit the maximum width of the widget to avoid excessive stretching on the large screen. |
| 4 | Product Highlights | Use the responsive grid system ([GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) and [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol)) to implement these features. Implement the responsive layout by monitoring breakpoint changes. sm breakpoint: Each widget occupies the entire row.md and larger breakpoints: Two widgets are displayed side by side. |
| 5 | Bottom operation bar | Implement the **Follow** and **Buy** buttons in the parent component [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row). Use the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute to control the layout weight at different breakpoints. Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to control the component hierarchy on the wealth management details page, ensuring that the bottom operation bar is always displayed at the bottom of the page. |

#### Purchase page

The purchase page is used to confirm the purchase of a wealth management product. The user can confirm the amount, select a payment method, and check the product information on this page. According to the function design, the app home page is divided into six areas, as shown in the following table.

| Horizontal Breakpoint | sm | md | lg, xl |
| --- | --- | --- | --- |
| Purchase page | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/-Gvar3qaRumDnJSy2rcCyw/en-us_image_0000002824005515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8648E0D6213F25ECF364164D56C1F3F612F4461864057188FE2DDDB81CFEC6D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/tFdNmMYqSaSbH90s3BUk9g/en-us_image_0000002823965531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3871986A4373236E3747ED01980A22A6E0931D9A6ED47980F5F226C2C036DD08) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/ZkzK9UQYRpOoMRN0wsQ0rQ/en-us_image_0000002795405534.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE508C548653C4B17BEC1B123B8FC1E352E3EBB63C7CE4781767AAD05EB1F490) |

**UI Development**

At the sm breakpoint, use [bindsheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) to bind the sheet page to the component. At md and larger breakpoints, use [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) to implement the two-column layout. The following table describes the implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar | Implement the title text and close button in the parent component [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row), and use the [justifycontent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row#justifycontent8) attribute to evenly distribute the flexible elements horizontally. Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to control the component hierarchy on the purchase page, ensuring that the title bar is always displayed at the top of the page. |
| 2 | Product name | The [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component is used to implement this feature. |
| 3 | Purchase amount widget | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) layout. The purchase amount is displayed on the left, and the transaction rules are displayed on the right. Input area: The [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component is used to implement this feature. The [type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#type) attribute is used to restrict the input type. Shortcut amount buttons: Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component to arrange them horizontally. |
| 4 | Payment method widget | Use [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) to implement the horizontal layout. The payment method is displayed on the left, and the bank card information and drop-down arrow are displayed on the right. |
| 5 | Product summary | Use the [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) component to vertically arrange the seven summary items, and use the **space** attribute to control the vertical margin. |
| 6 | Bottom confirm button | Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to control the component hierarchy on the purchase page, ensuring that the bottom confirm button is always displayed at the bottom of the page. |

#### PC Pages

This section describes how to reuse the code logic and layout based on the existing mobile UI development solution to efficiently develop banking wealth management apps for PCs.

#### Home Page

The home page of the wealth management app mainly displays the service entry, message bulletin, widget content, and wealth recommendation in an aggregated manner. According to the function design, the app home page is divided into six areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/MH6qif9bTbO7bK-eK4RuKA/en-us_image_0000002795565466.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D667D4C9A2CCEE224FF03C80E979DAC774DB8E6E4B66EAFBD768142DA3F5F9A)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Sidebar | Use [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) to implement this feature. |
| 2 | Top bar | Display the city, search box, and common operations. Use the [layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight) attribute of the component to implement the adaptive stretching effect of the city on the left at different breakpoints. |
| 3 | Main service shortcut area | Use the [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row) component for horizontal layout and dynamically adjust the left and right padding by monitoring the changes of different breakpoints. At sm and md breakpoints, icons and text are arranged vertically. At the lg and xl breakpoints, they are arranged horizontally. |
| 4 | Service grid area | Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component to implement this area. Use the [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) attribute to dynamically adjust the number of columns displayed at different breakpoints. |
| 5 | Message widget, bank card information, and personal pension | Use the responsive grid system ([GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) and [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol)) to implement these features. The message widget occupies one row, and the bank card information and personal pension widgets are displayed side by side. |
| 6 | Featured fortune | Reuse the layout solution for mobile devices. The implementation solution is the same as that for implementing the layout of area 6 on the [home page](#section16469195751520) on mobile devices. |

#### Account Overview

The account overview page displays the user's total assets, yesterday income, and different asset modules such as the demand deposit, investment, and liability modules. According to the function design, the account overview page is divided into six areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/uCNaN9WORReU-w9CMrJzCg/en-us_image_0000002823965525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=69F16CFF564DE9D6AB53E163913FE3DDD13FBB10C4B385081ECD24AEF2A59DBA)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar | Implement the back button and title text in the parent component [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row). Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component to control the component hierarchy on the account overview page, ensuring that the title bar is always displayed at the top of the page. |
| 2 | Overview panel | Reuse the layout solution for mobile devices. The implementation solution is the same as that for implementing the layout of the corresponding area on the [account overview page](#section167145014310) on mobile devices. |
| 3 | Product recommendation |  |
| 4 | Demand deposits |  |
| 5 | Investment (wealth management widget and fund widget) |  |
| 6 | Liability information |  |

#### Wealth Management Details Page

The wealth management details page displays key information, transaction timeline, and product highlights of a single wealth management product, and provides the **Follow**/**Buy** entry at the bottom. According to the function design, the app home page is divided into five areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/HtJBMbXERCOuURUvG6Egfg/en-us_image_0000002795565474.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE68436EDC9E37D4FDF68D164E37DEDD48428ED7313DA8FE8960C1B25E4BAEFE)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar | Implement the back button and title text in the parent component [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row). |
| 2 | Product information widget | Reuse the layout solution for mobile devices. The implementation solution is the same as that for implementing the layout of the corresponding area on the [wealth management details page](#section5658124155610) on mobile devices. |
| 3 | Timeline widget |  |
| 4 | Product highlights |  |
| 5 | Bottom operation bar | Implement the **Follow** and **Buy** buttons in the parent component [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row). Implement a fixed width for the purchase button and align the button at the end horizontally using the [justifycontent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row#justifycontent8) attribute. |

#### Purchase page

The purchase page is used to confirm the purchase of a wealth management product. The user can confirm the amount, select a payment method, and check the product information on this page. According to the function design, the app home page is divided into six areas, as shown in the following table.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/B3H5rrkPTsKP-FxMIMwn4A/en-us_image_0000002795565478.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=46BF14EEC08036CE93032D51CC1A85FE53768E56191A332E0A45E44E51F2AED3)

**UI Development**

The following table describes the details and implementation scheme.

| No. | Description | How to Implement |
| --- | --- | --- |
| 1 | Title bar | Reuse the layout solution for mobile devices. The implementation solution is the same as that for implementing the layout of the corresponding area on the [purchase page](#section4568142153710) on mobile devices. |
| 2 | Product name |  |
| 3 | Purchase amount widget |  |
| 4 | Payment method widget |  |
| 5 | Product summary |  |
| 6 | Bottom confirm button |  |

#### Sample Code

[Bank Wealth Management](https://gitcode.com/HarmonyOS_Samples/MultiFinancialManagement/blob/master/README.en.md)
