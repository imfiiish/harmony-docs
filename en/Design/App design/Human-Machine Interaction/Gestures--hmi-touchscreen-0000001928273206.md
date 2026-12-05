---
title: "Gestures"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-touchscreen-0000001928273206
fileName: hmi-touchscreen-0000001928273206
lang: en
section: "Design > App design > Human-Machine Interaction"
updated: "2026-01-27 09:42:52"
---
# Gestures

#### Touchscreen Gestures

Many devices have a multitouch screen that supports user interaction with fingers. Their touch status, touch quantity, and motion behavior are identified as touch gestures. In most cases, a touchscreen may support a plurality of experiences, and the touch-based interaction should be used as the primary interaction manner.

#### Basic Gestures

Users use gestures to interact with multiple devices. The following describes the core basic gestures supported by the system. Each platform supports basic gestures. Although the functions corresponding to basic gestures may vary depending on the input device, basic gestures that users are familiar with are expected to trigger the same operation effect at any position. Do not use familiar gestures to perform dedicated operations or customize unique gestures to perform functions that users are familiar with.

Custom gestures are used only when necessary. It may be difficult for users to find and remember custom gestures. Custom gestures can be used in the case of immersive interaction. For example, custom gestures are a basic element of experience in a game-playing or drawing scenario. When customizing a gesture, ensure that the gesture is not the only way to perform operations in the current scenario.

Frequent operations on smartphones and tablets are touchscreen operations. Basic touchscreen gestures need to be streamlined across devices. While users predominantly rely on keyboard and mouse input for PCs, touchscreen-enabled models additionally support gesture-based interaction through their touch displays. Wearables and telematics devices support some basic touchscreen gestures. The gesture interaction function of wearables may be different from that of phones and tablets, but the basic definitions of gestures are the same. To ensure driving safety, touch and hold, drag and drop, and tap gestures are not recommended on the telematics devices.

| **Gesture** | Basic Definition | Legend | **Phone** | **Tablet** | PC | **Wearable** |
| --- | --- | --- | --- | --- | --- | --- |
| **Touch** | **Touch an element to activate the component or function.** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174250.72591756854561160855512860633673:50001231000000:2800:2E20A53DF97468E8FA8583FF700D7DA2F65C98926A7636CBC5B3E5725D22799C.jpg) | ✅ | ✅ | ✅ | ✅ |
| **Press and hold** | **Press and hold an element to display additional controls or functions.** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174250.35748265047796638138029071484366:50001231000000:2800:9F8368BB9BBB091C4351278F8679DCC9E62F25CA8F03F57DB0A0D9C84A8257C3.jpg) | ✅ | ✅ | ✅ | ✅ |
| **Drag and drop** | **Drag an element to move it.** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174250.80979253586589762568506853449772:50001231000000:2800:85072C57C727BC80A1CCF281B1F8FFAE4C3F05D9D46324C8C8E6A87CC0A49638.jpg) | ✅ | ✅ | ✅ | N/A |
| **Swipe** | **Scroll the content vertically or swipe the screen horizontally.** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174250.84121953209815637435262503197097:50001231000000:2800:A113DCA122619475C37E5B96DFE43BF6A11B071B3C4D7ABFB217ABFEB11B79F4.jpg) | ✅ | ✅ | ✅ | ✅ |
| **Double-tap** | **Double-tap to zoom in or zoom out on the content.** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174250.30030369724211740464577742169351:50001231000000:2800:B97B91C5C34D001D955B9D24A244D82A4CC367021C9178F4729481FA6FD610AC.jpg) | ✅ | ✅ | ✅ | N/A |
| **Pinch** | **Pinch to zoom in or zoom out on the content.** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174250.68958806776412601323940443596905:50001231000000:2800:03566A5E0998C1C5CBD73B22182406C367F013312F451B42FC998A79A6328373.jpg) | ✅ | ✅ | ✅ | ✅ |
| **Rotate** | **Rotate the selected content.** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174250.38396642823456459250953298079371:50001231000000:2800:3644FDC259B9E04D477845C212945A4FDAFD17297ADFBC471514A2FC29F3CC39.png) | ✅ | ✅ | ✅ | N/A |
| **Tap** | **Tap the screen with a single knuckle to take a screenshot.** | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174250.31647289361498365545652261544561:50001231000000:2800:A579B27CA7E178B6157682C98E5EAF4E5B368E3C41803A22FA4331DCA8F6CE3E.jpg) | ✅ | ✅ | N/A | N/A |

Basic gestures of each device

#### Touch

Users can touch an element to trigger a feature or enter a page. A coherent touch event includes pressing and lifting. In the presence of changes in the displacement dimension, it can be canceled. For example, an operation can be canceled if the finger leaves the pressed area before lifting. Press is also a very common gesture, and an operation can be completed more quickly by pressing than tapping. However, due to the simplicity and directness of the operation, the press gesture does not provide users with any opportunity to retract their action, making it a gesture with no room for misoperation. Press is applicable to scenarios where quick execution is required or operations can be easily undone, for example, opening a prompt or option that can be easily closed. The lift gesture needs to be performed after press, and is applicable to quick operations in scenarios with displacement dimension changes. For example, in a shooting game scenario, finger displacement can be used to adjust a transmission direction after pressing and before lifting, after the finger is lifted, a transmission operation is performed.

