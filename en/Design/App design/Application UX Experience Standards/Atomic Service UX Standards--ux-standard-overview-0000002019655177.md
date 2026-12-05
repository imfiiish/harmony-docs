---
title: "Atomic Service UX Standards"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-standard-overview-0000002019655177
fileName: ux-standard-overview-0000002019655177
lang: en
section: "Design > App design > Application UX Experience Standards"
updated: "2026-12-02 03:02:16"
---
# Atomic Service UX Standards

#### Overview (Full Testing Scope)

Atomic services and applications are two facets of the HarmonyOS ecosystem. Compared with applications, atomic services are out-of-the-box, lightweight, and efficient. In terms of experience management and control, atomic services focus on smooth access and exiting experience with the top and bottom navigation areas clearly displayed. The automatic testing of atomic services involves application UX standards for general devices, large-screen devices, foldables, and PCs. The full indicators are listed as follows.

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Standard Type | Standard Subtype | Standard No. | Standard Name | Standard Description | Mandatory or Optional |
| Application UX standards for general devices | [Basic Experience](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-general-0000001760708152#section11938161416124) | 2.1.1.1 | System back operation | All interfaces respond to the back operation of the system. The back/close/cancel button is displayed on all full-screen interfaces. | Mandatory |
| 2.1.2.1 | Basic layout requirements | The application can be displayed properly on devices with different screen sizes. | Mandatory |  |  |
| 2.1.2.2 | Notch area adaptation | The UI layout adapts to the camera notch area. | Mandatory |  |  |
| 2.1.2.3 | Element alignment | Element alignment | Recommended |  |  |
| 2.1.2.4 | Text alignment | Chinese and English text alignment | Recommended |  |  |
| 2.1.2.5 | Interface whitespace ratio | The application meets the whitespace requirement. | Recommended |  |  |
| 2.1.2.6 | Element graphic balance | Element graphic balance | Recommended |  |  |
| 2.1.2.7 | Interface visual balance | Interface visual balance | Recommended |  |  |
| 2.1.2.8 | Reasonable depth hierarchy | Widget/Component background brightness hierarchy | Recommended |  |  |
| 2.1.2.9 | Reasonable flat hierarchy | Flat hierarchy | Recommended |  |  |
| 2.1.2.10 | Clear grouping leads | Clear grouping leads | Recommended |  |  |
| 2.1.2.11 | Grouped elements as a whole | Grouped elements as a whole | Recommended |  |  |
| 2.1.2.12 | Regularity of element layout | Regularity of element layout | Recommended |  |  |
| 2.1.2.13 | Regularity of interface layout | Regularity of interface layout | Recommended |  |  |
| 2.1.3.1 | No conflicts between custom gestures and system gestures | Custom gestures of an application or an atomic service do not conflict with system gestures. | Mandatory |  |  |
| 2.1.3.2 | Typical gesture duration design | Design typical gestures used by an application or an atomic service with an appropriate trigger duration. | Mandatory |  |  |
| 2.1.3.3 | Interactive target | The interactive target must be greater than or equal to 40 vp x 40 vp. | Mandatory |  |  |
| 2.1.4.1 | Color contrast | The colors used in an application or an atomic service must meet the minimum contrast requirements. | Mandatory |  |  |
| 2.1.4.2 | Font size | The font size of an application or an atomic service must meet the minimum font size requirements. | Mandatory |  |  |
| 2.1.4.3.1 | Application icon | Application icon resources must be layered and the size must meet the following requirements: | Mandatory |  |  |
| 2.1.4.3.2 | UI icon | The size of an application/atomic service UI icon must meet the minimum size requirements. | Mandatory |  |  |
| 2.1.4.3.3 | Icon clarity | Clarity of application/atomic service icons | Mandatory |  |  |
| 2.1.5.1.1 | Hierarchical transition | The hierarchical page transition is subject to the left-right displacement mode. | Strongly recommended |  |  |
| 2.1.5.1.2 | Search transition | The search transition is implemented by leveraging shared elements. | Strongly recommended |  |  |
| 2.1.5.1.3 | New transition | The new page transition is subject to the up-down displacement mode. | Recommended |  |  |
| 2.1.5.1.4 | Editing transition | The editing page transition is subject to the fade-in and fade-out motion mode. | Recommended |  |  |
| 2.1.5.1.5 | Shared element transition | It is applicable to the scenarios involving elements that persist before and after the transition. | Strongly recommended |  |  |
| 2.1.5.1.6 | Orderly element transition | For the layout with components arranged in groups, different delays are set for each component group during transition to offer an experience of orderly dynamic arrangement. | Recommended |  |  |
| 2.1.5.2.1 | No missing animations | Transition animation inspection must be performed. | Mandatory |  |  |
| 2.1.5.2.2 | Minimum transition animation duration | The duration of the transition animation on the full-screen page meets the requirements. | Mandatory |  |  |
| 2.1.5.3.1 | Launch page animation duration | The launch page with content is displayed in full screen for less than or equal to 3s. | Strongly recommended |  |  |
| 2.1.5.3.2 | Consistency between the swiping feedback animations and swiping gestures | Consistency between the swiping feedback animations and swiping gestures | Mandatory |  |  |
| 2.1.5.3.3 | Consistency between the overscroll feedback animations and overscroll gestures | When an interface is swiped to its edges, a feedback animation is displayed. | Recommended |  |  |
| 2.1.5.3.4 | Consistency of the deceleration animations and gesture release | The deceleration animations of gesture release must be verified. | Mandatory |  |  |
| [System Features](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-general-0000001760708152#section15603108141517) | 2.2.1 | Bottom navigation bar adaptation | The UI layout adapts to the navigation bar at the bottom. | Mandatory |  |
| 2.2.2 | Notification | The application/atomic service notification design must comply with notification specifications. | Mandatory if involved |  |  |
| 2.2.3 | Live view | The live view notification style must comply with the design specifications. | Mandatory |  |  |
| 2.2.4.1 | Floating window adaptation | The application can run in floating window mode. | Mandatory |  |  |
| 2.2.4.2 | Split-screen adaptation | The application can run in vertical and horizontal split-screen modes. | Mandatory |  |  |
| 2.2.5 | Dark mode | The application must support the dark mode. | Mandatory |  |  |
| 2.2.6 | Status bar | The application must be adapted to the status bar for display. | Mandatory |  |  |
| Application UX standards for large-screen devices | [Function Integrity](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-large-screen-0000001807707561#section12976125418475) | 3.1.1 | Screen orientation adaptation | Screen orientation adaptation verification | Mandatory |
| 3.1.2 | Multi-window adaptation | Multi-window adaptation verification | Mandatory |  |  |
| [Reasonable and Visually Appealing Layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-large-screen-0000001807707561#section146787220496) | 3.2.1.1 | Basic layout requirements (large-screen devices) | The UI layout is displayed properly in all forms of foldables. | Mandatory |  |
| 3.2.1.2 | Moderately sized icon and font | The size of font and icons on foldables meet the requirements. | Mandatory |  |  |
| 3.2.1.3 | Moderately sized dialog boxes | The height of dialog boxes on unfolded foldables meets the requirements. | Mandatory |  |  |
| 3.2.1.4 | Appropriate information density for grid images | The proportion of the grid image component meets the requirements. | Mandatory |  |  |
| 3.2.1.5 | Appropriate information density for ad images | The proportion of the ad image component meets the requirements. | Mandatory |  |  |
| 3.2.1.6 | Appropriate information density in the upper-lower text-image structure | The amount of information in the upper-lower text-image structure meets the requirements. | Mandatory |  |  |
| 3.2.1.7 | Single-line text | Check the number of characters in a single line. | Recommended |  |  |
| 3.2.1.8 | Moderate margin | The left and right margins of the app or atomic service meet the requirements. | Mandatory |  |  |
| 3.2.1.9 | Efficiency-oriented layout | The efficiency-oriented application/atomic service must employ the split-view layout. | Recommended |  |  |
| 3.2.1.10 | Browse-oriented layout | The browse-oriented application/atomic service must employ the layouts such as grid and waterfall. | Recommended |  |  |
| 3.2.2.1 | Layout innovation | The UI layout on foldables should be innovated for better visual effects. | Recommended |  |  |
| 3.2.2.2 | Side navigation bar | When the application window width is greater than or equal to 840 vp, use a side navigation bar instead of a bottom navigation bar. | Recommended |  |  |
| [Easy Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-large-screen-0000001807707561#section192433105012) | 3.3.1.1 | Easy-to-tap button | Buttons should be placed away from areas that are difficult to interact. | Recommended |  |
| 3.3.1.2 | Easy-to-use keyboard | Keys on the keyboard should be placed away from areas that are difficult to interact. | Recommended |  |  |
| 3.3.1.3 | Easy-to-operate dialog box | Easy-to-operate dialog box | Recommended |  |  |
| 3.3.2.1 | Temporary floating window | A temporary floating window must be called for a temporary task that requires cross-application or cross-instance redirection started in an application. | Recommended |  |  |
| 3.3.2.2 | Temporary dual-window display | Temporary dual-window mode must be enabled for temporary auxiliary tasks started in an application. | Recommended |  |  |
| [Mouse, Touchpad, and Keyboard Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-large-screen-0000001807707561#section65561444209) | 3.4.1 | Interactive component responsive to cursor hovering | The corresponding visual feedback must be provided when the cursor hovers over an interactive component of an application or atomic service. | Mandatory |  |
| 3.4.2 | Single-object selection | The mouse or touchpad can be used to select the objects that support the selected state on the interface. | Mandatory |  |  |
| 3.4.3 | Multi-object box selection | The box selection operation can be performed to select multiple objects. | Mandatory |  |  |
| 3.4.4 | Multi-object continuous selection | The continuous selection operation can be performed to select multiple objects. | Mandatory |  |  |
| 3.4.5 | Multi-object click/tap selection | The click/tap selection operation can be performed to select multiple objects. | Mandatory |  |  |
| 3.4.6 | Object click/tap | For a clickable/tappable component on the application UI, the corresponding function is triggered by clicking/tapping using the cursor. | Mandatory |  |  |
| 3.4.7 | Page content scrolling | When the content to be displayed exceeds the application window, scrolling is allowed to browse the content that is not displayed. | Mandatory |  |  |
| 3.4.8 | Text selection | Multiple texts can be selected in the text content area. | Mandatory |  |  |
| 3.4.9 | Rotation | The mouse or touchpad can be used to rotate the objects that support rotation on the interface. | Recommended |  |  |
| 3.4.10 | Zoom | The mouse or touchpad can be used to zoom in/out the objects that support zooming on the interface. | Mandatory |  |  |
| 3.4.11 | Drag and drop | The mouse or touchpad can be used to drag the draggable objects on the interface. | Mandatory |  |  |
| 3.4.12 | Context menu display | For an object that supports displaying a context menu on the interface, the context menu can be opened using a mouse or a touchpad. | Mandatory |  |  |
| 3.4.13 | External keyboard input | The application must support text typing using an external keyboard. | Mandatory |  |  |
| 3.4.14 | Full keyboard operations | Main task flows in the application/atomic service must support keyboard focus navigation. | Mandatory |  |  |
| 3.4.15 | Common shortcut keys for frequently used functions | The common shortcut keys for frequently used functions can be used normally. | Mandatory |  |  |
| Application UX standards for foldables | [Basic Experience](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-foldable-screen-0000001807866557#section1519516555910) | 4.1 | Application continuity during folding status changes | Application/atomic service continuity experience must be ensured during folding status changes. | Mandatory if involved |
| 4.2 | Smooth folding status changes | Animations must be provided for the application/atomic service during device folding status changes to ensure smooth user experience. | Recommended |  |  |
| 4.3 | Semi-folded state adaptation | The UI layout of an application or atomic service meets the requirements on foldables in the semi-folded state. | Recommended |  |  |
| 4.4 | Crease avoidance | The application or atomic service must implement crease avoidance adaptation on foldables in the semi-folded state. | Recommended |  |  |
| Application UX standards for PCs | [Window Responsiveness](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-2in1-0000001777895636#section4545182215262) | 5.1.1 | Window-based running | The application/atomic service can run in windows. | Recommended |
| 5.1.2 | Window state transition | The application/atomic service supports window state transitions via the window controller. | Recommended |  |  |
| 5.1.3 | Window size adjustment | The application/atomic service allows users to adjust the window size within a specific range. | Recommended |  |  |
| 5.1.4 | Split-screen display and window display ratio adjustment | The application/atomic service must support split-screen display and window display ratio adjustment. | Recommended |  |  |
| 5.1.5 | Window content status retaining | The content remains unchanged during application/atomic service window adjustment. | Mandatory if involved |  |  |
| Atomic service UX standards | [Feature Experience](#EN-US_TOPIC_0000002019655177__section392114613448) | 7.1.1 | Icon design specifications | For details, see the following table. | Mandatory |
| 7.1.2 | No custom animations available during the atomic service launch | For details, see the following table. | Mandatory |  |  |
| 7.1.3 | Launch without splash screen ads or in-your-face ads | For details, see the following table. | Mandatory |  |  |
| 7.1.4 | Uninterrupted exit | For details, see the following table. | Mandatory |  |  |
| 7.1.5 | Top navigation bar | For details, see the following table. | Mandatory |  |  |
| 7.1.6 | Atomic service capsule | For details, see the following table. | Mandatory |  |  |
| 7.1.7 | Bottom navigation bar | For details, see the following table. | Mandatory |  |  |
| 7.1.8 | Immersive design | For details, see the following table. | Recommended |  |  |
| 7.1.9 | No extra loading or transition animations during basic transition | For details, see the following table. | Recommended |  |  |

#### Feature Experience

7.1.1 Icon Design Specifications

|  |  |  |
| --- | --- | --- |
| Standard No. | 7.1.1 | Icon design specifications |
| Standard Description | 1. Atomic service icons inherit the design language system of HarmonyOS and are obviously different from application icons. On an atomic service icon, the inner circle indicates completeness and independence, and the outer decorative line indicates the precise control, universal coordination, and seamless hopping features. 2. To generate an atomic service icon through the atomic service icon tool (see [Generating Atomic Service Icons](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-icon-generation)), a static image with the size of 1024 px × 1024 px must be uploaded (see the design specifications described in [Icon](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-overview-0000001900384976#section158386422413)). 3. Avoid using pure white or black as the outer circumference line of an atomic service icon. Otherwise, it cannot be clearly identified on the pure white or pure black UI background. When the center circle background is pure white or pure black, a stroke must be added to the circle to ensure that the outer line of the icon's center circle is clearly visible. |  |
| Test Method | Standard icons must meet the following requirements: (1) The inner round and dot-shaped outlines must comply with the decoration features of the atomic service. (2) The generated atomic service icons are in PNG format. (3) The generated atomic service icon is clear and undistorted without jaggies in the black or white background. (4) The size of an icon in the atomic service project file must be 512 x 512 px. (5) When releasing an atomic service in AppGallery Connect, ensure that the icon uploaded on the [App information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-harmonyos-releaseservice-0000001946273965#section94111352985) page meets the requirements. |  |
| Determination Criteria | Icon display requirements must be met in all atomic service icon display scenarios. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Generating Atomic Service Icons](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-icon-generation). |  |

7.1.2 No Custom Animations Available During the Atomic Service Launch

| Standard No. | 7.1.2 | No custom animations available during the atomic service launch |
| --- | --- | --- |
| Standard Description |  | The platform provides system native launch animations for atomic services. Other custom loading animations cannot be used together with the native animations. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/UN9sD4FDT-aVICvpr46hQw/en-us_image_0000002282841718.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=17EC8B4F93180E2D8BF1A7D53ADD6844903FCFE9215F3841E01E949644CA2F4F) Recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/T2M-cXadSKSNYO5N6xjWZg/en-us_image_0000002317331157.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=39D24FFFDE1815798BC43397B50E42C12923CDC942939F6EC9163B754C953638) Not recommended (using non-system native animations) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/yCpBeQ2TT2CrxeVCrGtNhQ/en-us_image_0000002317378033.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=B184EF106E0C4040528DD8266BE8B9AB7A162173497C82F00C44C6566802DEEF) Not recommended (adding other loading animations to the native animations) |
| Test Method | Launch the atomic service and check whether there is any custom loading animation other than the system loading animation. |  |
| Determination Criteria | When users access an atomic service, the launch is initiated with the native launch animation displayed. Once the animation completes, the home page is presented directly, without any additional animations. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

7.1.3 Launch Without Splash Screen Ads or In-your-face Ads

| Standard No. | 7.1.3 | Launch without splash screen ads or in-your-face ads |
| --- | --- | --- |
| Standard Description |  | No splash page is displayed when users open an atomic service through the atomic service icon, service widget, or scenario calling. Unless initiated by users, in-your-face dialog boxes (except system privacy reminders) should be avoided to prevent disrupting the user experience. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/ylXM9UNiTzSIe90k3UI3uQ/en-us_image_0000002179832513.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=89061F22F81A5F23E91AB4A73AE4776643082E679161591D0222366A17BC3D3A) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/CuWlPFa7Rl61RBUcYn3XwQ/en-us_image_0000002144475232.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCB8D863C00664AEDBF661B6CC9E0C2DC8344FD7CFF8CDEB5457209498B7BE07) Recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/KbN80kZAT0iU-rM7kScCwQ/en-us_image_0000002144633188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=5515C41E1612D56C0C92154B45798484F5E3BD49CD52FE0A66CE56006F8BAD81) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/uztLC4KXTv-pIZt_Ap15pw/en-us_image_0000002179914233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC8D8A3936698C93DEB1C574D3D3829A0B0AA83BE80E44930FD8B3449EA4672B) Not recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/BGkLkS3LQMShj5DSEiG-qw/en-us_image_0000002179832529.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAE4080CE3173FDD03C7B622289618EA9B3C1FA81308863A66D852D6AF717836) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/3u0Sj2tNR2mfT-aib3i1bA/en-us_image_0000002144475220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FD34F2D38EFCE7BE257F68EE1449D358D889982DADFEBCB4960BF1E57F2CDE0) Not recommended |
| Test Method | Launch the atomic service. The home page is displayed after the atomic service system is loaded. |  |
| Determination Criteria | After the atomic service is loaded, the home page is displayed without interference from ads such as splash ads and pop-up ads. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details about the styles of bottom floating windows, see [InterstitialDialogAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-interstitialdialogaction). For others, follow the design rules. |  |

7.1.4 Uninterrupted Exit

| Standard No. | 7.1.4 | Uninterrupted exit |
| --- | --- | --- |
| Standard Description | The system back gesture can be used to close the atomic service or return to the previous interface, during which the user behavior cannot be interrupted by means of a second dialog box. |  |
|  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/lFIbz3bPS6qF8AFyuL4JzQ/en-us_image_0000002144633200.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=80C3E13D1246BE0ECA2D1912C83BC388AE63AFBF0D9756780C54D181FFA4DC96) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/pjzjwsG8Qb6U4vHyIlip2A/en-us_image_0000002144475212.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=794B36830C75AF6616DA316E0A8FCF2B18E04602E67DEE6191C3F35C6A1795DE) Not recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/yvhd4XqRSBKjkozOrxgSww/en-us_image_0000002179832545.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AF12C3EBD60BCD487815A9B91EB20A1D53B9E0AF2725E084FB825EDF5F77B63) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/h4PyD9FSRDymQV0kJBs2UQ/en-us_image_0000002144475204.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=99E704F2F30687330673E90E23EFA9241F6A4FE77448EBB4004555A54232F44C) Not recommended |
| Test Method | Launch an atomic service, swipe back within the atomic service, and check the response effect. |  |
| Determination Criteria | The design complies with lightweight and efficient specifications of atomic services. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

