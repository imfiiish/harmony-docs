---
title: "Foldable Computer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-pc-0000002322600098
fileName: foldable-pc-0000002322600098
lang: en
section: "Design > App design > Device Design > Computer"
updated: "2026-02-13 07:50:14"
---
# Foldable Computer

#### Design Overview

Foldable computers are designed around the core concept of being immersive, flexible, smooth, and intuitive. They combine foldable screen hardware with multi-modal interaction needs, focusing on transformation across forms, application adaptation, interaction input, and system animation performance. UX guidelines and specifications are provided to help designers and developers deliver a consistent, efficient user experience in all scenarios.

#### Design Principles

**Immersive and seamless**

Leverage the unique advantages of foldable screens to deliver a seamless, continuous, and open interaction experience in both unfolded and folded states. Expand interface space for multidimensional content, allowing users to feel the seamless fusion of technology and design.

**Unified and consistent**

While accommodating the personalized experience of foldable forms, follow the unified design logic of computers. Ensure users enjoy a similar experience across different devices with consistent interaction patterns and feedback mechanisms.

**Simple and efficient**

The system's visuals should be clean and intuitive. Lightweight interaction flows, a consistent design language, and instant feedback enable smooth adaptation to folding and rotating scenarios, helping users complete tasks with minimal time and effort.

**Dynamic and smooth**

Animations under changing device forms should be natural, smooth, and expressive. Desktop elements and window transitions follow an orderly rhythm, creating delightful, seamless, and lively effects that make every interaction dynamic and engaging.

**Intuitive and natural**

All device forms must align with users' mental models and daily habits. By simulating real-world interactions, referencing industry conventions, and adhering to global design guidelines, the device forms must meet the requirements of human factors, reduce the learning cost, and improve the user experience.

#### Form Description

The core value of foldable computers lies in their versatile hardware form, which can flexibly adapt to different usage scenarios. They combine the functions of an all-in-one, a laptop, and a tablet, meeting user needs for work, creation, entertainment, leisure, and presentation across diverse contexts.

Foldable computers have four main states: portable, folded, landscape unfolded, and portrait unfolded. During product development, you must account for these states to ensure optimal visual and interactive experiences across all interaction modes. Ensure fluid and orderly transitions between states, keeping the user's primary task at the visual center. Maintain logical and complete information presentation across all interfaces and scenarios to guarantee a seamless user experience.

When responding to form changes, the system prioritizes them in the following order: keyboard covering > rotation > folding/unfolding. The system does not respond to rotation in the folded state, and in the unfolded state, the device switches to the portable state.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155009.73140660004845810597464000642393:50001231000000:2800:16F7C26C9088C3DDB435B806E64743DE3550C95AE7C9E0424132E9661D841AF5.png)

#### Adaptation Principles

#### Continuous Experience

The device form can be changed at any time, so the screen needs to respond to the folding/unfolding and rotation changes in a timely manner to ensure a seamless user experience, and applications should adapt to the device's screen characteristics and maintain consistent operations and experiences.

- Screen size compatibility: Use appropriate methods to adjust application content layouts on the screen when its size changes during state transition.
- Continuous application running: Make sure that applications keep running properly during state transition.

#### Value-added Experience

A wider variety of device form factors unlocks new and more diverse user experience scenarios, adding significant value to the overall user experience.

- Dual-screen collaboration: The upper and lower screens on a folded device supports collaboration, meeting multitasking or primary-secondary task collaboration requirements.
- More scenarios: Different device forms meet users' experience requirements in different scenarios. Users can switch between different device forms freely, whether they are working outside or in a fixed office.

#### Component Adaptation Description

#### Pop-up Components

Independent pop-up components such as pop-up dialogs, semi-modal dialogs, and toasts should avoid appearing in the center axis to prevent reflection issues at the connection of the dual screens and difficult interactions. In the folded state, follow the principle of independent dual-screen feedback: a pop-up triggered on the upper screen should appear on the upper screen, and the same applies to the lower one. In the unfolded state, behavior is the same as on a single-screen computer.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155010.55937110463487404082270771243012:50001231000000:2800:61B2874CAD5E8943D2F957664EE3D2D771815474D6EB9A578E9AE10D36471739.png)

Avoid placing directional pop-ups (such as popovers, menus, and text selection menus) near the device's fold axis. This prevents interaction issues and visibility problems caused by the screen gap and glare.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155010.24656840374139865063227228661335:50001231000000:2800:28D1B515D535D3D97BE392588DA32805D7A965911F0B5E5E8A2C9680C21304C9.png)

Popover menu on selection

#### Side Navigation Bar

**Side navigation bar**

Side navigation bars within applications should automatically avoid the center axis to improve usability and visibility.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155010.12571763392105301655634298173927:50001231000000:2800:5DAAE728A4B1E24404385459A953716941BB29081977A0C05031C7E274F43941.png)

#### Virtual Keyboard

