---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/practices-overview-0000001746498066
fileName: practices-overview-0000001746498066
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-28 10:36:31"
---
# Overview

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183620.65846746938116370233252169875177:50001231000000:2800:9860DBAD97073061E082C6FE80816095BBA407894DABDECD421E805C5F02A341.png)

As terminal device forms become increasingly diversified, during the application design, you should ensure that a user interface (UI) can adapt to different screen sizes, screen orientations, and device types. In addition, the multi-device experience continuity needs to be maintained, the multi-device independent design needs to be improved, and the workload and maintenance costs of developers need to be reduced as much as possible. HarmonyOS provides a multi-device-oriented design guide, allowing designers to use a scientific method to minimize the design workload and ensure design consistency. In addition, HarmonyOS provides corresponding technical capabilities to help developers quickly design multi-device applications.

This document summarizes some design methods based on users' historical interaction habits on multiple devices and usage requirements in various scenarios. The design methods include the following parts:

- Basic requirements: Basic experience requirements must be complied with in multi-device application design. If the basic requirements are not met, user experience will be greatly affected.
- Responsive layout: The responsive layout design paradigm for some common UI elements on wide-screen devices is proposed to avoid experience problems caused by simple stretching and zooming.
- Value-added experience: More experience changes can be considered in the multi-device application design to provide value-added experience in proper scenarios.
- Scenario-based design reference: Design suggestions for typical pages in specific vertical scenarios are provided for designers to refer to and select.

#### Basic Requirements

- Navigation adaptation
- Screen orientation adaptation and notch-screen adaptation
- Multi-window adaptation
- Pop-up box adaptation
- Keyboard and mouse adaptation
- Experience evaluation standards

#### Navigation Adaptation

**Bottom navigation and side navigation**

Generally, smartphones and foldable devices use bottom tabs for navigation, while tablets and other wide-screen devices use side tabs or sidebars for navigation. Components provided by HarmonyOS can be called to automatically adapt to the navigation rule.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183620.13049954814497088316848273249521:50001231000000:2800:A86E57134E537E915A30A54E0FF388FB339D8B86475AED7DE2E39F1292942EAB.jpg) |

**Bottom navigation bar adaptation**

The bottom tab, bottom toolbar, bottom text, or bottom floating button in the application on the mobile device needs to be automatically raised to avoid the bottom navigation bar. Scrollable content in an application can be directly displayed under the navigation bar. When the content is scrolled to the bottom, the content needs to be raised to avoid being blocked by the navigation bar at the bottom. Invoke the Harmony components to automatically implement the avoidance specifications of the navigation bar.

On an immersive page, for example, video playback, game-playing, or reading page in full-screen mode, the bottom navigation bar is automatically hidden for more than two seconds. Swiping up from the bottom or down from the top can trigger the bottom navigation bar to be displayed. For details about the navigation bar adaptation specifications and development guide, see [Navigation Bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183620.72370563068748832238671550692360:50001231000000:2800:654919FCA7418CF8B3FCE0E2507514CB6661377BAFC45DCD58F7FD8053CDD46A.png)

#### Screen Orientation Adaptation and Notch-screen Adaptation

Applications designed for smartphones or foldable devices in the folded state usually need to adapt to the portrait layout. The landscape layout needs to be adapted only in some special scenarios, such as landscape games and long videos.

For a foldable device in the unfolded state or a tablet, the application needs to adapt to both landscape and portrait layouts.

It is recommended that the same or similar layout be used for both landscape and portrait modes when the device size ratio is close to 1:1.

When the device aspect ratio is not close to 1:1, different layouts can be used in landscape and portrait modes to provide better user experience. For example, the auxiliary information on the right is automatically displayed after the screen is displayed in landscape mode.

