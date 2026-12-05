---
title: "Index Bar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/alphabetindexer-0000001956975265
fileName: alphabetindexer-0000001956975265
lang: en
section: "Design > App design > Components > Display Components"
updated: "2025-10-31 08:48:14"
---
# Index Bar

An index bar allows users to quickly navigate a list sorted in alphabetical order. It provides fast and accurate access, such as finding a contact in the contact list or adding a city in the weather or world clock app. For details about the APIs for development, see [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164812.13769523806123392472042977425797:50001231000000:2800:A31124969793DB91220FE8FE7E5EA46E06E4F52612749A0E227BBA374A84D170.png)

#### How to Use

**Ensure that the index bar is fully adapted to the device size.** For example, in portrait orientation, the full index bar content should be visible. In landscape orientation, where vertical space is limited, display the most relevant letter indexes first. If all letters still cannot be shown, present key letter items in an abridged format. The index bar supports a floating window, implemented using the [usingPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer#usingpopup) API, to display the initial letter of the indexed content. It can be configured to display only English letters, or to display all letter prefixes of the same type under each item.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164813.72562780121718462953127782639667:50001231000000:2800:4614C54E10ADAA4EB8A5974C82534D4D43E820778ED3E3ADEBFD7CE3CFAB4416.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164813.17274978099888439830279316806234:50001231000000:2800:FF919FFC17177B1194164E5D581F3B94C3624D54F9446D77EC997C1F308C0A85.png) |
| Letter index floating layer | Multi-index floating layer |

#### Component Rules

#### Component Composition

The index bar component consists of the index item, index floating layer, and retrieval content area. The index items are generally English letters for selection. After an index item is switched, the content area is filtered for quick locating.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164813.98002384705308863172926662469561:50001231000000:2800:BBA886178549F96D5A9DBC1D546B0658857AD6826DE728AE8C0343EA03542C05.png)

|  |  |  |
| --- | --- | --- |
| **No.** | **Element** | **Description** |
| 1 | Current index | Indicates the index for which the content is being displayed in the content area. |
| 2 | Shortcut floating layer | Appears when a user swipes on the index item list. The floating icon can be tapped, and automatically hides after 3 seconds if no operation is performed. |
| 3 | Index list | Displays all operable index items. |
| 4 | Content area | Displays the content that changes with the index item operation. |

#### Dynamic Layout

When a device such as a mobile phone switches to landscape mode, or when the device switches to a split screen, the app display height may be insufficient. In this case, letters can be displayed in a spaced manner based on letter indexes. The [autoCollapse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer#autocollapse11) API can be used to dynamically determine and adjust the display layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164813.03356077724943045471132698080451:50001231000000:2800:7E946B43D9042BB1B661E6944489E54A66EBBE6D8746330B5A32AF27F1C07A35.png)

#### Device Difference

#### Mobile Phone

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164813.24169656264721862662647647016163:50001231000000:2800:00EF3948FC5F1ED4CD07170E55210F92FCC5C2DFA57A74DBD05DFA4B0FA2B53F.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164813.40206483902612646751321991964639:50001231000000:2800:F6D8A8C205EF715B89448EC2B9A5477A534DE384BDD661DA252F8FBE78B55596.png) |
| The index bar should be freely arranged on the UI, and the middle position is recommended for most cases. In HarmonyOS apps, the index bar is usually placed in the central part, with the height of the signal bar and bottom toolbar/tabbar removed. | If the top contains other composite components such as subtabs, the letter indexes can start from a fixed space based on the height of the top component. |

#### Wearable

Index bars on wearables shall follow the design guidelines below.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164813.90133944640784926630771174064407:50001231000000:2800:A860920B0637D6ABB76305358A8D366FC60B66BB786CC257F6421E1620CD53BB.png)

**Use Rules**

- An index bar displays at least two indexes. If there are more than 4 indexes, provide an arrow for users to expand or collapse the index bar.
- When an index bar is not expanded, users can obtain precise location by scrolling and touching the index bar. If users scroll or tap a letter in the index bar, a popup appears at the top of the screen, indicating the current letter. If they scroll or tap outside the index bar, the popup is dismissed. The popup also disappears automatically after 3.5 seconds of inactivity.
- · When the index bar is expanded, users can scroll or tap it to highlight a specific index. A popup then appears on the screen, showing the current letter. The popup is dismissed when users interact outside the index bar or automatically after 3.5 seconds of inactivity. Users can scroll through the content or tap the arrow to collapse the index bar.
- The arc length of the expanded index bar increases with the number of list items, and a full circle may be formed. On square watches, the index bar adopts a capsule shape.
- In multi-language scenarios, if there are more than 30 characters in the index bar, you can hide some characters and represent them as dots (.). When focus moves to a hidden character, all hidden characters are revealed in the popup.
- To switch from alphabet indexes to localized indexes, tap or scroll to the localized character at the end of the index bar. To switch back, tap or scroll to the English letter at the end of the index bar.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164814.72814752054062062965757453155196:50001231000000:2800:B566A3B133063245488FB4ABCEABB78ABFEDA137A5974E9B18A7535C3E26A6C3.png)

Square watch

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164814.85530731959185246575114038105302:50001231000000:2800:C5E5800EF13FDD7A13B9D85A2E5A7BE82FAE9C641BC883EC6B94A7146CAFC59D.png)

**Visual Rules**

Round watch

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164814.66590145812598489290694973971208:50001231000000:2800:BECB3EC7F9857CAC07291509DB13B7F33F8798FF12765F30E08DC2117517F908.png)

Square watch

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164814.92338589160539832269894730701323:50001231000000:2800:013DA84F54D421417957DBD7EBF7738A82D91957A6EF94109C405D451BD81557.png)

#### Development Documents

[AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer)
