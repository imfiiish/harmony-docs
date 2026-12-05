---
title: "Screen Type-based Layout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout
fileName: bpta-multi-device-screen-layout
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Responsive UI Layout"
updated: "2026-11-23 13:50:59"
---
# Screen Type-based Layout

#### Overview

This topic aims to elaborate on common responsive layout methods for developing multi-device UIs from the perspective of different screen types, helping you better understand and address the challenges in cross-device UI design. With the growing diversity of smart devices, screens of various sizes and shapes have emerged in the market. Common devices are as follows:

- Bar phones: They have diverse screen ratios and support both landscape and portrait modes, typically using the portrait mode.
- Tablets: They offer a larger display area and support both landscape and portrait modes. When used in landscape mode, they are particularly suitable for reading and light office tasks, and can support more complex UIs.
- Bi-fold phones: When unfolded, they can be regarded as large square screens with a 1:1 screen ratio and a horizontal resolution greater than 600 vp, for example, Huawei Mate X series. These devices provide great flexibility—they can function as regular bar phone screens or expand to be used as small tablets.
- Tri-fold phones: They achieve an ultra-wide display area through multiple stitched screens, making them especially suitable for application scenarios requiring the display of large amounts of information, such as professional software development and video editing.
- Widescreen foldable phones/Widescreen bar phones: For example, the Huawei Pura X series, which features a wider screen view and a larger display area, allowing for the full display of app content.
- PCs: They provide a larger display area and are generally used in landscape mode, offering users a high-quality visual experience.
- Smart watches: They feature a classic circular design. Due to their small and uniquely shaped screens, content layout requires special consideration of information priority and display methods to prevent information loss, especially in edge areas.

After understanding the characteristics of these devices and the differences in their screen sizes, you can design responsive layouts with strong adaptability and excellent user experience based on different screen forms. You must consider how to optimize content layout, image scaling, and the placement of interactive elements to ensure users get the best experience regardless of the device.

By analyzing the differences between various devices, we can see that each screen form has its unique application scenarios and design considerations. This topic explores in depth from the perspective of screen forms and elaborates on the following categories:

- Extra-Large Screen in Landscape Mode
- Large Screen in Landscape Mode
- Large Screen in Portrait Mode
- Large Square Screen
- Wide Screen
- Bar Phone in Portrait Mode
- Bar Phone in Landscape Mode
- Small Square Screen
- Circular Screen

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/ET3hHelPSeWrjR2J1sbQTw/en-us_image_0000002824005593.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FF4D5DBC8006FF0F9687215A325A6ACA457D8E54AB2969A826F6D1A2996B94E)

The preceding figure clearly shows the breakpoints for each device in different screen forms, laying a solid foundation for the in-depth discussion that follows in this document.

- Distinguishing layouts for different scenarios based on screen forms is all implemented by combining breakpoints with responsive and adaptive layouts. For details, see Breakpoints.
- The same device allows for landscape and portrait forms due to screen rotation. For details about how to adapt to the rotation, see Window Orientation.

#### Extra-Large Screen in Landscape Mode

Extra-large screens in landscape mode typically have a horizontal resolution exceeding 1440 vp, with stronger multitasking capabilities. They can display multiple apps or complex layouts simultaneously, helping users enhance work efficiency. For details about typical device app development, see [PC Application Development](https://developer.huawei.com/consumer/en/doc/best-practices/bpta-pc-guide). It is suitable for productivity scenarios such as document processing, data analysis, programming, and content creation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/aBZenE91SveDVNWiq0XOtQ/en-us_image_0000002823965641.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=087F8260A38347AF52BCFFC6378989BD2D7E8709B03FA00742CBE13ECF697D5F)

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| xl for horizontal breakpoints and sm for vertical breakpoints | PC |

#### Layout Design and Implementation

Extra-large screens in landscape mode have the unique advantage of large-sized screens. When developing apps, you are advised to adopt a responsive layout to adapt to real-time window size changes, ensuring the optimal layout for content display. In layout design, you are advised to set a navigation bar to improve usability, and combine repetition layouts and column layouts to make full use of screen space, thereby enhancing information density and user operational efficiency.

This section provides development guidelines for typical layout scenarios of extra-large screen (landscape) devices. For more UX design standards and specifications, see [Application UX Standards for PCs/2-in-1 Devices](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-2in1-0000001777895636) and [PC/2-in-1 Device](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/2in1-0000001777531700).

- Navigation bar
  Layout suggestions: When the width of the app window reaches or exceeds 1440 vp, that is, the horizontal breakpoint is xl, you are advised to use the orientation layout to change the bottom navigation bar to a side hierarchical navigation bar.
  How to implement: Use the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component to implement the sidebar. This component requires two child components to be passed in, representing the sidebar area and the content area, respectively.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/9rncdPc3TFuLsw1MDOiJ4g/en-us_image_0000002824005587.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AE75E00552EC7937D540055C6A8CB03E9D7C393197804D0259B88919B0951E8)
- Grid
  Layout suggestions: When a page needs to display a large number of elements, you are advised to use the repetition layout combined with grids to achieve structured and diversified arrangements.
  How to implement: Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component. You can set [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) and [rowsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#rowstemplate) for different breakpoints to implement the multi-device effects of the grids.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/RtTFIN6LQRmhwbtXaat0-w/en-us_image_0000002795565546.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6238B2DA9060387E921A8459BB5FA730672B6C7807F38F275AEAEAC483292E1)
- List
  Layout suggestions: To improve screen utilization and display more content on a large screen, display more columns based on breakpoints to implement repetition layout.
  How to implement: The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component provides the [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9) property, which is used to set the number of columns or rows. This property is used to set more columns at the xl breakpoint.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/PRvGdA70RxytWxSMS5dLJA/en-us_image_0000002795565580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FFB246B0557550D25E2B392A5D31DFCA3CE54D78F3B92D9DA0515707FEF88B1)
- Triple-column layout
  Layout suggestions: On extra-large screens in landscape mode, it is recommended that column layout be used for content with multi-level attributes to clearly display the hierarchical structure, increase information display density, and improve user operational efficiency.
  How to implement: Use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) and [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) components. At the xl breakpoint, set [showSideBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) of the **SideBarContainer** component to **true** to display the sidebar and set **mode** of the **Navigation** component to **Auto**.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/gc--5K1fQKCYZ7s2yOpXiQ/en-us_image_0000002824005623.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=284842DB835CC0A60B5E110A0EE6B5A4697C580434D72575EA50393F5BC0DB94)

#### Large Screen in Landscape Mode