#### Press and Hold

Users can press and hold an element to trigger a menu or a specific mode. Note: The press-and-hold gesture is not easy to recognize. Do not use it to trigger basic features.

**1. Press and hold to display the preview content and menu.**

Press and hold an object to display the preview content and menu. For example, press and hold an item in the contact list to display the preview content and a menu, or press and hold a home screen icon to enter a preview page with the home screen icon and an operation menu displayed. The preview content is usually next-level interface content for quick preview. The preview content may alternatively be a preview image of a current object. For example, preview content of an image is the image itself. When a home screen icon is pressed and held, the preview object is an icon. When a widget is pressed and held, the preview content is a corresponding widget. Design other preview content based on the application scenario. There are two types of operation menu items: an operation on an upper-level interface and an operation on current content. For an operation on an upper-level interface, for example, selecting multiple options or editing a home screen, content of the menu item needs to be designed based on a specific application scenario.

|  |  |  |
| --- | --- | --- |
|  |  |  |
| Pressing and holding an object to display the preview content and menu | Dragging an object from the preview state | Preview of multiple selected objects by pressing and holding |

**2. Press and hold to enter the sorting mode.**

Press and hold an object to enter the sorting mode. Press and hold only responds to one event. If the press and hold gesture triggers the sorting mode, it does not trigger the display of the preview content and menu.

|  |  |
| --- | --- |
|  |  |
| Pressing and holding a list for sorting | Pressing and holding a grid for sorting |

**3. Press and hold to select an object.**

Press and hold an object to select the content. For example, press and hold a text to select the corresponding text, or press and hold an image to select the corresponding object.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.97008333899571164460351056538834:50001231000000:2800:2396E63D78A777DC4A34BCAC8982D492C7957A8A244427767EF873379B654E0A.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.04720953412604389658146531035753:50001231000000:2800:9091A6CD8F6D56C05902DF305063DF76C015BE8F23EF566C113B8BC266BC4F73.jpg) |
| Pressing and holding to select text | Pressing and holding an image |

**4. Press and hold an object to activate the level-2 details page.**

Press and hold an object to access the corresponding function details page, which is a light interaction. For example, press and hold the control panel icon to open the details page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.73653151003903130427401370323611:50001231000000:2800:608B5884C118BF96D8C17DBAA5DC165506E4908DD8A664787C8A0D5D74901F2A.jpg)

#### Drag and Drop

Drag and drop includes a process of moving an element from one position to another position after the element is pressed and held. Drag and drop can be used in the same page, cross-page, cross-application, and cross-system scenarios. Drag and drop can be used on the same page, for example, drag icons to sort them. Drag and drop can be used on different pages of an application. For example, a file can be dragged from one page to another page in the file manager. Drag and drop can be used across applications. For example, content of one application can be dragged to another application in screen split mode. Drag and drop can be used across systems, for example, drag the content from a PC to a smartphone or from a tablet to a PC.

System native components support drag and drop, with text and content components inherently possessing the drag and drop capability. When system components are called, the entire interaction process of drag-and-drop event initiating, dragging, and dropping is supported. Applications only need to adapt the data processing capability to it.

Multi-finger interaction is supported during drag and drop. For example, a user can use another finger to swipe the screen, add a selection, and use the other hand to switch between applications during drag and drop.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.35794953981189577468249339107103:50001231000000:2800:B7615A58DDBEB8115AFD943CD9C017B1889C70449AC4E45F4D55FAFA60D07875.png) |

#### Swipe

Swipe the screen horizontally to move the content.

Typical scenarios:

- Scroll up or down the content on a page.
- Swipe horizontally to switch between tabs. If a horizontal swipe event is defined for a child element on a page, the horizontal swipe event of the child element is responded first, and then the tab switchover event is responded.
- Swipe a list horizontally to display the operation buttons. Swipe left to display the deletion icon, and swipe right to display the defined less important function.
- Scroll down to close the semi-modal panel. The semi-modal panel is not closed when it is scrolled to the edge of the content area.

- The semi-modal panel is closed only after the user lifts the finger off the screen and scrolls down again.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.36947882572791902739666136863752:50001231000000:2800:F6BC906A0798CE4D23265AA021619C893BE18CBF0A4A51A251F758D28F9E465F.png) | **Swipe left to display the deletion icon.** The deletion icons in an application are the same. Swipe left briefly to display the deletion icon. **Swipe right to display the defined less important function.** A function can be defined for the swipe right event. A maximum of one button can be configured. Swipe right briefly to display the button. Swipe right for direct deletion. |

Swipe a list horizontally to display the operation buttons.

#### Double-Tap

Double-tap has different functions in different scenarios. When viewing an image, double-tap to zoom in or out the image. When watching a long video, double-tap to pause the video.

