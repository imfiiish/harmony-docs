---
title: "Context Menu on Selection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/textselection-0000001956842049
fileName: textselection-0000001956842049
lang: en
section: "Design > App design > Components > Operation Components"
updated: "2025-10-31 08:48:29"
---
# Context Menu on Selection

The context menu on selection is a component that shows up when text is selected. The selected text is highlighted as a block of text, and users can adjust the selection range using grippers. For details about the APIs for development, see [bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#bindselectionmenu) and [SelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-selectionmenu).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164828.15480657267723150803952934660527:50001231000000:2800:D55F5A320B0CE453B1ED8B4D26962131123822D2DACFA49B002B7BABB87D59DD.jpg)

#### How to Use

During text editing, the text selection tool must be supported, such as messages, emails, memos, and browsers.

Text selection has a plug-in mechanism and can be extended. For example, if a translation app is available, a translation option can be added to the menu. If a search app is available, a search option can be added to the menu.

Main functions of a menu include Cut, Copy, Paste, and More. When a user selects More, the menu becomes a level-2 menu and displays more operations.

The sequence of operations on the menu bar is as follows: Cut, Copy, Paste, Select all, Translate, Share, Search, and Other functions. Do not place the following functions closely related to text selection in **More**: Cut, Copy, Paste, and Select all.

Place all operations provided by third-party apps in **More**.

#### Visual Specifications

**Mobile Phone**

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164828.84992479433577018421002606935834:50001231000000:2800:2D7C76066914AC5E24B489BED68C5E9E537BF818429FE953951BC26140872248.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164828.85188127306916484295907652398870:50001231000000:2800:E3E927A6FE11B978DEA7BEE34E315A5A05B57531B3A7A60F0A3184D9345BCE08.png) |
| Context menu on selection | Tap More to display the level-2 menu. |

**PC**

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164828.46771820684580722358370700746044:50001231000000:2800:044391311A0190297829213EC0C1D3735F86C751BBE0D91813CB413A1FC95E26.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164829.96557369875973742982951265835433:50001231000000:2800:00F326271D2BE339390308B7DA596C23E1036F25994CD70143F29125B4D5238C.png) |
| Level-2 menu | Text selection with font editing |

**Device Difference**

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164829.87908368378404827029518383375178:50001231000000:2800:5A53EECABD293AFBA85486F8DAA2E040DB743D6718E58BEB6187FBED39E3D521.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164829.82320245440414210466093443982856:50001231000000:2800:B9BD4A59CC9D4BAE6581689EC2D98027C75BD0C5A43866A793F0E260B1DBFED6.png) |
| **Tap-based operations** | **Mouse operations** |

|  |  |  |
| --- | --- | --- |
| **Feature** | **Mobile Phone** | **PC** |
| **Style** | Text with grippers Horizontal menu | Text without grippers Context menu |
| **Extended functions such as translation and search** | Displayed in More | Displayed in level-2 menu |
| **Configuration items** | Translation and extension | Translation, extension, and configurable items |
| **Interaction** | Tap | For details, see **Menu**. |

#### Development Documents

[SelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-selectionmenu)

[bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#bindselectionmenu)