Large screens in landscape mode feature a horizontal resolution exceeding 840 vp, offering a wider display view and stronger information-carrying capacity. They support displaying multiple app UIs or complex content layouts simultaneously, significantly improving multi-tasking efficiency. Typical devices include tablets and triple-screen tri-folds. For details about the app development guidelines, see [Tablet App Development](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-pad-guide) and [Tri-Fold Phone App Development](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-matext-guide).

Such screens not only have a high resolution but also feature excellent display sharpness and a wide viewing area, making them suitable for displaying richer and multi-layered content. In various application scenarios such as learning, entertainment, or office work, these screens can provide users with clearer text, more complete UI layouts, and smoother visual experiences. This effectively improves information acquisition efficiency and usage comfort, while enhancing focus in work and study as well as task completion efficiency.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/wCI1yj4BSW-wCr6JI2NpYg/en-us_image_0000002824005615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C395399A6952FC49C96DF1D74236A5BE2AE75FD89BD1C9A2153CE5B60B29059)

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| lg for horizontal breakpoints and sm for vertical breakpoints | Tablet (landscape) |
| Triple-screen tri-folds (landscape) |  |
| Foldable PCs (half-folded) |  |
| Pura 70 Ultra/Pro series and Pocket 2 (landscape) |  |
| Vision (landscape) |  |
| Pura X Max (landscape in unfolded state) |  |

#### Layout Design and Implementation

Large screens in landscape mode have the unique advantage of large-sized screens. When developing apps, you are advised to adopt a responsive layout to adapt to real-time window size changes, ensuring the optimal layout for content display.

In large-screen landscape layout design, navigation bars are usually implemented to simplify operation flows and support multi-level information architectures, thereby improving app usability. To maximize the screen's capacity for displaying more content, use element repetition layouts. For scenarios combining images and text, content that is arranged vertically on small screens is typically displayed in horizontal layouts on large screens for better visual appeal. Additionally, sidebars can be used to display more information. Given the ample horizontal space, column layouts should be considered for implementing split views on a page—this enriches content presentation while boosting visual impact.

This section provides development guidelines for typical layout scenarios of large screen (landscape) devices. For more UX design standards and specifications, see

Application UX Standards for Large-Screen Devices

and

Tablet

.

- Navigation bar
  Layout suggestions: When the width of the app window reaches or exceeds 840 vp, that is, the horizontal breakpoint is lg, you are advised to use the orientation layout to change the bottom navigation bar to a side navigation bar.
  How to implement: Use the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component to implement navigation tabs. When the window is at the lg breakpoint, the tabs are located on the left side of the page, with **vertical** set to **true** and **barPosition** set to **Start**.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/FgFWQzq9RyKtdnXMRm5OBw/en-us_image_0000002795565584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F14C1F09684021D1B54D8C90F5F723465C1E910912FE6E9116AE6C4C2E9214DF)

- Waterflow
  Layout suggestions: On wide-screen devices, use the responsive layout strategy to improve information display efficiency. Full-screen content on small-sized screens will automatically switch to a waterflow layout on wide screens. Through repetition layouts, more content can be displayed in a visualized manner, improving user browsing efficiency and information acquisition experience.
  How to implement: Use the **columnsTemplate** property provided by the [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) component to set the number of columns in the current **WaterFlow** component layout.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/XGvRiAQIQR-n1UULDz5wMg/en-us_image_0000002824005591.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EC52919BB2E507729DB8643281A27D94D06B44F0717D6ECA7A8286EE70F511B)
- Carousel
  Layout suggestions: In the scenario where multiple images are displayed, use a carousel for image display and adopt a repetition layout to present repeated elements.
  How to implement: The [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component is used to implement multi-image carousel. Configure the **displayCount** property of the **Swiper** component to set the number of images displayed in the viewport.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/jNBdqF0YRsKewNUUzKwMqg/en-us_image_0000002795405612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=43BB57DCD9B44D068EDEF3C378EC3F8CCBA9D2F96C6408DC68AA6B0A3C227D8D)
- Grid
  Layout suggestions: To allow the display of repeated content in the page (such as cards, product items, and article lists) to adjust dynamically based on available space, adopt the repetition layout, which automatically adjusts the number of columns, spacing, and arrangement direction according to the display characteristics of different devices.
  How to implement: Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component. You can set **columnsTemplate** and **rowsTemplate** for different breakpoints to implement the multi-device effects of the grids.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/hxfGHHbOQCS37SaNStoy_g/en-us_image_0000002795565550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1063A8D617D187F921FFBBECC5D08EE9F766ACD4274025340CB8B91A58D74803)
- List
  Layout suggestions: When a large amount of repeated content (such as product lists, article cards, and user comments) needs to be displayed in an orderly manner, use the repetition layout to structure the content using a unified style template.
  How to implement: The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component provides the **lanes** property, which is used to set the number of columns or rows.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/G5KBy2s-T5q85O6KzS5Hrg/en-us_image_0000002795405608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=90786482A97F98AB8C0D91C41144599F66BD2B112AC2F02C170FF7DB399232DA)
- Sidebar
  Layout suggestions: To fully leverage the advantage of large-screen devices in space display, and to improve information density and user operational efficiency, use the column layout to properly divide the main content area and sidebar area.
  How to implement: Use the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component to implement the sidebar. Set [showSideBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) to **true** at the lg breakpoint to display the sidebar.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/7dZyuwcUQXGS04lqIQnr3A/en-us_image_0000002824005607.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=64AE3117248BDBE4118785F432C605E0E7A5F2AB791BDFBB7FA4D0D18B666F88)

- Triple-column layout
  Layout suggestions: For app pages that contain hierarchical relationships, such as the level-1 directory, level-2 directory, and content area, you are advised to use the triple-column layout to display the content clearly and intuitively.
  How to implement: Use the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) and [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) components together. At the lg breakpoint, set **showSideBar** of the **SideBarContainer** component to **true** to display the sidebar, and set **mode** of the **Navigation** component to **Auto**.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/Kru42lDDSeyZHGl2-_JPGQ/en-us_image_0000002795565572.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C8EC0B7C2033DD014D06328D3AF24D581CB7A3FE3ABCA2315017C60D6CD22D2)
- Image-text combined layout
  Layout suggestions: For scenarios requiring both images and text to be displayed, use the orientation layout, setting images and text in a left-right distribution to make information transmission more efficient and intuitive.
  How to implement: use the [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) and [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) components to configure the number of columns occupied by grid sub-elements at different breakpoints. If the number of columns in a row exceeds the total number of columns of a grid component at the breakpoint, the grid sub-elements automatically wrap, thus achieving a flexible layout effect.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/Z70phxddRhaWTzU2Zzy36g/en-us_image_0000002824005599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E34E3E77DC42F9F6295606819033FD8E8CE82D5E84CE61778ABD8B4033AD16D4)

