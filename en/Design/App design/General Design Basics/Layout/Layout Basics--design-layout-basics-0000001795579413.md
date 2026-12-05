---
title: "Layout Basics"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-layout-basics-0000001795579413
fileName: design-layout-basics-0000001795579413
lang: en
section: "Design > App design > General Design Basics > Layout"
updated: "2025-10-31 08:47:12"
---
# Layout Basics

UI layouts should not be statically fixed. When the display environment changes such as screen orientation shifts (between landscape and portrait), font size adjustments, or the activation of application split-screen mode, the content layout should adjust promptly to adapt to these changes.

Content can be better adapted to changes in the display environment by leveraging capabilities such as breakpoint systems, grid systems, media queries, adaptive layouts, and responsive layouts. Comprehensive use of basic layout capabilities enables multi-device adaptation for common page structures.

As terminal device forms grow increasingly diverse, application design must account for properties of safe areas and avoid areas, adapting to different screen sizes, orientations, and device types. HarmonyOS was designed for full-scenario and multi-device use from the outset. The system integrates basic capabilities across dimensions such as gestures, fundamental interactions, and visual effects, ensuring highly consistent interaction logic and visual styles across devices, including smartphones, tablets, watches, and IoT devices. This eliminates the need for users to re-adapt to operations and delivers an optimal user experiences.

**Layout integrity**: When a device is folded/unfolded or the screen orientation changes, elements in the application window, such as components, images, and videos, must not suffer from misalignment, truncation, distortion, or blurriness.

**Responsive design**: Avoid using fixed pixels to define UI layouts or element sizes. For whitespace, use flexible layouts or add components like **Blank** to achieve dynamic scaling. Combine media queries with width and height breakpoints for dynamic judgment, and prioritize fluid layouts when defining layouts.

**Mobile-first approach**: Consolidate the device types or breakpoint ranges that the application needs to adapt to, and prioritize adaptation by screen size, starting from the smallest to the largest. First ensure the integrity of content, features, and UI layout on the smallest screens, then gradually extend features and refine adaptations for larger devices. In extreme cases, non-essential features may need to be set aside to preserve the integrity of the minimum viable set on the smallest screens.

#### Window Status

In UX design, layout styles and other aspects need to be adjusted for different device types or different states of the same device type. State awareness (via media query capabilities) provides robust capabilities for listening for changes in media features, including changes in the application display area, screen orientation (portrait/landscape), light/dark modes, and device types. As an underlying system capability, state awareness only requires UX designers to define corresponding design manifestations for different scenarios.

In responsive layout scenarios, the following query types are supported:

#### Device Type

You can query multiple device types, such as smartphones, tablets, PCs, Visions, and watches.

During multi-device design, the layout and components of some special devices need to be specially defined. For example, the visual style of buttons on the vision is different from that of buttons on the tablet. The device query capability can be used to determine the current device and call the components of the corresponding style.

#### Window Width/Height

The width and height of the device screen can be queried. For devices that support free scaling of the application window, the real-time change of the width and height of the application window can also be listened.

The capability of querying screen and window dimensions helps an application determine which current breakpoint and grid it falls into, thereby identifying which changes the application architecture and UI layout need to respond to.

#### Window Status on Foldable Devices

The following queries related to the foldable device window status are supported:

- Folding mode (inner-folding and outer-folding/horizontal and vertical folding)
- Crease area
- Folded state (folded/unfolded)
- Semi-folded state (inner-folding/outer-folding)

#### Landscape/Portrait Mode

Queries for the screen orientation are supported.

#### Virtual Pixel Unit: vp

A virtual pixel is the virtual size (different from the pixel unit of the screen hardware) of a device for an application. vp is a flexible unit that can be used for elements to scale based on different screens to deliver a consistent visual volume. It provides a flexible way to adapt to the display effects on devices with different screen densities.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164706.45968932918080220682264725518095:50001231000000:2800:854F633AD6CB5475646F6F63473B9B0DA79DF9ED897682D66D0CBC4A4B34AB3F.png)

The use of virtual pixels allows UI elements to have a consistent visual volume on devices with different densities.

#### Font Pixel Unit: fp

By default, font pixel (fp) is equivalent to vp. That is, 1 fp = 1 vp. If users select a larger font size in the settings, the actual font size is the virtual pixel size multiplied by the scaling coefficient. That is, 1 fp = 1 vp x scaling coefficient.

#### 8 vp Grid System

You can use 8 vp grids as a basic unit to better plan the size, position, and alignment of elements on the UI to make the layout more hierarchical, orderly, and consistent among devices. Some small components (such as icons) can also be aligned with 4 vp grids.

#### Breakpoint System

Breakpoints are defined based on an application's window width and aspect ratio, divided into several distinct ranges (that is, different breakpoints) across the dimensions of width and aspect ratio. When the window width and aspect ratio change from one breakpoint range to another, different page layout effects can be implemented according to the UX design scheme, for example, adjusting page content from a single-column layout to a dual-column or even triple-column layout, to achieve better display effects.