7.1.5 Top Navigation Bar

|  |  |  |
| --- | --- | --- |
| Standard No. | 7.1.5 | Top navigation bar |
| Standard Description |  | To design a top navigation bar, it is recommended that you directly call the [AtomicServiceNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicenavigation) component provided by atomic services. If you choose to design the navigation style by yourself, comply with the following rules: (1) (Mandatory) To ensure that the top navigation bar is concise and clear, a maximum of two elements (including text, icons, and function operation components) can be displayed in the level-1 title bar, and a maximum of three elements can be displayed in areas outside the level-1 title bar. Properly use the top space and avoid using double-line vertical titles. To meet the top banner operational requirements, the title elements on the level-1 title bar are not forcibly displayed. (2) (Mandatory) Properly set the height of the title bar (greater than or equal to 44 vp) to avoid overlapping between the atomic service capsule and the title bar or the content at the bottom. (3) (Mandatory) To ensure that the information on the left and right of the title bar is symmetrical, the title elements must be aligned with the horizontal center of the atomic service capsule. (4) (Mandatory) If there is only one element in the title bar, ensure that the element is left-aligned. The distance between the first element on the left of the smartphone and the left screen edge cannot exceed 16 vp (16 vp is recommended). The distance between the first element on the left of the foldable device and the left screen edge cannot exceed 24 vp (24 vp is recommended). The distance between the first element on the left of the tablet and the left screen edge cannot exceed 32 vp (32 vp is recommended). (5) (Recommended) Properly set the font size of the title text. It is recommended that the level-1 title be in bold with the default font size greater than or equal to 20 fp, and the default font size of non-level-1 titles be greater than or equal to 18 fp. (6) (Mandatory) The relationship between level-1 and non-level-1 pages should be clear,. The **Back** or **Close** button must be designed on the title bar of non-level-1 pages. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/52kUi7uPT0OKOFBqgR8IyA/en-us_image_0000002144633212.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D3C5B8C859D3D0FCDAADE42596B0E9AB12A1BC93A6ABDA400B9AD971501F3AD) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/8tWeEYmNQvWYCzkrwSiy_g/en-us_image_0000002179914221.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=87FEE63216384D670BC46E8283DB08EE213A8451D585EB53B03030EDBD7297F4) Recommended (title bar with the proper height) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/GgdnOHpqQ0-zmpuLM4BVjg/en-us_image_0000002179832549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAB152EF29FF5863672EC1C389E36FD57AF9E19FFE067D8C1892D1E7AE7FEBEE) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/-JbSFNoXSLuNsHYjTGHsxw/en-us_image_0000002144475188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A21517873C2573A8D522B5C0B3EB6C2283A9BB285C59363E80911EA5921C25E) Not recommended (title bar with the excessively low height) |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/OjDINeyjTeO1Zux_OKfwrQ/en-us_image_0000002144633220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=914D7B71D2B8E858804F1669B1BF4B97877DE916A7E92E4C19CCE5757D812AFE) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/k8SZJcLARkmn4Ke5tcMJoQ/en-us_image_0000002179914181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D46E4AC698FB6955A629E7E481CEFD587AF14B1FE07C90630B7244143C53C2A) Recommended (level-1 title bar with moderate number of elements displayed) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/rGdMajrTT6mNlELgDWXQWQ/en-us_image_0000002179832565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=1789D87FBF69F661A9FD464F98C6C3714EBCA866CE05CC39532AF8AEF2E5AFE1) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/vMkzactMSuqy9966v-9kww/en-us_image_0000002144475180.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=03CD3B39BD1A9F558B74B79E10B5655B015547008725CDCB0D826FB3A5ECF1DA) Not recommended (level-1 title bar with too many elements displayed) |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/RRqrjtkYQhiuxBLVeTAXVA/en-us_image_0000002144633252.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=6640A65740929A183C6742CB5E0EBFCA9757234C00375FB5984EC7E5189D8800) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/W9CTBzbSRQONPyP2HbpVGQ/en-us_image_0000002179914205.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0B52635971F26E6E9FDAF58F787C1A6D65CCDD2B31686545D9208C8AA81BF1E) Recommended (aligning the title with the horizontal center of the capsule) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/9BX6raWgQo-Hf4bPcZBFXw/en-us_image_0000002179832573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F17BC91D130068AE7D07D8B04E4BDEF630B70321708ED5D256D7922B9D45075) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/EIG7sfRSQdm6Fo9sGg2Mrg/en-us_image_0000002179914169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=A22129F992C0930B47595EFC4C285667711F8381189D75C0541E874B49D170D9) Not recommended (title element above the horizontal center of the capsule) |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/VFrKeY3fSRmhtGDlEbqe2Q/en-us_image_0000002144633264.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1ED65171D640815BEB243B28B6ACA3F6FC89BB15A760383A010896D620E74AB) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/cWgXkugGSvaQ3p2QA4lkgg/en-us_image_0000002179914217.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=36EDC580DA3B5C7C2219BFF6B534D6D63020AF728B44584E5F966F158F77BCAA) Recommended (left-aligned single-element title) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/1cS5t11YSmKAXsjaclXJfg/en-us_image_0000002179832581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=45B73E77B11ECA1103F7647A68566777D090677A146F94816D0C5CC472E8A8DF) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/Y1JG9vgsRQ-BK9PXVCpg_A/en-us_image_0000002144475216.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=67B32E51B8102B231FC1D99B5229C19E22C32574F12815EF701B066A8014A243) Not recommended (single-element title without left alignment) |  |
| Test Method | Launch the atomic service and check the navigation bar on the top of each page. |  |
| Determination Criteria | The information composition, display height, title font size, and title display position of a top navigation bar meet the atomic service specifications. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [AtomicServiceNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicenavigation). |  |