#### Large Screen in Portrait Mode

The large screen in portrait mode refers to the vertical display form of large-screen devices originally designed for landscape use, that is, the state of these devices after being rotated 90 degrees from their default landscape mode. Typical devices include tablets (portrait) and triple-screen tri-folds (portrait).

The portrait mode makes it easy for users to focus on content streams and perform basic operations such as scrolling and tapping.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/h-aUTyiURVGtA4PejcsVeg/en-us_image_0000002795565590.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5B212A707D1E7F6B4F2844F3DA11DC627B6BF210E1C0FB394F35EF933C13900)

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| md for horizontal breakpoints and lg for vertical breakpoints | Tablet (portrait) |
| Triple-screen tri-folds (portrait) |  |
| Pura X Max (portrait in unfolded state) |  |

#### Layout Design and Implementation

For large screens in portrait mode, the significant increase in screen height means users now have higher demands for operational efficiency and visual rhythm during content browsing. Therefore, targeted optimizations are needed for navigation bars and repetitive layouts, tailored to the display characteristics of portrait screens. On large screens in portrait mode, navigation bars are typically positioned at the top or bottom, making them easy for users to quickly recognize and operate. This device form provides ample vertical space, allowing the use of repetition layouts to display information modules that are structurally similar but differ in content. For details about the layout design for large screens in portrait mode, see [Application UX Standards for Large-Screen Devices](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-large-screen-0000001807707561).

- Navigation bar
  Layout suggestions: Place the tab bar at the bottom on large screens in portrait mode to improve the accessibility and operational efficiency of core functions.
  How to implement: Use the responsive layout capability to set **barPosition** to **End** and **vertical** to **false** for the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/BbtjMVhHRcuwBdbGGUwfsQ/en-us_image_0000002823965609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=53537B21C815EA9EE66AD62DE6FD52B46F4495ADAFED632A0AE1EA3420EF19C9)
- Carousel
  Layout suggestions: In large-screen portrait mode scenarios, due to the relatively large screen width, you are advised to use the repetition layout with multiple images in a carousel to improve content density and users' browsing efficiency.
  How to implement: Use the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component, which supports the swipe-based carousel display of images. You can set the **displayCount** property to display multiple carousel items at the same time.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/pvo7dlg8Rg2CBzVbcHJ03Q/en-us_image_0000002795405652.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C510A99E5D48F458D51648B28C916512C48F7ACBF830CE12B5AB6FF3FB00BBE)
- List
  Layout suggestions: Compared with bar phones in portrait mode, large-screen portrait mode has a larger content display area. In this case, use the repetition layout, configured to display as either a single row with multiple columns or a single column with multiple rows.
  How to implement: The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component provides the **lanes** property, which is used to set the number of columns or rows.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/n6CedRqHTkKPtNlSbES5qw/en-us_image_0000002795565570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8F349AD8A568B9115F54E8A0BE62824122BE0D213045DCF472D5CB5680225EC)
- Grid
  Layout suggestions: Compared with bar phones in portrait mode, large-screen portrait mode has a larger content display area. In this case, configure the layout to display as multiple rows and columns.
  How to implement: Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component. You can set **columnsTemplate** and **rowsTemplate** for different breakpoints to implement the multi-device effects of the grids.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/N3_yHy9lTZ22lR-MiD6Jcw/en-us_image_0000002824005609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=738001645AC4F32962511A7B1A50E8BAAA61D649F338191F4EFBEBE2C85A21DF)

#### Large Square Screen

Large square screens feature a 1:1 aspect ratio that creates a symmetrical and balanced visual effect. They have a horizontal resolution exceeding 600 vp, along with high information-carrying capacity, delivering excellent reading comfort. Typical devices include the Huawei Mate X series in their unfolded state, which offer users a wider operating space and more diverse UI layout possibilities.

Such screens are highly suitable for multitasking, split-screen content display, and creative apps, significantly enhancing user operational efficiency and interactive experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/9A7GUXDzTSKCfH9CDMoIdA/en-us_image_0000002824005605.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F81654AF4D3B1B7458232B43CFF039A250D63AE1FCB48E5D90F196EE1E9FDEDC)

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| md for horizontal breakpoints and md for vertical breakpoints | Bi-fold phones: Mate X series (unfolded) |
| Tri-fold phones: Mate XT series (dual-screen M-state) |  |

#### Layout Design and Implementation

Large square screens provide a vast display area, allowing navigation bars to include more function entry points without appearing cluttered. They are also suitable for adopting the repetition layout to present information units with similar structures but different content. Content that appears in the top-bottom arrangement on small screens shifts to a left-right layout on large square screens, making the page more visually appealing. Given the ample horizontal and vertical space of large square screens, column layout is recommended as a highly effective method for organizing information.

- Navigation bar
  Layout suggestions: For large square screens at the md breakpoint, place the tab bar at the bottom, with icons and text horizontally arranged, tab widths evenly distributed, and tab height fixed at 56 vp.
  How to implement: Use the responsive layout capability to set **barPosition** to **End** and **vertical** to **false** for the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/xJzVZJdhQQuGR5V6spY5Tw/en-us_image_0000002795565554.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D9627DDF0B7FC480AD967866564CB3080F746EF541C03A5305181423CA9C605)
- Waterflow
  Layout suggestions: The content displayed in a single-column waterfall layout on small screens adopts the repetition layout on large square screens, transforming into a multi-column waterfall layout, which enhances the reading experience on wide-screen devices.
  How to implement: Use the **columnsTemplate** property provided by the [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) component to set the number of columns in the current **WaterFlow** component layout.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/wqadIXMrRsuwJHrLHb9IJw/en-us_image_0000002824005601.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8043E244CDAA90C43EA1B950C1C8236E6125156A35C16C7095F66D18E1FCFDE3)
- Grid
  Layout suggestions: Use the repetition layout for large square screens, displaying repetitive information elements in multiple rows and columns. This fully leverages the space advantages of large screens, enhancing information density and display efficiency.
  How to implement: Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component to implement the multi-row and multi-column layout effects by defining row-column structures and cell distribution, enabling flexible display of information content.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/D5ie0TE1SJ6s9wNedsMUjg/en-us_image_0000002824005621.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=285BC2EEEB8F0585EEE2383DF5A1018BC09126539EC8EBD0CB0E81C64BE90DE4)