During landscape/portrait orientation adaptation, ensure that the core content or important interaction is not blocked by the notch. If the core content or important interaction is blocked, perform the notch avoidance. Scrollable content or non-core information does not need to avoid the notch. Ensure that blanks on the left and right sides appeared due to notch avoidance are consistent.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183620.99672930690952857678610968410848:50001231000000:2800:EAF1B744C28A51FB3AFF96C36B2F95C3E8B888C284A21005F7811B1E42011E1B.png) |

#### Multi-Window Adaptation

For a phone or a foldable device in the folded state, the application needs to adapt to the vertical floating window and upper-lower split screens. The horizontal floating window needs to be adapted only in some special scenarios, such as landscape games and long videos. For a foldable device in the unfolded state, the application also needs to adapt to upper and lower split screens.

On tablets and wide-screen devices, applications need to adapt to free windows (that is, the window can be dragged to any size). In landscape mode, applications can be displayed in left and right split screens, while in portrait mode, applications can be displayed in upper and lower split screens, and the split-screen ratio can be adjusted freely.

On multi-end devices, picture in picture (PiP) is required in scenarios such as long video playback, live broadcast, online meeting, and calls. For details about the multi-window adaptation specifications, see [Adapting Your App to Multi-Window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-guide).

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183621.81240765276037628286705757229115:50001231000000:2800:3D14DBAD3D3FF1B03F4AB980C024C6E8D85E7BD5EC1664FCFF1EFFC01C199B3D.png) |

#### Dialog Adaptation

You are advised to call the system-provided dialog components to prevent issues with excessive width or height on wide-screen devices.

For custom dialog dimensions, the width should not exceed 400 vp on devices with an 8-column grid or larger. On wide-screen devices, the dialog's physical height should be no more than 1.5 times the height of the same dialog on a smartphone.

#### Keyboard and Mouse Adaptation

Applications on tablets and wide-screen devices require basic mouse and keyboard adaptation. For details about the human-machine interaction requirements and adaptation rules, see [Human-Machine Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-overview-0000001795410269).

#### Experience Evaluation Standards

For details about the basic requirements and evaluation criteria of user experience (UX), see [Application UX Experience Standards](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-overview-0000001760867048).

#### Responsive Layouts

Tabs, search boxes, entry icons, ad images, lists, cards, images, and content modules in an application can be adapted to wide-screen devices through flexible transformation‌, extended layout, repetition layout, orientation layout, grid layout, or waterflow layout, achieving the optimal information volume and comfortable browsing experience.

- Subtab and search box
- Entry icon
- Ad image
- List
- Card
- Large details image
- Content module

#### Subtab and Search Box

For a phone or a foldable device in the folded state, the search box and subtabs are displayed in two rows.

For a foldable device in the unfolded state, a tablet, or a wide-screen device, the subtabs and search box can be displayed in the same row. The length of the search box is automatically adjusted based on the number of subtabs.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183621.66975601984758524526399015717100:50001231000000:2800:F9C9FEA1C2F96A5FEE465C29324ACF7141AB7472EE70143DA3FF4D4E41973D79.png) |

#### Entry Icon

On multi-end devices, it is recommended that the number of entry icons displayed in one row be limited to a certain range. For example, the number of icons in a row on a foldable device or tablet in portrait mode cannot exceed 8, and the number of icons in a row on a tablet in landscape mode cannot exceed 13.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183621.75983880881971256979505806225167:50001231000000:2800:B607AF395128FDEF9084C2562047ECA27C7E3BFF3927C7FC34A5F8B923771621.png) |

#### Ad Image

**Card ad**

For responsive adaptation of card ads on wide-screen devices, it is recommended that an extended layout and scaling transformation be used.

For example, a single ad card displayed on a smartphone can be extended to two ad cards on a foldable device and three on a tablet. It is also recommended that the ad cards adaptively transform based on the physical dimensions of each device—appearing longer on wide-screen devices and taller on narrow-screen devices.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183622.83180709390107407406511997970278:50001231000000:2800:FF29B6EFDCC006882D948E8317008B51D1F10FB357953150E7047EBA08E82EB3.png) |

