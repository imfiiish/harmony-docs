---
title: "Application Status Bar Access"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/statusbar-0000002319710910
fileName: statusbar-0000002319710910
lang: en
section: "Design > App design > Device Design > Computer"
updated: "2025-10-31 09:17:44"
---
# Application Status Bar Access

#### Status Bar

The status bar, located at the bottom of the screen by default, displays device status information, such as time, WLAN, battery level, and volume. It also allows users to quickly use application features and settings, such as input methods and screenshots.

#### Use Scenarios

- Recommended scenarios: Applications are used for a long time, and some important application features are required for frequent and quick operations.
- Unrecommended scenarios: Applications are used only for a short period of time or application windows allow for more convenient operations.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.81582632944593217520086412560252:50001231000000:2800:10290D8E5DA8BBE32C0B031D43F8A28F3BEEED7754AC0FB0A9688651CEF9660E.jpg) |

#### Interaction Rules

**Left mouse button**

1. Clicking an application feature icon enables the corresponding feature, for example, screen capture.
2. Clicking an application feature icon displays the shortcut feature details panel. This is applicable when the application provides some high-frequency or important features. You can also switch to the application window from the panel. Clicking an application feature icon to open the application window is not recommended.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.53937939146741479405919560545717:50001231000000:2800:5C847FC313ED88ADEFF973F4C2DA87E94A1BD342017B3C20DC4D2ED9E28FA955.jpg) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.29890512308908071110345479521218:50001231000000:2800:DAA82AF4E4DBAF4AB40D8533FFA313F014C1AF8EC849F73953E3D80B0AA78782.png) |
| Recommended experience |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.62683880191520108497742301262193:50001231000000:2800:10386DE840F1A3ABE2413021A683A17538C028037528E5027453C9B5E00CCDA6.jpg) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.78842060882233269566276747822742:50001231000000:2800:8B049886E72E04D4FA6A102657CFA040C164C2388A95A14DB8B7134B1547C429.png) |
| Non-recommended experience |

**Right mouse button**

Right-clicking an application feature icon displays the feature management menu. An application can provide exit and other menu items.

**Mouse hover**

Hovering the mouse pointer over an application feature icon displays a tooltip. The application can provide the current status or application feature name based on the scenario.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.97798663382563233531612948492113:50001231000000:2800:F08B0EEA5490E0DC103B7EFECFE1771637D20D72B1CD5CF40258A5AD567F2F60.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.23639052579089066383363014900520:50001231000000:2800:E0C2113B2F81BE057F9133F9386C5278FDC891AF6B2BF55BABFC0D5BFDF65EE0.jpg) |
| Right mouse button | Mouse hover |

#### Details panel

#### Panel Composition

Feature details panel: contains the title area, content area, and more settings area. You can combine the areas as required.

- Title area: defines feature names. You can configure feature switches or feature text prompts on the right of the title as required.
- Content area: defines feature content as required.
- More settings area: provides the entry for redirecting to the corresponding application window. Users can click the entry to open the window.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.78252542452260069736503564375066:50001231000000:2800:8AF1AE455FC62C29122B9275F395F32D98CD4A1DB0885E59189AA097900032FD.jpg) |

#### Panel Visual Rules

**Title area**

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.36327252562462228665758142363981:50001231000000:2800:B0DCE7C68FF57B905C6DE02309E97682B131B68C68338AFE654AD5ECB308E189.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.61504627550224043425538376320736:50001231000000:2800:A59F2AEB7D9C8E7D7840634E08C09729E6BCFE36A0199FFA1A5B17D120E4E187.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.17221252859423663081007291519459:50001231000000:2800:E0138E071F3AB0B36F09633371659BB3FCC8F66721E296E30766BAAB19B0DFC2.png) |
| Title text + switch | Title text + operation icon (two at most) | Title text + prompt text |

**Rules for ultra-long title text**

A maximum of one line of text can be displayed. Reduce the font size to 16 sp level by level. If the text is still too long, use ellipsis (...) to truncate it.

**Blur style**

By default, the status bar menu shows blurred textures and shadows, and supports the light and dark effects.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171743.08631286914323647752222261234814:50001231000000:2800:6C7E873EBE2DDD5D3B1FEF8472A975A2C164B28740328BF65A4AE92761950444.jpg) |

**Maximum panel height**

1. The application height can be configured based on the content.
2. Maximum height: Desktop height – Dock height – 8 vp x 2 (safe spacing above and below)
3. If the panel height exceeds the maximum height, a scroll bar is added to the content area, so that users can scroll up and down the scroll bar to view the content.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171744.41456437536955904566814321954424:50001231000000:2800:7E8D57F33584E029752B9F4506E07F73CDFBEE5CE47041E3B7B01DAFF963C058.jpg) |

#### Icon Style

The status bar is a key part of the desktop, which should be visually pleasing. You are advised to upload system icons instead of colorful application icons. For details about the style, see [HarmonyOS Symbol](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-icons-0000001929854962).

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171744.69472526365658547855585982051451:50001231000000:2800:754D463CD197267E910FEB2291E8ECFFD16A63D7DDC7042629D842F548FF41E7.jpg) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171744.03030050931558357200434329882079:50001231000000:2800:4B75D587D7D3CBC9597603A8995A8A65317418CF4BAED60F140711CA78BD1440.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171744.04899237414789527553776753375595:50001231000000:2800:5A2377244AB1285FBDB58FE7BF9C81E9EDFB9E4093F36010AC473D0F7CB33A92.jpg) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171744.86879473231563090346177629148068:50001231000000:2800:9AF39A35DBB8B1B126FCD907929356AC97ECC894AE100621D21CAE978308530A.png) |
| Recommended style | Non-recommended style |

**Icon size and color**

- Icon size: 20 x 20 vp
- Touch target size: 34 x 34 vp
- The Symbol and SVG formats are recommended, followed by the PNG format.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171744.22923440617609861571248477778789:50001231000000:2800:3C457A29400B7D31DFD2BFF009608DC7985AC55C6DB96BE59305BA77FE89EFBE.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171744.24976529152497790894481572003587:50001231000000:2800:16405081E0F6F4B962AB96D39E54069814156E21785292AFD0A8DA9A62E6A3E6.jpg) |
| Light background – Icon color: #000000, 90% opacity | Dark background – Icon color: #FFFFFF |

#### Development Documents

For details about how to integrate the status bar, see [Status Bar Extension Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/status-bar-extension-kit-guide).