- List
  Layout suggestions: Use the repetition layout for large square screens. By arranging content in single row with multiple columns or single column with multiple rows, more content can be displayed, increasing the information density and enhancing UI utilization.
  How to implement: The [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component provides the **lanes** property, which is used to set the number of columns or rows.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/AGM81zmaQu6SPtUYsXIXxg/en-us_image_0000002795565578.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC00DF279B25D0274A44B53BC7BD79FC1CA2B19815B78CDFDCC1654CADA0E593)
- Dual-column layout
  Layout suggestions: Use the column layout for large square screens with ample horizontal space to clearly display the content with hierarchical relationships, enhancing UI organization and user operational efficiency.
  How to implement: Set **mode** of the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component to **Auto** to automatically switch between the single-column and dual-column layouts.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/PdZfIPBtQQiRhkSMHC6n2A/en-us_image_0000002795565574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B9EB2DDE4DCF1797CD9033B3B232A0C6A304EFA090BF515E0EB75B0200AAAC0)
- Sidebar
  Layout suggestions: Use the column layout for large square screens with ample horizontal space and add sidebars when more information needs to be displayed, enhancing UI organization and information display efficiency.
  How to implement: When the event for displaying the sidebar is triggered, use the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component and dynamically set [showSideBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) to **true** to display the sidebar.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/l2I8x4yJTo-qTW9fM56oPA/en-us_image_0000002824005625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2170839E49400C070D967563C5ABCFAAC4224FB1ED5573E199975758C33D7CE5)
- Image-text combined layout
  Layout suggestions: Content that appears in the top-bottom arrangement on small screens shifts to a left-right layout on large square screens using the orientation layout.
  How to implement: Use the responsive layout capability and the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component. The number of columns occupied by grid sub-elements changes according to the developer's configuration. When the number of columns in a row exceeds the total number of columns of the grid component at a specific breakpoint, the row can be automatically wrapped.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/bmg9XpCGQUOuz6ppcmAF0w/en-us_image_0000002824005581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F201B8902DB2B997C0466091B4CF9D4142F64BE600C455447C747CA62AB4D95F)

#### Wide Screen

Wide screens feature a horizontal extension of the screen form, with an aspect ratio greater than that of conventional bar phones. They offer strong horizontal information bearing capabilities and a comfortable horizontal browsing experience. Typical devices, such as the Pura X series, provide users with a wide horizontal operation space and diverse UI layout possibilities.

In various application scenarios such as audiovisual entertainment, news reading, and office creation, a wide screen can provide users with a more complete horizontal UI layout and a smoother wide-screen visual experience. This effectively improves information acquisition efficiency and user comfort, as well as browsing and operation efficiency.

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| sm for horizontal breakpoints and lg for vertical breakpoints | Wide bar phone (portrait), Pura X (portrait in unfolded state), and Pura X Max (portrait in folded state) |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/xkzKaxyqRuaA8eabQDiWvA/en-us_image_0000002823965611.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DF61CAF58F3CE3FFD7B290B276C121759D1A0B75EAB25FC89C2EFC0C82B114C)

#### Layout Design and Implementation

It is recommended that the grid or waterfall layout be used for parallel column display on a wide screen. Compared with a conventional bar phone, the number of columns to be displayed can be increased on a wide screen while still meeting the UX specifications, thereby improving the browsing efficiency. For details about the development, see [Repetition Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section381193213517).

- Grid
  Layout suggestion: The horizontal display space on a wide screen is sufficient. When the window width is greater than or equal to 440 vp and less than 600 vp, it is recommended that the grid layout display three columns to make full use of the wider horizontal width.
  How to implement: Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component. Set the **columnsTemplate** attribute to **3** to display the multi-column effect of the grid layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/jhizHy-wTxGqLj83fDKTHg/en-us_image_0000002795565564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=15D329D6FB12E0C9BEB10581BBF3A69DA5C4A79B03C9150D5ACC5644BAEB3268)
- Waterflow
  Layout suggestion: The horizontal display space on a wide screen is sufficient. It is recommended that the waterflow layout display two or three columns to make full use of the wider horizontal width.
  How to implement: Use the [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) component. Set the **columnsTemplate** attribute to **2** to display the multi-column effect of the waterflow layout.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/UmaMFXB0R4eJ2LYDpkHDGg/en-us_image_0000002795405620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=40491B2EBECFB4F1FFE8C28E6E935AA47EDFB291C27B92CD205390EED4E41BF3)
- Carousel
  Layout suggestion: The horizontal display space on a wide screen is sufficient. It is recommended that more banners (advertisement images) be displayed horizontally.
  How to implement: Use the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component. Set the **nextMargin** and **prevMargin** attributes to expose a part of the next and previous banners.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/FEVFxpzbRLe7DiBs1pwbsg/en-us_image_0000002795565588.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE0134509129EA750BEC983CC2A23782BFAE37B555D5E770EE8833AFC467A08C)
- Immersive Browsing (Swiping to Hide)
  Layout suggestion: When users swipe up, unnecessary UI elements such as the title bar and tab bar are hidden to implement full-screen browsing. By swiping down, users can gradually restore the title bar and tab bar with animations. For details, see the [layout design and implementation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section13926555601) for small square screens.
  The display effect is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/2B8KmpbaRyKdRVfLZd7kUA/en-us_image_0000002795405654.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A9C2985219069EAA8FD8682C5A542AD39C0ECBEC45F7CF4EC327D36D8D5E2B9)

For other recommended layouts on wide screens, see the [layout design and implementation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section104661835195816) for bar phones in portrait mode.

#### Bar Phone in Portrait Mode

The bar phone in portrait mode is the dominant screen type for bar phones, featuring a balanced display area optimized for one-handed operations and daily information browsing. Typical devices include Huawei's full range of bar phones (such as Mate 60), small-screen foldable phones (unfolded), and bi-fold phones (folded).

This screen form is especially suitable for high-frequency interaction scenarios such as social apps, news feeds, instant messaging, and short video playback. Due to its high compatibility with mobile usage habits, UI designers can more easily achieve vertical content arrangement and hierarchical presentation. Additionally, the portrait-oriented bar phone demonstrates excellent compatibility in responsive layouts, flexibly accommodating varying resolutions and device sizes, and serving as a pivotal connecting role in multi-device collaborative development.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/qNZc_MuARSmkwYOhaepbhQ/en-us_image_0000002795565566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF507315613033A68F01A8DB5233BEA7F4345DA09DD4D0B1FFD2CDE67159F2F8)

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| sm for horizontal breakpoints and lg for vertical breakpoints | Bar phones |
| Small-screen foldable phones (unfolded) |  |
| Bi-fold phones (folded) |  |
| Tri-fold phones (folded) |  |