Guided by the principle of "form follows function," the virtual keyboard should evolve beyond a simple replica of a static keyboard into an adaptive, intelligent input solution. Foldable computers support two keyboard layouts. In the folded state, a full-size keyboard can be launched.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155010.47686539291751529424095016781847:50001231000000:2800:2649FCFC0D9177FBECCA9F7A288A8A1606E987553E2143098BDD65ECB1E1F173.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155011.41344298695384090594656581194501:50001231000000:2800:25E1C3DB5655E87BD50CC8D4786AF932D0382BE39FE6B40526C035F76BC363C4.png) |
| Folded state – Full-size keyboard | Unfolded state – Floating keyboard |

In full-size keyboard mode, contextual hints can reduce memory load. For example, long-pressing Shift, Ctrl, or Alt can instantly display related shortcuts (for instance, Ctrl+C = Copy) with text and icons, helping users remember commands.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155011.59470955791739501901761425182211:50001231000000:2800:F0341BDE13B4AEA524A188736BE9990F82AAECFE5260A34038EE62902D1C8BCD.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155011.25795248890218119315678835645163:50001231000000:2800:ABAC47F94707359494EF50790A5050447D30EDA5D857CD25A048F97F4D3E6D4C.png) |
| With icons For shortcut keys, the primary display should be "symbol + label" with the corresponding letter preserved. This pattern aids in quick recognition and recall. | Text only If the instruction text is too long or no instruction icon has not been set, then shortcut keys can be displayed in plain text, and the original letters are retained. |

#### Layout & Interaction Innovation

#### Layout Framework

- Content extension: Follow responsive design principles based on screen size and orientation to display more complete information.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155011.82789939418301222608709160038383:50001231000000:2800:B11E07759C48D8DD0AA219E73C8350CBACFFE77DD9D4DF8C9FFB5B58668D20E5.png)
- Structure adjustment: Adjust component layout dynamically with the screen state by changing the position and placement of a component to improve visibility and interaction space, enhancing productivity.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155011.23430404739543175675989558608856:50001231000000:2800:3AB4F61E525DA4AC6C40DD6AB9BC9565DA809D70D50E0D992DA28E8DDAC2C52F.png)

#### Layout Suggestions

- Dual-screen partition layout display: For shallow hierarchies, use a full-screen waterfall layout. For deeper hierarchies, split content across the upper and lower partitions instead of opening a new window or full screen.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.56081162062774874710636323656564:50001231000000:2800:244E755355C164729B0BF71F1DA0D1CC6FFAF7D167A829272154CF2F767D6538.png)
- Initial full screen, drill-down partitioning: In cases where current content does not span both screens, display strongly related information on the lower screen.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.90195803922630764080407616887561:50001231000000:2800:7AE73045C76C452AA8D4569AB3F3EF4493362134DAEBD9CD4D9607C33D28CC55.png)
- Upper screen for primary tasks and lower screen for secondary tasks: In complex interactive scenarios with multitasking, the upper screen should display the primary task and the lower screen the secondary task, aligning with laptop usage patterns. For example, in PPT playback or audio/video editing, immersive content is placed on the upper screen, while supporting components or extended information are shown on the lower screen for easier operation.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.78324108331570755606768690014449:50001231000000:2800:BBFB77D1F72DB462440777F1283D801272D4D4377330C41C64E14787946F0388.png)

#### Adaptation Requirements

#### Center Axis Avoidance

The connection of the dual screens of foldable computers is prone to glare, more fragile, and harder to operate compared with other screen areas. To balance UX and screen durability, treat the axis area as a non-functional hot zone. Applications are recommended to avoid placing key content within 46 vp to 64 vp around the axis.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.27790206082221395511123641081413:50001231000000:2800:72FE9AB4694727ADE0B192973DB0CF770636F83C6BC8C7EC68DE1D81D4675DFB.png)

- Display avoidance: Do not place dense information, small-scale content, or multi-level elements in this area.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.64383263646871549287350655706761:50001231000000:2800:067CD1AD2A3EADEA1A8F9461BBD4F03F4B4CA7A5E312143E1F57D4BE9D3DA6FC.png)
- Interaction avoidance: Avoid interactions requiring complex commands, high sensitivity, or high precision.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.55598489663326358262429764850493:50001231000000:2800:B1C763A924DCE9D01825C669E8CE51703A6CE47B4194864E51DDB084D9F21D83.png)

#### Seamless Form Change

When switching between folded and unfolded states, keep layout structure stable, even during application rotation. If adapted with window extension or structure reflow, landscape mode should revert to the regular upper-screen full-screen mode, and vice versa. If the keyboard is attached, the original full-screen view will revert to the upper-screen full-screen mode, and vice versa.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.44840080883679551699301862095158:50001231000000:2800:A51E6BE02D26568BDED9CB38BF8C0DB986C4A03281EC41700F02A4BD65C7EEC3.png)

The video playback scenario is used as an example.

#### Typical Use Cases

Some commonly seen scenarios and the corresponding UI design cases are provided. You can refer to these examples to come out with the most suitable, innovative UI designs for foldable computers based on the service types and scenarios of your application.

#### Social Communication Applications