**Immersive ad**

For audio and video applications, immersive ad effects can be provided for a more immersive entertainment experience.

When immersive ads are used in an application, it is recommended that the background and content elements of an immersive ad be divided into multiple layers, and a longer background image be provided for wide-screen devices, or a background image with a proper height be cropped for devices with different widths through intelligent cropping. Ensure the background image spans the full width of the device without an excessive height. Content elements such as ad images and text are responsively laid out on wide-screen devices.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183622.00884182393988444686506043507068:50001231000000:2800:8B1BAAAE715D5F2D87FDE708B2230EB2DAF0D8A15653E5867C2BE63500AA66AD.png) |

Applications such as financial services and life services often use immersive ad images to create a better marketing atmosphere. An appropriate height must be set for the multi-device immersive ads to prevent the entire ads from being too high and the amount of information on the first screen from being too small due to proportional zoom-in on wide-screen devices.

For foldable devices and tablets in landscape mode, it is recommended that the height of an immersive ad be less than or equal to 0.5 times the screen height. For tablets in portrait mode, it is recommended that the height of an immersive ad be less than or equal to 0.4 times the screen height.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183623.15026626284057110353281866015086:50001231000000:2800:80999B73CFAC868E320B726EB6964068966F8B495D4AA17791985BA748EE2144.png)

#### List

**Repetition layout of a list**

On wide-screen devices, employ the repetition layout to enhance readability and usability, preventing overly simplistic layouts with insufficient information density.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183623.94155787559397096450688477344584:50001231000000:2800:BD9525B5CB35C320FE469DAA91AAC19FA2F43EC96184447D5B36BBDFF8FDD896.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183623.30291635938820853400665674283252:50001231000000:2800:BB50F29DCCEC659FF8F269E803381EA0E3D4CD38255EB09CC892AA7A1EBDC3B8.png)

**Orientation layout of a list**

For a large video or a large image in the list structure, use the orientation layout on a wide-screen device to prevent the video or image from being too large.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183624.20758387239788042014765062965885:50001231000000:2800:1BF31828AD148782E3BC927F4C4409C864BBEB7FE531AFFFCA3F2AAB3980922E.png)

**Changing the list to a waterflow or grid**

You can change the layout from a list to a grid or waterflow to bring a more comfortable value-added reading user experience on wide-screen devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183624.53037897419804415297881351196842:50001231000000:2800:FC2DE5F40282F3773C4AEDC5762639501EE483792BB9DD8AB1268AE1115A8704.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183625.78876509540716368454696458652679:50001231000000:2800:C1E6C55A1C623E02ADE3161136C073BD9F00AC199BA777EF5B1EF148D8E444A6.png)

#### Card

Single-column cards on smartphones adapt to wide-screen devices by switching to a multi-column waterflow or grid layout. This enhances browsing efficiency and provides a visually balanced, user-friendly experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183625.14925929305783506773370092407219:50001231000000:2800:EBB49A4184873DD567A1761D8A2AA189C73D8317742819EA42774B1D27F03C40.png)

#### Large Details Image

On a wide-screen device, large images on a page can be adapted through the extended or orientation layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183626.50338385376781977654203764003890:50001231000000:2800:2069DB682552192F46E8E5F5307926769C1F748535620506B218CB89EBBBBA77.png)

#### Content Module

On a same device, adaptive orientation layout can also be used based on content sizes of modules.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183627.55200331766429582420288695627093:50001231000000:2800:A6E96813A8A4BE00ECED5703CBCD20895334FBB1E19259024EBA3591842BEF2B.png)

#### Value-added Experience

1. Immersive experience: immersive ads, immersive browsing, and immersive video watching
2. Efficient experience: split-view layout, in-application split-screen display, and zooming
3. Lightweight interaction: shallow windows, temporary dual-window display, and touch and hold for preview
4. Follow-up interaction: follow-up pop-up and follow-up input
5. Hover experience: hover adaptation and hover innovation