#### Layout Design and Implementation

For bar phones in portrait mode, with limited screen width but relatively ample height, should prioritize simplicity, intuitiveness, and operational efficiency as core goals in layout design. On a portrait screen, the navigation bar is usually placed at the top or bottom of the screen as the main entry for users to switch between functions and navigate between pages. In portrait-screen design, properly utilize the orientation layout to reduce visual congestion caused by limited space. Given the limited horizontal space of bar phones in portrait mode, the single-column layout is recommended.

- Navigation bar
  Layout suggestions: For bar phones in portrait mode, place the tab bar at the bottom, which allows users to quickly switch between functional modules, improving operation convenience and UI friendliness.
  How to implement: Use the responsive layout capability to set **barPosition** to **End** and **vertical** to **false** for the [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) component.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/7iAZnFEGRMSVwHSV8sTTEQ/en-us_image_0000002795565596.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8BB91993059F88DE3D5035AB5D1B8DF9483CA913DF26643449DD4D38D725732)
- Waterflow
  Layout suggestions: For bar phones in portrait mode, use the repetition layout to enhance content display density and scrolling experience, making it ideal for content-intensive scenarios such as image galleries, product lists, and dynamic cards.
  How to implement: Use the **columnsTemplate** property provided by the [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) component to set the number of columns in the current **WaterFlow** component layout.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/BhoBslPfRnu3cs8-Q0jObQ/en-us_image_0000002795565556.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=61EDA7E626A9481D4FC8D7086416595DC36347BED6D8934523D20117F55D5989)
- Image-text combined layout
  Layout suggestions: For bar phones in portrait mode, use a top-bottom layout, with content arranged from top to bottom in order of priority. This adapts to small-screen display needs, enhancing readability and operational convenience.
  How to implement: use the [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) and [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) components to configure the number of columns occupied by grid sub-elements at different breakpoints.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/TV-ZCEzgSrGY3UC0TiAIPQ/en-us_image_0000002795565582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0CE8D2C5ABC61493D08B943EBC98CEC20DAD6F31060087E96FDF2865C5F8473)
- Single-column layout
  Layout suggestions: For bar phones in portrait mode, use the single-column layout, with the content arranged vertically in sequence, to improve the UI simplicity and user operational efficiency.
  How to implement: set the **mode** property of the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component to **Stack**.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/yy1jTPFfQoKbx-Wq6fhq5Q/en-us_image_0000002795565576.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=085112A50DDCE9A166C15E877EC9F3A957F4EEF54317E8877042023FEAA659DD)

#### Bar Phone in Landscape Mode

The primary use case for bar phones in landscape mode typically involves rotating from portrait mode. This display approach is ideal for scenarios requiring broader horizontal space to enhance visual experiences or improve operational efficiency, such as video playback, web browsing, document editing, and gaming. Typical devices include Huawei's full range of bar phones (such as Mate 60), small-screen foldable phones (unfolded), and bi-fold phones (folded).

On these devices, when users switch from the portrait mode to landscape mode, UIs automatically adapt to the new orientation. This delivers more immersive viewing experiences or optimized workflows for reading/editing tasks. For example, during video playback, landscape mode maximizes the screen horizontal space to minimize black bars and expand the effective viewable area; for document/spreadsheet editing, horizontal layouts display more columns/text content to boost productivity. Thus, bar phones in landscape mode enhance both practicality and versatile user experiences.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/RC1TfshvSkKCGq9GsRweJA/en-us_image_0000002824005603.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EDA07B869CBA3D8168CD9ED2C35A33EBA97C01E13D73B0E390694ADC32A7ADF)

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| md for horizontal breakpoints and sm for vertical breakpoints | Bar phones (landscape) |
| Small-screen foldable phones (landscape mode in unfolded state) |  |
| Widescreen bar phone (landscape) |  |
| Pura X (landscape mode in unfolded state) |  |
| Bi-fold phones (landscape mode in folded state) |  |
| Tri-fold phones (landscape mode in folded state) |  |
| Pura X Max (landscape in folded state) |  |

For some bar phones and small foldable phones, the horizontal breakpoint falls into the lg range when the device is in landscape mode or reverse landscape mode. Examples include Pura 70 Pro/Ultra, Pocket 2 series, nova Flip/Filp S, and Mate 70 Air. The horizontal breakpoint is determined based on the actual window width (in vp) of the device. You can use the [getWindowProperties()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowproperties9) API of the **window** module to obtain the window width and height attributes and the horizontal breakpoint definition for verification when the app is in full-screen mode.

#### Layout Design and Implementation

Landscape mode on bar phones, with increased screen width, provides users with a broader field of view and more extensive operating space. Thus, you can fully utilize horizontal space and adopt the repetition layout to enhance information density and interaction efficiency. A left-right structure can be used for displaying horizontal content. Given the longer horizontal length of bar phones in landscape mode, column layout is recommended to improve user operational efficiency.

- Grid
  Layout suggestions: For bar phones in landscape mode, use the repetition layout. The wider display area can be used to display more content horizontally, improving information density and browsing efficiency.
  How to implement: Use the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) component to implement the multi-row and multi-column layout effects by defining row-column structures and cell distribution, enabling flexible display of information content such as cards and product lists.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/mPh1yMfjT6Gne89GlLtUAQ/en-us_image_0000002795565562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=285A831D52F940CA214704DAC28431807FD7583FA3339DDC3A5AE1AA18BE079C)
- Image-text combined layout
  Layout suggestions: For bar phones in landscape mode, use the orientation layout, arranging images and text in a left-right manner to make rational use of horizontal space, thereby enhancing information display efficiency and UI aesthetics.
  How to implement: Use the [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow)/[GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) component. The number of columns occupied by grid sub-elements changes according to the developer's configuration. When the number of columns in a row exceeds the total number of columns of the grid component at a specific breakpoint, the row can be automatically wrapped.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/aqEUNw6TRC-SBoudUnEpug/en-us_image_0000002824005585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9B1DC864C921CEC1B2BB9D6A4C69D7B896271865750C39C3E7C7E047D4A5788)
- Dual-column layout
  Layout suggestions: For bar phones in landscape mode, use the column layout to divide the UI into left and right sections to fully utilize horizontal space, display more information, and improve user operational efficiency.
  How to implement: Use the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) component and set **mode** to **Auto**. Alternatively, use the [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer) component and set **showSideBar** to **true** to display the sidebar. Both methods can achieve the target effect.
  The design diagram is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/ST8cUAQfTs-13c-KXx0qdg/en-us_image_0000002795565558.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=96DCB41289A509FCAC86198FC82882D51EA03E419FBC60D52FD38149F572F52D)