When an application enters split-screen or multi-window mode, the window size shall refer to the size of the window after split-screen or multi-window activation.

**Design principles**

To enhance cross-scenario user experiences, the continuity of various window changes must be considered. You are advised to comply with the following principles to design the application page layout:

- Principle 1: Use the same page layouts for two windows with similar widths.
- Principle 2: Use tailored layouts for windows with a relatively high aspect ratio, for example, horizontal and square-like windows.

Therefore, the system has designed horizontal and vertical breakpoints to represent different window characteristics, which serve as conditions for determining page layouts and interaction experiences.

- Horizontal breakpoints: Differentiated by the window width, they reflect the actual window width. This impacts the physical space available for user interaction and the visual scope for content viewing.
- Vertical breakpoints: Differentiated by the window's aspect ratio, they indicate the window's relative height proportion, classifying windows as horizontal, square, or vertical.

**Window breakpoints**

The breakpoint system defines several ranges of distinct window configurations. By analyzing a window's width and aspect ratio, an application can determine which breakpoint range the window currently falls into, and trigger the switch to the corresponding application architecture or layout to align with the interaction characteristics of the current window.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164706.61904185060255676368372422338267:50001231000000:2800:04510BE4014F3095C4387140DF44C524CA37B568D641201928EAD9D691F0A46B.png)

#### Grid System

The grid system is a general tool that assists in positioning of components in a layout. It provides the rules for layout and solves the dynamic layout issues of multiple sizes and devices, ensuring consistent layout among different devices. Grids dynamically change with the screen size, window size, and child container size.

**Grid composition**

The grid system consists of three core properties: **Margins**, **Gutters**, and **Columns**.

**Margins**:

Margins are the distances between elements and edges of a window. They determine the overall displayable width of content and control the spatial relationship between elements and the screen's outermost edges. Different margins can be defined based on the size of the window container.

**Gutters**:

Gutters are the spaces between adjacent columns. They control the distance between elements and determine how tightly content is arranged. Different gutters can be defined based on the size of the window container. To achieve a sound visual effect, gutter values are typically no larger than margin values.

**Columns**:

Columns are content placeholders, and their quantity determines the complexity of the content layout. The width of each column is automatically calculated based on the actual window width and the number of columns, provided that margins and gutters comply with specifications. Different window container sizes match different column counts to assist with layout positioning.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164707.97223741159405603615702631059986:50001231000000:2800:FD37EFA7E6288F9FAEE8AAD8D9746C67FAC2D7697AF73027150F43C776C85706.jpg)

**Window grid**

The window grid system is an auxiliary layout positioning tool provided by the system for efficient adaptation of multiple devices. The system automatically matches the number of columns based on the horizontal width of the window container to achieve the optimal content layout.

0 ≤ horizontal vp < 600: 4 columns

600 ≤ horizontal vp < 840: 8 columns

840 ≤ horizontal vp: 12 columns

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164707.46470336962662979647624109458759:50001231000000:2800:FFA716328025A0AAC422387DDAB4463CD8F8446CF72BCC4BAD20080FD254FD97.png)

Specifications:

1. General-purpose: Margin = 16 vp, Gutter = 8 vp, Column = 4; loose: Margin = 16 vp, Gutter = 16 vp, Column= 4
2. Margin = 24 vp, Gutter = 12 vp, Column = 8
3. Margin = 32 vp, Gutter = 16 vp, Column = 12
4. Margin = 32 vp, Gutter = 20 vp, Column = 12

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164708.86004594214806526969355232069532:50001231000000:2800:8046092ED878DB2464B852A9993F3CC723F49962E40B050ECA4905544BF76302.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164708.93609082592695942648053291687984:50001231000000:2800:35BB7E329F2C4EF95E5658E0D7765272CE180611253B68A5ECAA7EB59133D05C.png)

Maximum grid width:

The maximum width is 2220 vp. When a window is continuously widened to more than 2220 vp, the content area in the grid does not change, and the extra area is left blank.

#### System Safe Area

The safe area defines a region where interface content can be fully displayed, ensuring that content within this area will not be clipped or obscured by factors such as hardware cutouts and rounded corners.

#### Smartphone

Based on default layout rules, on smartphones, the UI content must avoid the top status bar, the safe area of the bottom navigation bar, and side margins. When required, space should be reserved for the keyboard. With the integration of safe areas, the interface achieves maximum information display efficiency and presents a seamlessly integrated design.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164709.02456585709487490592079328265087:50001231000000:2800:E19EE39348355F6ABF4A46421B2A48DDE6BF1B2F5BA57CDAA6FCA08CC1888F0F.png)