7.1.6 Atomic Service Capsule (Menubar)

|  |  |  |
| --- | --- | --- |
| Standard No. | 7.1.6 | Atomic service capsule (menubar) |
| Standard Description |  | When the atomic service capsule is displayed in static mode or on the first screen, there is no text information or function component blocked in the capsule area, and there is no interactive target conflicts. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/6rPOpIiSQ5ulD8ZMWlWLeg/en-us_image_0000002144633268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC6C37F2B702EA2C69214FA592C13253FDEF9F8FF668FD5420A035ED8BBDB286) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/MWWvKJKeR5iLRk__Q1V40Q/en-us_image_0000002179914177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7C27C48BE717051A910A77B780843A6EBCCB8C3D633A695E7B9F13D987FA13F) Recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/9p4mUL57T56YswvxnsS69w/en-us_image_0000002179832585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4D75FBCF8C1C6097C6051913A33B40F5F3A1A2D3D5DB261483D4B35CF3CDFE3) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/V8u_MHhxRvOifViwWteMwQ/en-us_image_0000002144475160.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B9EA29BE6D127E91ADCFDE5FF4BE69A338CB1D31CFCA4D491F6E40DBF778E0F) Not recommended (interactive target conflict) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/9wznb8kBSIO1c2pnV_F8jA/en-us_image_0000002144633280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=13EE8F9146DA22C63B1FE95FB02D048B4ED46058DA0AC63E17E77B71E614F0FE) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/iPYmEcFmTVSBIqp-Hb9wPw/en-us_image_0000002179914225.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=38955ABEE43A3CC623A0EDBFDE2E746B2346E0C9AE84130A4EA7049701D285D7) Not recommended (information blocked due to the excessively low title bar) |
| Test Method | Verify that there is no text information or function component blocked in the capsule area, and there is no interactive target conflicts when the atomic service capsule is displayed in static mode or on the first screen. |  |
| Determination Criteria | Except in full-screen modal pop-up window scenarios, ensure that the atomic service capsule is clearly visible and operable in static mode or on the first screen. No text information or function components within the capsule area should be obscured, and there should be no interactive target conflicts. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