For details about the UI design of bar phones in landscape mode, see *Long Video*.

#### Small Square Screen

Small square screens feature an aspect ratio of 1:1 and a horizontal resolution below 600 vp, for example, the external screen of Huawei Pura X.

Such screens are mainly used in scenarios like instant messaging, convenient travel navigation, quick mobile payments, immersive audio-visual playback, and light gaming. They can fully leverage the advantages of small square screens—being efficient and convenient—without the need to operate via the internal screen.

Due to the 1:1 aspect ratio and small screen size, basic function adaptation is required. In actual adaptation, the key consideration is how to make full use of screen space to provide the best user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/6D_sPh2STbS08JXk4DhLwA/en-us_image_0000002795565592.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=893222CCC5EF033E8E04BC095976B377BA5C6F8B23542F8395F986759C8ECC40)

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| sm for horizontal breakpoints and md for vertical breakpoints | Pura X in folded state |

#### Layout Design and Implementation

This section describes the design scheme for the external small square screen of Pura X series products. The primary objectives are to ensure the complete display of page layouts without any truncation, compression, or overlapping, and to achieve full utilization of the screen space, thereby enhancing user experience.

- Pages allow for scrolling and complete display.
  Layout suggestions: To allow for the complete content display on small square screen, you are advised to use the [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component to implement page scrolling.
  The display effects are as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/04VkM0xdQme3DVyU1wOLpQ/en-us_image_0000002795565568.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=37A89980F99B0C36D6B7318BDF4D7EAA7F05D3460C8EA4083DAEE47415EF06B9)