**1. Double-tap to zoom in images.**

Double-tap an image to zoom in, and double-tap it again to zoom out. Large images, such as maps in the drawing software, can be configured to zoom in with multiple double-taps, magnifying by one level per double-tap.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.52724200517315660916503781900397:50001231000000:2800:A4F92FA15F0A0D4DA97112E5D5BA14ECFE0B29A84D9DB6236FFCC4CA43540FF5.jpg)

**2. Double-tap to play a long video.**

Double-tap to play or pause a long video. In the short video scenario, double-tap is usually a like event.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.03848341809840699198865842099875:50001231000000:2800:8146923C4077A6CC90223CF64CDBFD0BC2D9143DB2E8A269E86D1AF3CF79F600.jpg)

**3. Double-tap to go to the next unread message.**

On the message list page, double-tapping an activated tab at the bottom triggers a jump from the current position to the next unread message. That is, the next unread message is displayed in the first row of the list.

#### Pinch

Users pinch open or close with two fingers to zoom in or zoom out.

**1. Pinch to zoom in or zoom out.**

Pinch to zoom in or out an image, for example, pinch to zoom in or out a picture, an image on the camera viewfinder interface, an image on a map, or an image and text on the browser interface.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.01621844250403157125452993530939:50001231000000:2800:F04631DB9391D395C0FA22B3B3CE57451F59E8C09C781E7D3258F2AC162DD732.jpg)

**2. Pinch to zoom in or zoom out grids.**

Pinch to zoom in or out grids. For example, on a content page, pinch to zoom in or out the grids to rearrange the layout.

#### System Gestures

System gestures are mainly system navigation gestures. When designing gestures in application scenarios, avoid conflicts with system gestures.

#### System Navigation Gestures

Avoid using system navigation gestures to define non-system features during touchscreen interactions with smartphones, tablets, and PCs. System navigation gestures are system-level global gestures. For example, you can swipe up from the bottom on any page to return to the home screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174251.41780001756597547492672201446331:50001231000000:2800:C71A333D691BBA8757E48791DD158D01D50B77D0694DF34D21E339F97510E382.jpg)

System navigation gestures of smartphones

Generally, a user can swipe within the edge using a single finger on any page to return to the previous page. Do not use the second-chance back gesture to retain the user. In immersive scenarios, for example, in a game-playing scenario, there may be a risk of misoperations if the system directly responds to the back gesture. In this case, a toast message is displayed when the user swipes inward for the first time, and the user swipes again to exit the application. If the toast does not disappear, the user can use the back gesture again to exit the application. If the toast disappears and the user swipes inwards, a toast message is displayed again. In addition to swiping again to exit the application, users can also press the application exit button again to exit the application.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174252.37352704424168559407172147069525:50001231000000:2800:A6993CC7B343540C22B190384C4F85CC1E5322BED6C0C44060E990FB221AA4A2.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174252.41142594473597697402870690633952:50001231000000:2800:8678748F41B2866D697C05C4030E6A571642DE015C016C4BDE7C5A6DBAA8C380.png) |
| Avoid using the second-chance back gesture to retain users | Avoid misoperations in game-playing scenarios |

System navigation gestures are edge gestures on a common-size screen, such as a bar phone and foldable device. On a large screen, such as a tablet or PC, a user can use three-finger gestures (which do not require precise operation) to return to the home screen, switch between tasks, and quickly switch between applications. The following table lists the system navigation gestures on multiple devices.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Function | Phone | Tablet | PC | Touchpad |
| **Back to the home screen** | Swipe up from the bottom with one finger. | Swipe up from the bottom with one finger. Swipe up with three fingers. | Swipe up from the bottom with one finger. Swipe up with three fingers (swipe down to restore the window). | Swipe up with three fingers (swipe down to restore the window). |
| **Switch between tasks** | Swipe up from the bottom and hold with one finger. | Swipe up from the bottom and hold with one finger. Swipe up and hold with three fingers. | Swipe up from the bottom and hold with one finger. Swipe up and hold with three fingers. | Swipe up and hold with three fingers. |
| **Quick switch between applications** | Swipe left and right at the bottom with one finger. | Swipe left and right at the bottom with one finger. Swipe left and right with three fingers. | Swipe left and right at the bottom with one finger. Swipe left and right with three fingers. | Swipe left and right with three fingers. |
| **Notification Center** | Swipe down from the upper-left corner with one finger. | Swipe down from the upper-left corner with one finger. | - | - |
| **Control Panel** | Swipe down from the upper-right corner with one finger. | Swipe down from the upper-right corner with one finger. | - | - |
| **Back** | Swipe inward from the screen edge with one finger. | Swipe inward from the screen edge with one finger. | Swipe inward from the screen edge with one finger. | Swipe inward from the screen edge with one finger. |
| **Global search** | Swipe down from the middle of the home screen with one finger. | Swipe down from the middle of the home screen with one finger. | Swipe down from the middle of the home screen with one finger. | Tap with three fingers. |
| **Application center** | N/A | N/A | N/A | Spread out or pinch with four fingers. |