7.1.7 Bottom Navigation Bar

|  |  |  |
| --- | --- | --- |
| Standard No. | 7.1.7 | Bottom navigation bar |
| Standard Description |  | To design a bottom navigation bar (tab bar), it is recommended that you directly call the [AtomicServiceTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicetabs) component provided by atomic services. If you choose to design the navigation style by yourself, ensure that the navigation is simple and clear and complies with the following rules: (1) Design bottom tabs ranging from two to five. (2) Properly set the height of the bottom tab bar (for smartphones and foldables only). Given the fixed height (28 vp) of the navigation bar, the tab bar height should range from 40 vp to 70 vp. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/uZt2rYrhQMGLCqKUm4WrSg/en-us_image_0000002179832597.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FC80BDDD443763F842331F5EEA31F1ADF7430ED6FF3A20367CD8CE1EF63BCE2) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/qs_72PixSRCteTHUq5zMEQ/en-us_image_0000002144475152.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=F62201766811E655080F60A46F38F839907218B90B2C4AA461FD4CECE6D69376) Recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/A9bo7LAgTBKbEiQlcwIV5Q/en-us_image_0000002144633288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB4C894053B6DD2C90EF86C57F5BF7B6ADFA18579D12ACE6AE3460E2B3D295ED) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/c457Di-KTeSGsaaqn7hmsQ/en-us_image_0000002179914161.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=537FA16A57318A0A83FD00A5823A403D41E8372668BE0DBAAAF7751EC7182A28) Not recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/_U2BCdLbS56ExhNlch9hAg/en-us_image_0000002145955510.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B2D4A40013E0FCA95CD92E77851B3F29A053256A26294A122F38ED1C81023D5) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/Y41FWUBJTI-Cu2Zk_0bTgA/en-us_image_0000002179914133.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F39DB831C007DD79446A93AF756189367E2FA9B815998F9166A31D9C4CBB79E) Not recommended |
| Test Method | Launch the atomic service and check the bottom tab bar. |  |
| Determination Criteria | The height of the bottom tab bar, the number of tabs, and the spacing between the navigation bar and the tab bar meet the atomic service specifications. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [AtomicServiceTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicetabs). |  |