Chat windows and message lists typically use a three-pane layout. A vertical full-span design is recommended to expose more content.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.04839083030371818982079446593919:50001231000000:2800:9C7923AE691E6B7750AA3175D937ACDFB56DF30E25AE5CA58D182027D6F6B4C9.png)

Social communication applications – Content extension

#### Finance Applications

With multiple modules such as trend charts, news feeds, and account details, a top-bottom partition layout is recommended to present differentiated content.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155012.33012394845162790801559347767355:50001231000000:2800:F358288BBBA2096631DBA8EF8C6B2DDC4A221499BEEDEE56C48B4CB268D8FD70.png)

Finance applications – Structure adjustment

#### Email Applications

It usually involves a message list and detailed content, often in a three-pane layout. Vertical full-span display allows more content to be visible, improving reading efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.13474205474067075505976627184384:50001231000000:2800:D526E9059C3D1FE6B70E5DD898A344074CBEBD79193E979FA1D0ED86A8A6ACE2.png)

Email applications – Structure adjustment

#### Video and Music Applications

For immersive playback plus related comments, menus, and lists, a top-bottom partition layout shows more content while preserving viewing immersion.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.82353228525395933369673196022976:50001231000000:2800:AB96E73A87C751CC0D4DD5C6A0FED0CC88B07352AB470977D5852A44D2B282B1.png)

Video and music applications – Structure adjustment

#### Document Editing Applications

Vertical full-span display is usually used to display more content for easier context comparison.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.97224568995343156742657699388332:50001231000000:2800:5F04C9AF1AE12EA79F4CAAE0F7BFD5C82BCC803D20E98BE45C4579E53ED64F6C.png)

Document editing applications – Content extension

#### Video Editing Applications

Video editing applications include complex features such as tools, video preview windows, and tracks. A top-bottom partition gives the preview more space while distributing tools efficiently.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.29529056017473443995149977465172:50001231000000:2800:99F582CA770270658CED26B66467762AAE4D8A5F9F12030B267E530FD60683B5.png)

Video editing applications – Structure adjustment

#### Image Editing Applications

Image editing applications include complex features such as tools, drawing boards, and operation spaces. A top-bottom partition gives the canvas a larger working area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.88197088128512897612332775621045:50001231000000:2800:1C8DD495DFC6D566BDA5267EDF2357C3DE9C8CD13B22A6B0CC56A1447BA1B7FC.png)

Image editing applications – Structure adjustment

#### PPT Editing Applications

During slide playback, place controls and tools on the lower screen, keeping the upper screen immersive for presentation.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.44207635799980006098794298970034:50001231000000:2800:580A667C87124B6C0A710F3EAC5DDCAFEAD350FDC03319530DE4B6DD7C44AF64.png)

PPT editing applications – Structure adjustment

#### Web Browsing Applications

Vertical full-span display is usually used to display more information, improving efficiency in browsing and reading.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.52959556764067276481895044322477:50001231000000:2800:5D6439715FE919756DA73822953F5EDA875B44105830B6349989F0C088C5CF55.png)

Web browsing applications – Content extension

#### Gaming Applications

Gaming applications have a wide range of UI styles. They can be adapted to foldable computers based on the game scenario and gameplay. For example, board games like chess can leverage dual-screen adaptation.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.54072273972393280699282889496625:50001231000000:2800:D97CE28F9F4F62ADDD4CBC4E44AA1BD51D13DDEBF7503912EF01BD33F113DCB5.png)

Gaming applications – Application customization

#### Reading Applications

In the landscape unfolded state, left-right split layout is used to simulate a book-like two-page layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.02724511775518152946957156789889:50001231000000:2800:99B889C05072DCA36B009BCAF78988F9EE5BD8A732F1F4523AA6DCFC3FBA59B2.png)

Reading applications – Structure adjustment

#### Two-party Video Call Screen

Video calls need to adapt to the folded state to avoid displaying images or operation buttons in the crease area in the middle. The upper half of the screen displays the video image, and the lower half displays the operation buttons. Avoid incorrect or unexpected image orientation during video calls in the folded state.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155013.63739017915831392054422421780019:50001231000000:2800:5756BEC3FBB18C2931D27B9A0FDEA07BFC3842F1AADC7A5847BFEE4AF71D1D99.png)

Two-party video call screen – Application customization

#### Immersive Full-screen Playback Screen

When foldable computers play a video in full-screen mode, temporary operation content is displayed on the side or bottom panel when users tap an episode or zoom in. The side panel is triggered from the right side of the screen, and the bottom panel is triggered from the bottom of the screen in the unfolded state.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155014.44015194975161879416304424655930:50001231000000:2800:DC0DF4954E7A742D99DA44F59D98DA53ED95ECB90127786CE3C7FB845656F4F6.png)

Immersive full-screen playback screen – Multi-device responsive layout

#### Image Browsing Screen

It is recommended that a sidebar be provided to facilitate image filtering and search.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155014.46308483965638449614773368416718:50001231000000:2800:1ACF9BA2378E6C881F7AE64A8CEB23A7289F07935AC520965571613312DB66ED.png)

Image browsing screen – Multi-device responsive layout