When multiple windows are present on the screen, such as those with window height ratios of 2:1 or 1:1, and scenarios involving floating windows, users may struggle to clearly see content near the edges of the windows. Therefore, consider centering primary content within each window and avoid overly tight UI layouts.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164709.44094186363668918605535596832564:50001231000000:2800:56C71838707EED509D5C8E710E0F2BAAA4C86155085305651DBF73CC630DD5C3.png)

#### Foldable Device

Other than the top status bar and bottom navigation bar, avoid placing critical information in the hinge area (that is, the crease) of foldable devices to facilitate adaptation to the semi-folded state. For details, see [Semi-Folded State](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-0000002352875141#section183378919119).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164710.94221482536353736279709417254955:50001231000000:2800:87F63D6AE101E58113080FE449F341159AA32E2FCEA389F77A7634D7A8019010.png)

When a foldable device is in the unfolded state with multiple windows open, split-screen layouts should be used to help users grasp key information at a glance and keep core actions easy to access.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164710.45238576847272029025299341664143:50001231000000:2800:F52AE2A450D8C88838452772518B2F1FE304BB152D5458774954C8A78C5008DA.png)

#### Tablet

For basic UI layouts on tablets, avoid the top status bar, the safe area for the bottom navigation bar, and side margins (calculated based on breakpoint rules).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164711.43316567416398991399327639387159:50001231000000:2800:B909BA81D4430F19D24DF89D67951316FBBE07F621ECA33851E6F66739418E39.png)

Additionally, you should take split-screen viewing scenarios in landscape mode into account, specifically window width ratios of 1:2, 1:1, and 2:1.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164711.86811283559378463648437390992792:50001231000000:2800:3FB0BF62FDA7B04C32D159916E6E2A5E424E4D38B907B90FEDEC2EA01FCF5BD2.png)

#### Wearable

Information layouts for wearables should be designed based on the device's screen shape (round or square) and the application's actual content. Beyond horizontal margin avoidance, additional vertical spacing adjustments should be incorporated into different UI architectures. For details, see [Spacing Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/spacing-parameters-0000002202912577).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164712.01469296807444173374925556789854:50001231000000:2800:D7412BFBB69E96458BA83BCE9DECA635324EB1097202C8BF8A36FF578DFD5D57.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164712.50331596147940818281576115987582:50001231000000:2800:BEB5422E71904C300E28877E9EF13D548812CC4482B7702ADCBC6B37262BA0F7.png)

#### HarmonyOS Device Screen Sizes

**Smartphones**

|  |  |  |
| --- | --- | --- |
| **Model** | **Resolution (px)** | **Logical Resolution (vp)** |
| Mate 60 | 1216 × 2688 | 374 × 826 |
| Mate 60 Pro | 1260 × 2720 | 388 × 836 |
| Mate 70 | 1216 × 2688 | 374 × 826 |
| Mate 70 Pro | 1316 × 2832 | 376 × 810 |
| Pura 60 | 1220 × 2700 | 376 × 830 |
| Pura 60 Pro | 1220 × 2700 | 376 × 830 |
| Pura 70 | 1256 × 2760 | 358 × 788 |
| Pura 70 Pro | 1260 × 2844 | 360 × 812 |

**Foldable devices**

|  |  |  |
| --- | --- | --- |
| **Model** | **Resolution (px)** | **Logical Resolution (vp)** |
| Mate X5 | 1080 × 2504 | 346 × 802 |
| Mate X5 (unfolded) | 2224 × 2496 | 712 × 798 |
| Mate XT | 1008 × 2232 | 350 × 776 |
| Mate XT (bi-fold, unfolded) | 2048 × 2232 | 712 × 776 |
| Mate XT (tri-fold, unfolded) | 3184 × 2232 | 1108 × 776 |

**Small foldables**

|  |  |  |
| --- | --- | --- |
| **Model** | **Resolution (px)** | **Logical Resolution (vp)** |
| Pura X | 980 × 980 | 326 × 326 |
| Pura X (unfolded) | 1320 × 2120 | 440 × 706 |

**Tablets**

|  |  |  |
| --- | --- | --- |
| **Model** | **Resolution (px)** | **Logical Resolution (vp)** |
| MatePad | 2560 × 1600 | 1280 × 800 |
| MatePad Pro | 2880 × 1920 | 1440 × 960 |

**PCs**

|  |  |  |
| --- | --- | --- |
| **Model** | **Resolution (px)** | **Logical Resolution (vp)** |
| MateBook Pro | 2080 × 3120 | 1094 × 1642 |
| MateBook Fold | 1648 × 2472 | 916 × 1374 |
| MateBook Fold (unfolded) | 3296 × 2472 | 1832 × 1374 |

**Wearables**

|  |  |  |
| --- | --- | --- |
| **Model** | **Resolution (px)** | **Logical Resolution (vp)** |
| Round watch | 466 × 466 | 233 × 233 |
| Square watch | 408 × 480 | 204 × 240 |