- The short video playback page is completely displayed. The side components support scrolling.
  Layout suggestions: To display the short video playback page on the small square screen, the background image or video must be zoomed in or out proportionally for immersive experience, namely, the upper part of the page is extended to the top title bar, and the lower part is extended to the bottom tab bar. Side components allow scrolling to reveal the full page content.
  The display effects are as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/aWhDTc_cTd2gC2EQVtah4g/en-us_image_0000002824005611.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=24C034688FC251B4DB1FCDADEEFC16B55F2A6FA5AAD46621247AD33CE7C65548)
  The **Stack** component is used to control the display layer of page content and the extension of background images without affecting interaction events. Through [Z-order control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-stack-layout#z-order-control), the layers are arranged from bottom to top as follows: the background image (video) area, bottom tab area, short video description area, side component area, and top tab area. For the top and bottom tab pages, set **padding** to **topAvoidHeight** and **bottomAvoidHeight** respectively to avoid the areas where the window cannot be displayed. In the side component area, the **Scroll** component is used to automatically control the swiping. The [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank) component and [displayPriority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#displaypriority) property are used to control the blank space on the upper and lower parts of the side component area. If the container height is sufficient, the blank space is displayed on the upper and lower parts; otherwise, the blank space is automatically hidden.
  ```
  Stack({ alignContent: Alignment.BottomEnd }) {
    // Background image.
    Row() {
      Image($r('app.media.background_image'))
        .height('100%')
        .objectFit(ImageFit.Cover)
        .aspectRatio(0.6)
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
  
    // Bottom tabs.
    List() {
      // ...
    }
    .backgroundColor($r('sys.color.mask_secondary'))
    .listDirection(Axis.Horizontal)
    .height(this.bottomBarHeight)
    .padding({ bottom: this.bottomAvoidHeight })
    // ...
  
    // Video description.
    Column() {
      // ...
    }
    .alignItems(HorizontalAlign.Start)
    .padding({
      left: $r('app.float.margin_md'),
      right: $r('app.float.margin_md')
    })
    // ...
  
    // Sidebar buttons.
    Scroll() {
      Column() {
        Blank()
          .layoutWeight(3)
          .displayPriority(1)
        // ...
        Blank()
          .layoutWeight(1)
          .displayPriority(1)
      }
      // ...
    }
    .scrollBar(BarState.Off)
    .layoutWeight(1)
    .width('56vp')
    .edgeEffect(EdgeEffect.None)
    .align(Alignment.Bottom)
    .margin({
      top: this.topAvoidHeight + 24,
      bottom: this.bottomBarHeight,
      right: '8vp'
    })
  
    // Top tabs.
    Row() {
      // ...
  }
  .height('100%')
  .width('100%')
  .backgroundColor(Color.Black)
  ```
- Adapt custom pop-ups to a small square screen.
  Layout suggestions: If the window on the small square screen fails to hold a custom dialog box completely due to its height limitation, the content in the dialog box may be truncated. In this case, you need to adapt custom dialog boxes to the small square screen.
  The display effects are as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/GWej-5hZTGupYrdqpERGxw/en-us_image_0000002824005617.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A1F33D6076D28557368E6176C953387B1050E798CA3E061559C345DE9279CDF)
  Implementation: Use a scrollable component to wrap the dialog box content area, and use [constraintSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#constraintsize) to restrict its maximum height to 90% of the parent component, preventing the dialog box content from being truncated.
  ```
  Scroll() {
    Column() {
      // ...
    }
  }
  .scrollBar(BarState.Off)
  .constraintSize({
    minHeight: 0,
    maxHeight: '90%'
  })
  ```
- Immersive browsing (swiping to hide)
  Layout suggestions: In common scenarios of the small square screen, implement the functions of hiding on upward swipe and restoring display on downward swipe to deliver a better content experience. By swiping up, users can temporarily hide UI elements such as the title bar and tab bar for immersive browsing. By swiping down, users can gradually restore the title bar and tab bar with animations.
  The display effects are as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/GxrfTgLxQoOUs-pwYZi4sA/en-us_image_0000002795565586.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B06280FD676BC0DF98F320004088417D97CBAC15DC6FEEBF7D7D8A70F470F5A4)
  How to implement: Listen for the swipe event and dynamically adjust the height and opacity of page components during swiping to gradually display or hide the components. The implementation is as follows:
  1. Use state variables to control the heights and opacities of the title bar and tab bar. topBarHeight indicates the height of the title bar, bottomBarHeight indicates the height of the tab bar, and barOpacity indicates the opacity of the title bar and tab bar.
    ```
    @StorageLink('topBarHeight') topBarHeight: number = CommonConstants.UTIL_HEIGHTS[1] + this.topAvoidHeight;
    @State bottomBarHeight: number = CommonConstants.UTIL_HEIGHTS[0] + this.bottomAvoidHeight;
    @State barOpacity: number = 1;
    ```
  2. In the immersive layout, the title bar height is 78 vp plus the height of the top avoid area (specified by topAvoidHeight). Similarly, the tab bar height is 56 vp plus the height of the bottom avoid area (specified by bottomAvoidHeight). The padding of the bottom tab bar is set using bottomAvoidHeight, to avoid the bottom navigation bar.
    ```
    @StorageLink('topAvoidHeight') @Watch('topBarHeightChange') topAvoidHeight: number = 0;
    @StorageLink('bottomAvoidHeight') @Watch('bottomBarHeightChange') bottomAvoidHeight: number = 0;
    // ...
    topBarHeightChange(): void {
      if (this.currentWidthBreakpoint === WidthBreakpoint.WIDTH_SM &&
        (this.currentHeightBreakpoint === HeightBreakpoint.HEIGHT_MD ||
          this.currentHeightBreakpoint === HeightBreakpoint.HEIGHT_SM)) {
        this.topBarHeight = 78 + this.topAvoidHeight;
      }
      // ...
    };
    
    bottomBarHeightChange(): void {
      this.bottomBarHeight = 56 + this.bottomAvoidHeight;
    };
    ```
  3. The heights of the top and bottom system avoid areas vary with the app window. When the window lifecycle is created, call window.getWindowAvoidArea to obtain the initial system avoid area's height and use window.on('avoidAreaChange') to listen for the system avoid area changes. For details about the common scenarios where the system avoid area callback is triggered, see on('avoidAreaChange').
    ```
    export default class EntryAbility extends UIAbility {
      private uiContext ?: UIContext;
      private windowUtil?: WindowUtil = WindowUtil.getInstance();
      private windowObj?: window.Window;
      private onAvoidAreaChange: (avoidArea: window.AvoidAreaOptions) => void = (avoidArea: window.AvoidAreaOptions) => {
        if (avoidArea.type === window.AvoidAreaType.TYPE_SYSTEM) {
          AppStorage.setOrCreate('topAvoidHeight', this.windowObj!.getUIContext().px2vp(avoidArea.area.topRect.height));
        } else if (avoidArea.type === window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR) {
          AppStorage.setOrCreate('bottomAvoidHeight', this.windowObj!.getUIContext().px2vp(avoidArea.area.bottomRect.height));
        }
      };
      // ...
      onWindowStageCreate(windowStage: window.WindowStage): void {
        // Main window is created, set main page for this ability
        hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
        this.windowUtil?.setWindowStage(windowStage);
    
        windowStage.loadContent('pages/Index', (err) => {
          if (err.code) {
            hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
            return;
          }
          windowStage.getMainWindow((err: BusinessError, data: window.Window) => {
            if (err.code) {
              hilog.error(0x0000, 'testTag', 'Failed to get the main window. Cause: %{public}s', JSON.stringify(err) ?? '');
              return;
            }
            this.windowObj = data;
            this.uiContext = data.getUIContext();
            this.windowUtil!.setFullScreen();
            // ...
            let topAvoidHeight: window.AvoidArea = data.getWindowAvoidArea(window.AvoidAreaType.TYPE_SYSTEM);
            AppStorage.setOrCreate('topAvoidHeight', this.uiContext.px2vp(topAvoidHeight.topRect.height));
            let bottomAvoidHeight: window.AvoidArea =
              data.getWindowAvoidArea(window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR);
            AppStorage.setOrCreate('bottomAvoidHeight', this.uiContext.px2vp(bottomAvoidHeight.bottomRect.height));
            data.on('avoidAreaChange', this.onAvoidAreaChange);
            if (AppStorage.get('currentWidthBreakpoint') === WidthBreakpoint.WIDTH_SM &&
              (AppStorage.get('currentHeightBreakpoint') === HeightBreakpoint.HEIGHT_MD ||
                AppStorage.get('currentHeightBreakpoint') === HeightBreakpoint.HEIGHT_SM)) {
              // Set top bar height when the application is in small screen.
              AppStorage.setOrCreate('topBarHeight',
                CommonConstants.UTIL_HEIGHTS[1] + this.uiContext!.px2vp(topAvoidHeight.topRect.height));
            } else {
              // Set top bar height when the application is in full screen.
              AppStorage.setOrCreate('topBarHeight',
                CommonConstants.UTIL_HEIGHTS[2] + this.uiContext!.px2vp(topAvoidHeight.topRect.height));
            }
          })
          // ...
      }
      // ...
    }
    ```
  4. Set the height of the top title bar through topBarHeight and its opacity through barOpacity. Set the height of the bottom tab bar through bottomBarHeight and its opacity through barOpacity. Ensure that the title bar and tab bar can be gradually displayed or hidden during swiping. In the Stack component, set the top margin of the list content to topBarHeight. Ensure that the list occupies the remaining height during page swiping.
    ```
    Tabs() {
      TabContent() {
        Stack({ alignContent: Alignment.Top }) {
          Row() {
            Text($r('app.string.app_title'))
              .fontSize($r('app.float.font_size_xl'))
              .fontWeight(CommonConstants.FONT_WEIGHTS[1])
              .height(this.topBarHeight)
              .align(Alignment.Bottom)
              .padding({ bottom: 12 })
          }
          .height(this.topBarHeight)
          .opacity(this.barOpacity)
          // ...
          List({
            space: CommonConstants.LIST_SPACE[0],
            scroller: this.listScroller,
          }) {
            // ...
          }
          .onScrollIndex((start: number) => {
            this.currentIndex = start;
          })
          .margin({ top: this.topBarHeight })
          // ...
        }
        .height('100%')
        .width('100%')
      }
      .tabBar(this.bottomTabBuilder(0))
    
      // ...
    }
    // ...
    .barHeight(this.bottomBarHeight)
    // ...
    ```
  5. On small square screens like the external screen of Pura X or horizontal split screen of bar phones, with the horizontal breakpoint of sm and the vertical breakpoint of sm or md, if the upward swiping offset on the Y-axis is greater than 0 and the fixed areas (top title bar and bottom tab bar) are not completely hidden, gradually reduce the height and opacity of the fixed areas to implement the hiding effect. If the downward swiping offset on the Y-axis is less than 0, no restoration animation is running, and the fixed areas are hidden, gradually restore the height and the opacity of the fixed areas by using an animation.
    ```
    .onScrollFrameBegin((offset: number) => {
      if (this.currentWidthBreakpoint !== WidthBreakpoint.WIDTH_SM ||
        (this.currentHeightBreakpoint !== HeightBreakpoint.HEIGHT_MD &&
          this.currentHeightBreakpoint !== HeightBreakpoint.HEIGHT_SM)) {
        return { offsetRemain: offset };
      }
      if (offset > 0) {
        this.currentYOffset += offset;
      }
      if (offset < 0) {
        this.currentYOffset -= offset;
      }
      this.getUIContext().animateTo({
        duration: 300
      }, () => {
        this.topBarHeight = 0;
        this.bottomBarHeight = 0;
        this.barOpacity = 0;
      });
      return { offsetRemain: offset };
    })
    .onScrollStop(() => {
      setTimeout(() => {
        this.getUIContext().animateTo({
          duration: 300
        }, () => {
          this.bottomBarHeight = 56 + this.bottomAvoidHeight;
          this.topBarHeight = 78 + this.topAvoidHeight;
          this.barOpacity = 1;
          this.currentYOffset = 0;
          this.isHiding = false;
        });
      }, 500);
    });
    ```