#### Immersive Experience

**Immersive ad**

For audio and video applications, immersive ads can be used to provide more immersive entertainment experience. For e-commerce shopping, financial management, and life service applications, immersive ads can be used to create a marketing atmosphere. When an immersive ad image is used, its background and content elements must be layered with a layout that adapts responsively to various device screen widths.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183627.14474715312392038873904914355104:50001231000000:2800:25EB4F62E4A2AA29959BE9F60E918AF9CF2BB360F5D57951B82F3C19AED1CE14.png) |

**Immersive browsing**

When browsing content such as news, social information, life services, e-commerce, and office on the details page, users can swipe up to hide the title bar and toolbar, and swipe down or stay for a certain period of time to display the title bar and toolbar again, achieving a more immersive browsing experience.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183627.06790041579214310681178798949904:50001231000000:2800:D6B4F3ACCB8A86F437A5C87421F6754E5C42A4282F5660EA6BD61AF1F51BC5F0.png) |

**Immersive video watching**

For full-screen video playback, you are advised to provide the following two experience modes:

1) Reduce screen rotation. For example, on a foldable device whose screen is close to a square, when a user taps the full-screen playback button, the user needs to avoid interruption of watching experience caused by screen rotation.

2) Reduce the blocking of video content by on-screen comments. For example, when there is a black border on the screen, on-screen comments are displayed on the upper black border. When there is no black border on the screen, on-screen comments are not displayed too much to avoid compromising the video watching experience.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183628.32459307328847398909460801901523:50001231000000:2800:3E9D45770CFDCBB69F8C4C9BAFB728FE077EDA4C58A27C3324A159665E1AE5A6.png) |

#### Efficient Experience

**Split-view Layout**

Devices with an 8-grid or larger screen support the split-view layout, including phones in landscape mode, foldable devices, tablets, and wide-screen devices.

Office, efficiency, and IM applications are suitable for the split-view layout, such as Email, Calendar, Notepad, File Manager, Settings, Messaging, MeeTime, and Contacts in self-developed applications. Some financial and e-commerce shopping pages can be displayed in different columns to improve the usage efficiency on the widescreen.

The split-view layout allows users to click the full-screen button in the application to switch from the split-view layout to the temporary full-screen mode or click the zoom-out button to restore the split-view layout from the temporary full-screen mode.

For details about design specifications for column layouts, see [Responsive Application Architecture](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-structure-0000001748539684).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183628.44421791964752902767028859200782:50001231000000:2800:CAE211B1457590975032F60B9F49C8BADC5B33109C4AC94F235BA3747A8EC8F2.png)

**In-application split-screen mode**

In scenarios such as document editing, reading, shopping, instant messaging, and calling, multiple objects may need to be compared or multiple tasks need to be executed in the collaborative manner.

In such scenarios, you are advised to click the split-screen button on the page to trigger task-based screen splitting. After the split-screen mode is formed, the split-screen button is automatically switched to the full-screen button. Tap the full-screen button to exit the split-screen mode on the other side and return the task where the focus is located to the full-screen mode.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183629.48003947849005555894667391631862:50001231000000:2800:ED1284F12505BF2CFF69A60F6A132F6E04FDA5ADC098182000E60CC8909E5FDD.png)

**Zoom in/out**

For the waterflow or grid layout, the number of columns in the layout can be adjusted though two-finger pinch gestures to meet the needs of users who prioritize efficiency or large image browsing.

It is recommended that users use two fingers to zoom in or out on image viewing and text reading pages, such as news details, web page details, notes, and documents.

For details about the design specifications for zooming in or out with two fingers, see [Human-Machine Interaction - Gestures](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-touchscreen-0000001928273206).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183629.66409016361020977618735750188502:50001231000000:2800:6A1D400D248075B4E5CFF56FD179F02D2CED9C9AE20CE502216ED914108FEF44.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183629.89318201732171300260782913664210:50001231000000:2800:1B29B8938187D6CF49AE91F454C6F63A20F8795615BE8A993A0C8961C666FECA.png)

