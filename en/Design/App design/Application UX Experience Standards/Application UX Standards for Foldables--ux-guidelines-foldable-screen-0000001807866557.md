---
title: "Application UX Standards for Foldables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-foldable-screen-0000001807866557
fileName: ux-guidelines-foldable-screen-0000001807866557
lang: en
section: "Design > App design > Application UX Experience Standards"
updated: "2025-10-31 09:28:55"
---
# Application UX Standards for Foldables

#### Basic Experience

4.1 Application Continuity During Folding Status Changes

|  |  |  |
| --- | --- | --- |
| Standard No. | 4.1 | Application continuity during folding status changes |
| Standard Description | Folding status changes do not require more operation steps or more complex operations to prevent experience deterioration. For example, the page is switched to another page, the page scrolling position changes, the input content is lost, the image is blurred, or the playback progress changes. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172854.85389951490171936669073415246695:50001231000000:2800:34D60EAA50563B75E219FE8C72256DD6D00307A9DDBC4438DB4F610D5FF9ED7A.png) Example of the page scrolling position without any offset |  |
| Test Method | Unfold or fold the device, and observe the folding status changing process and page layout. |  |
| Determination Criteria | The device can be smoothly unfolded or folded without frame freezing. The UI layout is normal, and the operation interaction functions as intended. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Foldables |  |
| Special Items to Be Considered | None |  |
| System Capability |  |  |

4.2 Smooth Folding Status Changes

|  |  |  |
| --- | --- | --- |
| Standard No. | 4.2 | Smooth folding status changes |
| Standard Description | During folding status changes, a continuous animation is utilized instead of abrupt switching. |  |
| Test Method | Fold or unfold the device and check the animation effect. |  |
| Determination Criteria | When the device is switched between folded and unfolded states, the animation effect is natural and smooth, and no frame freezing occurs. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Foldables |  |
| Special Items to Be Considered | None |  |
| System Capability | Supported by system capabilities |  |

4.3 Semi-Folded State Adaptation

|  |  |  |
| --- | --- | --- |
| Standard No. | 4.3 | Semi-folded state adaptation |
| Standard Description | Long video, short video, live streaming, call, meeting, and shooting applications need to be adapted to the semi-folded state of foldables. The viewing angle and interaction difficulty of different screen areas must be considered when the device is in the semi-folded state. Interactive operations can be placed in the lower half of the screen, and information can be displayed in the upper half of the screen. Interactive components, such as dialog boxes and half-modal components, are displayed on the lower half of the screen. Context-based components, such as menus, are displayed on the screen where the trigger element is located. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172854.46624580345305345305691191451773:50001231000000:2800:DC3D97518783AEB967F566E1653E746F3587785DDE8B3D1267539240545DA541.png) Example of semi-folded state adaptation |  |
| Test Method | When the device is the semi-folded state, check the information display and interaction on the application UI. |  |
| Determination Criteria | The application can properly adapt to the semi-folded state with the lower half screen for interaction operations and the upper half screen for information display. |  |
| Standard Level | Mandatory if involved |  |
| Applicable Device Type | Foldables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Video Play in Semi-Folded State](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#li96815962218). |  |

4.4 Crease Avoidance

|  |  |  |
| --- | --- | --- |
| Standard No. | 4.4 | Crease avoidance |
| Standard Description | In the semi-folded state, the central crease area is challenging to operate, and the displayed content may appear distorted. Long video, short video, live streaming, call, meeting, and shooting applications need to be adapted to the crease area by avoiding placing content in this area. The content on the upper half screen avoids 16 vp (3 mm) above the middle line and that on the lower half screen avoids 40 vp (7 mm) below the middle line. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172855.02108526153137343143718391462996:50001231000000:2800:3A927551BB5CBEC868C083DD0E8893BA8A52F8FD5A8B2E9E62AE4716D55F1DCA.png) Example of crease avoidance |  |
| Test Method | When the device is in the semi-folded state, check whether the application adapts to the crease area. |  |
| Determination Criteria | The application avoids the crease area with the content on the upper half screen avoiding 16 vp (3 mm) above the middle line and that on the lower half screen avoiding 40 vp (7 mm) below the middle line. |  |
| Standard Level | Mandatory if involved |  |
| Applicable Device Type | Foldables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Video Play in Semi-Folded State](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-video-app#li96815962218). |  |
