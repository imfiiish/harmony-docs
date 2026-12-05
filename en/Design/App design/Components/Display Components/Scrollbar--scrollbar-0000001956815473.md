---
title: "Scrollbar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/scrollbar-0000001956815473
fileName: scrollbar-0000001956815473
lang: en
section: "Design > App design > Components > Display Components"
updated: "2025-10-31 08:48:18"
---
# Scrollbar

The scrollbar component is used to display the position of the current view and dynamically display the position change progress when the view is scrolled. The scrollbar usually appears when the content area is larger than the actual visible area, allowing users to scroll vertically or horizontally to view remaining content. For details about the APIs for development, see [ScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164817.04358420731150873116228637631898:50001231000000:2800:A10C28E8EBD9459923FE15E48AEBCC2B74F16238C89F2404D8B232EDEFF8A0AC.jpg)

#### How to Use

**Provide the scrollbar as expected by users.** When a user accesses the screen, dialog box, or scrollable screen for the first time, if the screen content exceeds the display area, a scrollbar is displayed. If no operation is performed, the scrollbar disappears after 2 seconds. The height of a scrollbar is proportional to the amount of currently visible text.

**Provide a vertical or horizontal scrollbar when the content on the page exceeds the length of the content display area.** A user can drag the scrollbar to quickly locate the content. On a PC, a user can click the blank area of the scrollbar to quickly locate the content.

**Apply two scrollbar display rules to PCs.** In the default specifications, a scrollbar is displayed when a user accesses the page for the first time, and disappears 2 seconds after no operation is performed. A scrollbar is displayed when a user scrolls the mouse wheel or swipes the touchpad with two fingers, and disappears when no operation is performed after 2 seconds. The other rule is to keep the scrollbar displaying on the UI.

**Use a scrollbar style that matches your app's specific use case.** You can use the **direction** property in [ScrollBarOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar#scrollbaroptions) to configure the scrolling direction. This property is especially useful for horizontal UI layouts.

#### Layout Principles

**Mobile Phone**

|  |  |
| --- | --- |
| **Operation** | **Scrollbar** |
| Tap | Displays the press effect. |
| Hover | Displays the hover effect. |
| Swipe | Swipes in the content area. |
| Drag | Drags the scrollbar vertically or horizontally to slide the content area. |

**Rules About the Touch Target Size of the Scrollbar**

On a touchscreen, the touch target of the scrollbar is expanded to 32 vp, improving interaction accuracy.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164817.77612164319726389128857978554546:50001231000000:2800:D8C0D25C88DEA61D377FA0FB3BA219D0F190ACD2AD69ECCC615FFEFD2A7F37B6.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164817.31383325913413527932486405717160:50001231000000:2800:26675A90FCE1827CDF64D6E3C0CE3BC2E05AB2748FA106C07D49E1A586EEC0F4.png) |
| **Deactivated** The height is automatically calculated based on the content, with a minimum height of 48 vp. | **Activated** Touch target: 32 vp in width, with adaptative height. |

On a relatively wide UI, the scrollbar is usually placed on the right edge of the screen so that it does not look too isolated from the rest elements on the UI. This rule also applies to split columns or split screens.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164817.13181748742569334856514678186335:50001231000000:2800:46642297BD9AD9BE0A3DBF96361F85B619050C32DC18CE0AB5E2D04EC7B2C907.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164818.87993295491293144664266199888349:50001231000000:2800:2EEF6252B088E8030EDA4B7E426E96E64BA1EF202518F99F486EFC6D3C563E6D.png) |
| The scrollbar is aligned with the upper edge of the content, and the scrollable area is confined within the boundaries of the content. | Scrollbar width: 4 vp, 4 vp away from the screen or window edge. |

**PC**

Response to keyboard and mouse operations

|  |  |  |
| --- | --- | --- |
| **Interactive Input** | **Operation** | **Response** |
| Keyboard | Press the up arrow | Slides up the page. |
|  | Press the down arrow | Slides down the page. |
| Mouse | Click the left mouse to hover | Displays the hover effect. |
|  | Hold down the left mouse button to drag | Controls the page sliding direction. |
|  | Click the left mouse on the blank area of the scrollbar | Controls the page. |
|  | Click the left mouse and hold on the blank area of the scrollbar | Controls the page. |
|  | Scroll the mouse wheel up | Slides up the page. |
|  | Scroll the mouse wheel down | Slides down the page. |
| Touchpad | Swipe up with two fingers | Slides up the page. |
|  | Swipe down with two fingers | Slides down the page. |

**If the rule is "Always display", cursor interaction is supported.**

- When the cursor is moved to the scrollbar and the blank area of the scrollbar is clicked, page sliding is triggered, and the content area is scrolled by one screen.
- When the cursor stays at a point in the blank area and this point is clicked and held, page scrolling is activated every 100 ms, and the content area continuously slides until the clicked position is reached.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164818.85704637855469445422979128609372:50001231000000:2800:4FA4DBD90BD8CF02CFEA69DEEEA4AB7B354724E14A18771C63F5D06594889CC2.png)![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164818.22612396621429163210587707442177:50001231000000:2800:E9B0B42573388F387AE965691A7A55D83AD2C2DAAC3ECBE7E20E42CB7E6A371D.png)

**Wearable**

The scrollbar is located on the right of the screen and moves as users scroll through content to indicate their current position. The scrollbar style varies by device.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164818.11904061011422617616817167521487:50001231000000:2800:9F6B57498547C1BE753F9013CF8BF76993B9AC5B11653FAA5E33332EA0D4FDF7.png)

**How to Use**

· When users access a page, dialog box, or any scrollable element where content exceeds the length of the display area, display a scrollbar, which disappears after 2 seconds of user inactivity.

· The height of a scrollbar in the trough is proportional to the amount of currently visible text in the entire document.

**Visual Rules**

The height is automatically calculated based on the content.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164818.16552423113528793203510572726835:50001231000000:2800:0BEB626726947C884B62C26B7394CE8A7883D32616D01C4F6B3F8610D4AC3638.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164818.05447825456337222795721391904309:50001231000000:2800:6B27E53BC3604D338705C34C796950F216D8DA2CFB94240E3B5ED151FF7D32CD.png)

#### Development Documents

[ScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar)
