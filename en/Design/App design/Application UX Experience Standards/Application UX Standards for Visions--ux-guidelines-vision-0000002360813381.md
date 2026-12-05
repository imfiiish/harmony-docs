---
title: "Application UX Standards for Visions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-vision-0000002360813381
fileName: ux-guidelines-vision-0000002360813381
lang: en
section: "Design > App design > Application UX Experience Standards"
updated: "2025-11-28 10:36:19"
---
# Application UX Standards for Visions

Standards listed in this topic are specific to Visions. Additionally, applications must comply with standards applicable to Visions in *Application UX Standards for General Devices* and *Application UX Standards for Large-Screen Devices*.

6.1 Margin

|  |  |  |
| --- | --- | --- |
| Standard No. | 6.1 | Margin |
| Standard Description | To prevent UI elements at the screen edge from being difficult to target with a pointing remote, safe margins must be set. Element margin from the left screen edge: 56 vp Element margin from the right screen edge: 56 vp Element margin from the top screen edge: 22 vp Element margin from the bottom screen edge: 22 vp ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183618.34262036606589007939404698858913:50001231000000:2800:B180F4D79AA8FD6AFDFF3AD20A229D7DE3FFA9991837AAD3ABEBBDA55299A8AD.png) |  |
| Test Method | Open the application on all supported device types. Obtain the margin measurements from all four screen edges and check if they meet the requirements. |  |
| Determination Criteria | When the application is in full-screen mode, verify that all key interactive elements are positioned outside the defined safe margins. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | Design specifications |  |

6.2 Immersive Layout

|  |  |  |
| --- | --- | --- |
| Standard No. | 6.2 | Immersive layout |
| Standard Description | For applications or pages that are immersive or rich in media content (for example, the home page of video or music applications), an immersive layout featuring a hero image combined with top tabs is recommended. This enhances the visual impact and immersive experience of the page. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183618.04236503558986495976403021879418:50001231000000:2800:2329F4DD70C38666B31544881BB2F8F0538BD4EE4CCF29EF5E6EFB43390298EE.png) |  |
| Test Method | Open the application on all supported device types. Inspect pages involving rich media content to verify: The page employs an immersive layout design (hero image/video + top tabs) to enhance visual innovation.Images/videos meet 4K resolution standards. |  |
| Determination Criteria | Launch the qualifying application and check whether its pages utilize the specified immersive layout. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | Design specifications |  |

6.3 Innovative Animations

|  |  |  |
| --- | --- | --- |
| Standard No. | 6.3 | Innovative animations |
| Standard Description | Leveraging the hover interaction capability of the pointing remote, applications should incorporate innovative animations to deliver a more vivid and smoother operational experience. |  |
| Test Method | Move the pointing remote to hover over components within the application and check their interactive feedback. Components support innovative animations (such as 3D rotation).Animations are smooth and fluid. |  |
| Determination Criteria | Observe whether the hovered content presents dynamic effects that are linked to the hover state and cursor movement. |  |
| Standard Level | Recommended |  |
| Applicable Device Type | Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Hover Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover#hoverevent10). |  |

6.4 Cursor Hover Feedback

|  |  |  |
| --- | --- | --- |
| Standard No. | 6.4 | Cursor hover feedback |
| Standard Description | All interactive components must provide visual feedback when hovered by the pointing remote cursor. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183619.97187448036016007126682747473095:50001231000000:2800:E5B5B059421462468E0D8AB0C41A16F0352337020FACC215C6F619EB559AF5A0.png) |  |
| Test Method | Open the application on all supported device types. Hover the cursor over interactive components and check that the visual feedback meets the following requirements: Presence of feedback: Visual feedback is present when the cursor hovers over an interactive component.Appropriateness of feedback: The visual feedback should be semantically appropriate for the interactive behavior (for example, highlighting and scaling up in size). |  |
| Determination Criteria | Components must display visual feedback that indicates their interactivity and the semantics of the current interactive state. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Visions |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [Hover Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover#hoverevent10). |  |