#### Lightweight Interaction

**Shallow window**

Simple creation, filtering, adding, browsing, or temporary payment, login, and setting pages can be displayed in shallow windows to avoid experience interruption caused by large-scale page redirection on wide-screen devices. Specify the scenarios where semi-modal components need to be called based on application service requirements and select appropriate semi-modal components to achieve shallow window experience. You can use one of the following shallow window styles based on service features.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183629.10419991250331238750450244948589:50001231000000:2800:F978FE3135770F920F4A6509914C2561177C498B9514CD2905CCF45AC88A4CA1.png)

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183629.15895839308281274198346390161735:50001231000000:2800:77951F565C4958768C3953AF007CE70D775CD86BB9DEC3A165C854D6F16BC01F.png) |

**Side panel**

In addition to the shallow window, users can use the side panel to implement lightweight-interaction experience in scenarios such as shopping, image viewing, short video browsing, and long video watching.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183630.62161911397496413348098888847691:50001231000000:2800:1715C8EA4796EB59F3F281316204EFDA33E9F926E67ACF3C9CBAA9A5C806D5C7.png)

**Touch and hold for preview**

The system provides the component capability to implement touch and hold for preview. After the component is connected, users can touch and hold a card such as a video or an attachment to preview the playback or preview details. In addition, common functions can be added to the menu.

For details about the design specifications for the preview menu, see [Human-Machine Interaction - Gestures](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-touchscreen-0000001928273206).

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183630.55813278384055412604223862586249:50001231000000:2800:7654569B0965963AC521A7B4552CC335ACBBACA712D754C9324B79A7F9C94348.png) |

#### Follow-up Interaction

**Follow-up pop-up box**

The screen size of a foldable device in the unfolded state or a tablet is large, and the operation buttons in the pop-up box are not easy to reach. It is recommended that follow-up pop-up boxes be provided for large-sized devices such as foldable devices in the unfolded state and tablets.

The following conditions must be met:

(1) The follow-up pop-up box is applicable only to devices whose width and height are greater than or equal to 8 grids.

(2) Use the follow-up style for the pop-up boxes triggered by clicking the icon or button on the title bar or toolbar at the top or bottom.

(3) By default, the follow-up pop-up box is aligned with the trigger button left and right in the center. If it cannot be aligned with the center, it is aligned near the edge.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183631.32833992241798406601048763937327:50001231000000:2800:33B1ADD72D04AEEAEEDB29C2A60FFF9C781CC8DB1DB2D5648E8478AE209312C5.png)

#### Foldable Device in Semi-Folded State

Foldable devices support the semi-folded state, that is, the user can half-fold a foldable device and make it stand on the desk, to implement hand-free experience. It is suitable for tasks that do not require frequent interaction, such as video calls, video playback, photo taking, and music listening.

In the semi-folded state, the central crease area is challenging to operate, and the displayed content may appear distorted. Therefore, you are advised to avoid placing content in this crease area. It is recommended that the content on the upper half screen avoid 16 vp (3 mm) above the middle line and that on the lower half screen avoid 40 vp (7 mm) below the middle line.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183631.05807810807886822172306916744447:50001231000000:2800:57460AC3638C687B8FC048E0DD0D30A1C95510136C0C5088FB6FFAD7186BDA38.png)

If an operation component such as a dialog or sheet component in an application is triggered on devices in semi-folded state, it is recommended that the interactive component be displayed in the lower half screen. If a component that follows the context, such as a menu, is triggered, it is recommended that the component be displayed in the position of the triggering element. The component height needs to be adapted to the maximum height based on the screen size for devices in semi-folded state.

For details about the high-value scenarios and adaptation specifications of the semi-folded state, see [Semi-Folded State](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-0000002352875141#section183378919119).
