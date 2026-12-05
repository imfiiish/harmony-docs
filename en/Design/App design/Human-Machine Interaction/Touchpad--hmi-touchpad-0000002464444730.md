---
title: "Touchpad"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-touchpad-0000002464444730
fileName: hmi-touchpad-0000002464444730
lang: en
section: "Design > App design > Human-Machine Interaction"
updated: "2025-11-28 10:36:33"
---
# Touchpad

The touchpad combines the precision pointing input of a mouse with the multitouch gesture input of a touchscreen, making it suitable for both productivity applications requiring high pointing accuracy and UIs optimized for touch interactions.

When designing or adapting the touchpad interactions for your applications, such interactions should comply with the user habits (users focus on the screen rather than the touchpad itself) and follow the following principles:

1. The touchpad should provide full mouse functionality.

2. Gesture-based functionalities available on the touchscreen should have corresponding implementations on the touchpad.

#### Basic Gestures

Basic touchpad gestures are used for **application-level interactions**. You should design these interactions based on your application's features and gesture interaction standards. Typically, basic gestures involve one or two fingers.

|  |  |
| --- | --- |
| Gesture | Description |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183631.81243610968882928632020138895182:50001231000000:2800:65CFFFE6D962FCE874AD89E931B1184E9F0814242DCF776EEB1CB0B371AEB96A.png) | **Tapping and moving with one finger** Move the cursor. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183631.22445000809749929470185702130357:50001231000000:2800:7174ADE8A0086BA47BF87B434AA3BBE7C2E3BE2167ABE570504537B734A35CC9.png) | **Tapping** Tap or press with one finger. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183631.15030844932287890860899421641654:50001231000000:2800:76F371656DF444D8649AAB67E741802C473E0E735FD809D0EA858C8FF309C0E7.png) | **Opening the context menu** Tap or press with two fingers. For touchpads that do not support multi-finger interaction, the menu can be triggered by tapping the bottom-left or bottom-right corner of the touchpad. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183631.62186434394791570038272059156857:50001231000000:2800:7CCED8D75EC4C588C26BDD13BEE3CE065870629064332BCB3EE1F2FEE7592363.png) | **Double-tapping** Tap twice quickly with one finger to perform quick actions such as zooming in on an image or liking content. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183631.59921989765207795977399865076326:50001231000000:2800:DA8C183CA189CAB803F2E6C3A18FB0682308B8E954931C8FF8E103CF2018855F.png) | **Dragging** Press and drag, or double-tap and drag without lifting the finger to drag items. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.82109621997666989405972428676209:50001231000000:2800:ADD6C885CF0C6356E40CC4F16CEBE35190B3B9593C93CBB6F7C5070F32A941BE.png) | **Swiping** Swipe quickly with two fingers to navigate through pages. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.33128789444642749459675329891552:50001231000000:2800:4E87A0490A88ED50250F64995EF928A01F73C94E79C1E0840D912FC67D0D0C48.png) | **Scrolling** or **Panning** Move two fingers vertically or horizontally to scroll or pan the view. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.15460690476605305933134730199993:50001231000000:2800:A4267A38D91AE820F20AE0BD25CFDA8BB1FDE69DA6B9BAEB4B1776A24599C514.png) | **Zooming** Pinch with two fingers to zoom in or out. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.99395636883164727199453982931294:50001231000000:2800:8542E8BF83E287C07ADC006B93FDFB7CB998F460B44E8F1BF5D9CEECABEA460B.png) | **Rotating** Move two fingers around each other to rotate a photo or other item. |

#### System Gestures

System gestures are used for **OS-level interactions**, such as returning to the home screen or entering the multitasking view. These gestures are managed exclusively by the system and typically involve **multi-finger**, **edge**, or **special gestures**.

#### Multi-Finger Gestures

|  |  |
| --- | --- |
| Gesture | Description |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.25495519897505809280665941849453:50001231000000:2800:68464ECA7E77BFC5708A7EE3F56921F53CD8DE069F18E26FBE64793C49DAD054.png) | **Returning to the home screen** Swipe up with three fingers. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.60368568118594163576173463056903:50001231000000:2800:0D444BD2A5F91E9E146761F60EA274412BFBB9E435D7A22F042DF708D5CD3F25.png) | **Opening the multitasking view** Swipe up with three fingers and hold. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.47176293482355557548446770033291:50001231000000:2800:726313669AD6D271650BE18468DB5E2A666681AF1942E51A52937E7FCF08417F.png) | **Switching desktops** Swipe horizontally with four fingers to switch to a virtual machine or an enterprise space. |

#### Edge Gestures

|  |  |
| --- | --- |
| Gesture | Description |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.40898152775386927436575277034598:50001231000000:2800:5AE689E16B41F534675FCBD9CDCEB6730E00450E8350DDA4B42E8BA8B388A203.png) | **Back** Swipe inward from the left or right edge of the touchpad with one finger to return to the previous screen. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.08375919733741229117135061180708:50001231000000:2800:AE3BF24872EC90CCF77B3D70298840E741298D3051BA3DF7114F2CF2B9B46EB1.png) | **Adjusting the brightness** Swipe along the left edge of the touchpad with one finger. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.71538689007751327887491333209355:50001231000000:2800:260C6F33A3A36F87F232A7036765F40BA6FC9039F9237EBA1F580235FA021E41.png) | **Adjusting the volume** Swipe along the right edge of the touchpad with one finger. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183632.22732163404709938774339280096196:50001231000000:2800:153E6AD309C32D9F14EA0B058038A3B865EF4FFAA4E58C82152F8D62984C2D76.png) | **Adjusting the progress** Swipe along the top edge of the touchpad with one finger. |

#### Special Gestures

|  |  |
| --- | --- |
| Gesture | Description |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183633.68333440398726418486254486347135:50001231000000:2800:AAC479328677AC915859C250B0E3F7E7EB5B83816EFEBAEDF1EBA26C2284EEE2.png) | **Taking screenshots** Knock twice with one knuckle. |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183633.91181111325577297372054013169248:50001231000000:2800:6C430445FB345FC1776FC6F03929D7D962CEB01D141C7AFDFD595F8F22A3F618.png) | **Recording the screen** Knock twice with two knuckles. |

For details about the hover state of the cursor and UI elements, see [Cursor Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-cursor-0000001795531205).