#### Circular Screen

Typical devices with circular screens include wearables such as smart watches, featuring instant notifications and lightweight interaction.

Instant notifications: They are almost unrestricted by time and space, facilitating timely alerts for users about relevant messages. Meanwhile, attention should be paid to reducing interference from repeated or irrelevant notifications in specific scenarios, with notification strategies adjusted based on users' actual usage.

Lightweight interaction: Within the same app, smart wearables should leverage their portability to serve as a supplement and an extension of large-screen devices rather than a replacement. In specific design, based on the screen size and usage environment of smart watches, customize streamlined UIs and ensure smooth user experience and convenient operation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/OyAuM7t6QMi21K9iteHyOg/en-us_image_0000002795405656.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0948CD5C0EA121C6F0EA1AA3A521323622435136CE848160798073DB1919EAE)

#### Breakpoint Judgment

| Horizontal/Vertical Breakpoint | Device |
| --- | --- |
| xs for horizontal breakpoints and sm for vertical breakpoints | Smart watches (circular screen) |

Due to the unique screen shape and usage scenarios of circular-screen devices such as smart watches, their interaction modes and UI designs are significantly different from those of regular devices. To ensure consistent user experience and comprehensive adaptation of functions, you are advised to design the UI and logic dedicated to circular-screen devices during development, and create a separate HAP for release and installation.

When developing an app for wearables, you need to change the value of **deviceTypes** in **module.json5** to **wearable** to ensure that the app can be correctly deployed and run on wearables. For details about the capabilities, see [Wear Engine Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wear-engine-kit-guide).

#### Layout Design and Implementation

This section takes the layout design of smart watches as an example to provide a design scheme for circular screens, ensuring complete content layout, enabling simple interactions, and expanding and supplementing the functions of other large-screen devices. The following provides the recommended design scheme and development guide tailored to common development scenarios for smart watches.

When the content to be displayed exceeds a single screen's capacity, adopt horizontal and vertical screen paging as layout strategies, ensuring that users can conveniently and completely view all information. With horizontal screen paging, content is distributed across horizontal pages. Users can browse additional content by swiping left or right, which is particularly suitable for content with larger width. Vertical screen paging allows content to extend across vertical pages. Users can access more information by scrolling up or down, making it ideal for displaying long lists or detailed descriptions. Comprehensively applying these two screen paging methods not only effectively avoids visual clutter caused by content congestion but also enhances the UI aesthetics and user interaction experience, ensuring that each part of the content is displayed clearly and in an orderly manner.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/Q7lNf3kGQaaDEvNAoSwYOw/en-us_image_0000002824005589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=293CDB82F41E5E8C52FFD57FF72AC6469B500546993257B1946430B6D3C1983A)

Horizontal screen paging allows content to extend to the next screen for independent arrangement, preventing information loss at the edges of the circular screen caused by flat content layout.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/sn7gfyNQS1249nchPFYBHQ/en-us_image_0000002824005619.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E02848D354F041813D2ABD2BDD787D3F1B70CE2F82F35D857B7D1499E3A9EA2)

Vertical screen paging expands the vertical space for carrying information on smart watches, enhancing the continuity of information display.

ArkUI provides some arc-shaped components for circular screens. You are advised to prioritize using these adapted components for smart watch UI development. For details about how to develop smart watches, see [Wearable Application Development](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-smartwatch).

| Component | Description |
| --- | --- |
| [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) | The **ArcList** component is an arc-shaped layout container that displays a series of list items. It presents the same type of data in multiple and coherent rows, for example, images or text. |
| [ArcButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton) | The **ArcButton** component represents an arc button specifically designed for circular screens. It offers various button styles, such as emphasized, normal, and warning, tailored for watch UIs. |
| [ArcSlider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-arcslider) | The **ArcSlider** component is designed for circular screens to quickly adjust settings, such as volume and brightness adjustment. |
| [ArcScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-arcscrollbar) | The **ArcScrollBar** component is used with scrollable components, such as [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow). |
| [ArcAlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arc-alphabet-indexer) | The **ArcAlphabetIndexer** component is an arc-shaped component designed for quick navigation through alphabetically sorted items. It can be integrated with container components to quickly locate items within the visible area. |
| [ArcSwiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper) | The **ArcSwiper** component is used to display child components in carousel mode. |
| [ArcListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem) | The **ArcListItem** component is used to display individual child components and must be used in conjunction with [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist). |

Arc-shaped components are supported since API version 18. Updates will be marked with a superscript to indicate their earliest API version.

Smart watches' circular screens require specialized UI considerations, with their unique shape necessitating that the **borderRadius** attribute be set to **50%** for the outermost container.

```
build() {
  Navigation(this.pathStack) {
    // ...
  }
  .backgroundColor(Color.Black)
  .hideTitleBar(true)
  .hideToolBar(true)
  .height('100%')
  .width('100%')
  .borderRadius('50%')
}
```

Content must be centered to ensure proper display on the circular screen, as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/OE8fUiqVSIOUyPqFXo2gVQ/en-us_image_0000002823965597.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=31DD7A0B0018B558401737C7D40B0C8D6F2CC738650BB633DE88644A02897851)

For smooth page transitions on smart watches, use the dedicated **ArcSwiper** component to implement vertical or horizontal swiping, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/4p-03U5XQg24thWW9otYsg/en-us_image_0000002824005613.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1952B0E93EB2405860CF3ECF7E922C74103902C08128E123CFA99948BF5165E)

```
ArcSwiper() {
  CarInformationView()
  CarControlView({ pathStack: this.pathStack })
}
```