7.1.8 Immersive Design

|  |  |  |
| --- | --- | --- |
| Standard No. | 7.1.8 | Immersive design |
| Standard Description |  | The top title bar of the atomic service employs the immersive and integrated design. (1) Avoid a high color contrast between the title bar's background color and the service's background color (including the background color of the status bar) to ensure a smooth and natural visual transition. (2) When designing the title bar to be integrated with the background, make sure that the information displayed on the title bar remains clear and legible. The contrast ratio between the font and the background must be greater than or equal to 3:1. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/CPHYSJVoTSSHCpori_Rntg/en-us_image_0000002144633292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=610E47017EBB1C681DF6996D6E7FB8725DB3BC160324A1D8689460E006E706F8) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/SPGayeSXQXiLti4C9kVK5g/en-us_image_0000002144475140.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=C38FCA0DDF393E6DBF10738C7FEB3291A1E66AE0D88CECDFF1605F22858664CF) Recommended | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/5zzBjaobQLic3-EoK93Btw/en-us_image_0000002179832605.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4DACB052032B1838FD3B5BCF257DE66C58FBE5F4143050694C97428062BB520) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/ELMtSmqESsqMy-qusDN7Tg/en-us_image_0000002144633164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1526D46441E0B0F9A071915D2F80399D36F0A4EB8EFD7F6EB8A0A61CC02969A) Not recommended (too many background color blocks) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/QLIyAQI7SveyvlAucC_PeQ/en-us_image_0000002144633296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F7F4A3F7EE557B07191D5C425B9D41AD6C7A7634C3DC1A49550276335D91D07) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/SetKKKPFRn-Acl__plqg1Q/en-us_image_0000002179914241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=0046A98F5E0FA6B90B05C9909D42C483E81E8F52EB180A2F23B733F1D5B6C3DD) Not recommended (illegible information on the title bar) |
| Test Method | Launch the atomic service and check the immersive effect of the background color of the title bar. |  |
| Determination Criteria | All top title bars of the atomic service employ the immersive and integrated design. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | Design rules |  |

7.1.9 No Extra Loading Transition Animations During Basic Transition

|  |  |  |
| --- | --- | --- |
| Standard No. | 7.1.9 | No extra loading transition animations during basic transition |
| Standard Description | Ensure seamless and undisturbed transitions between level-1 and level-2 pages within an atomic service, with interface redirection adhering to the atomic service animation standards, eliminating the need for displaying animation or text loading prompts during the transition. The animation design must meet the following requirements: (1) The parent-child interface transition is smooth, during which no extra animation or text loading prompts are displayed. (2) The transition in search, interface creation, and editing scenarios is smooth, during which no extra animation or text loading prompts are displayed. (3) The transition is smooth when a widget (list, grid, button, image, or video) is opened, during which no extra animation or text loading prompts are displayed. (4) The left and right interfaces can be smoothly swiped, during which no extra animation or text loading prompts are displayed. |  |
| Test Method | Check the transition effect between the level-1 and level-2 interfaces of the atomic service. |  |
| Determination Criteria | The design complies with the loading status specifications of atomic services. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Smartphones, foldables, tablets, and PCs |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Transition Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation). |  |
