---
title: "Application Architecture and Application Navigation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/application-architecture-0000002202799801
fileName: application-architecture-0000002202799801
lang: en
section: "Design > App design > Device Design > Wearable"
updated: "2025-10-31 09:17:26"
---
# Application Architecture and Application Navigation

Comply with the following specifications when designing the application architecture and navigation.

#### Application Architecture

The information layout must adapt to your application's actual content, with dedicated UI layouts for non-empty-state and empty-state screens. Empty-state layouts exclude navigation elements (such as titles) and employ a minimalist design (image + text) to convey the current UI state.

|  |  |  |  |
| --- | --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.00984062549320836148675799490729:50001231000000:2800:0D34269E2BD60358F13C20B0E922198588ADB8FF4B340F16C12BE743633708D2.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.78995136525872484252642195388681:50001231000000:2800:C5420919332C05BCA09EC249E4DE344821CED3A5489BB93E2D26A8D4A6F2AF2F.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.63077580737746999542013207694079:50001231000000:2800:FC4E9E20D40125492BE7B53D540CDAC2E42DAB1334F01A1AC7B7EA98909623E5.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.61661077628742723369197691803820:50001231000000:2800:1F9293496463AEC9A3123B393EE26412CF877F77586C0A2777F42C7E9E60C716.png) |
| **Title bar + Content area** In general cases, a non-empty screen must clearly inform users of the current application or hierarchy through the title. | **Top button + Content area** When implementing a button for features like add or create, consider using a round button placed on the top of the screen, which can be a floating action button. | **Button + Text description** For an empty-state screen that involves user interactions, place the button and its accompanying text description in the center of the screen. | **Icon + Text description** For an empty-state screen without any operation, the icon and description are displayed in the center of the screen. |

#### Application Navigation

Navigation is mainly used to show the path and notify users of the current location. Currently, there are two major types of application navigation: hierarchical navigation and lateral navigation.

#### Hierarchical Navigation

Hierarchical navigation consists of parent pages and child pages. A parent page can have one or more child pages. Hierarchical navigation enables the UI to clearly present a complex menu with multiple levels and functions as an entry. Based on the primary and secondary relationship of application functions, there are two types of hierarchical navigation on the watch.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.78667707067994315063885558159392:50001231000000:2800:F8C274191AB72D863519306B20EA89F5D43324063ADFA8CBCF1921152CB557E4.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171725.37392296930889491789842907823807:50001231000000:2800:9CB6C648FF1D1FA91FBC7E1CD45EBEED84DD336FC518507CB028CB1B557FAFC6.png) |
| **Home screen with a multifunctional menu** The application presents a multifunctional menu as the landing page, where each child page operates independently. This design allows users to seamlessly explore features without disrupting their primary workflow. | **Home screen displaying only core functionality** The application prioritizes core functionality on the home screen. A simple right-swipe gesture reveals the menu panel, enabling quick access to auxiliary features. |

#### Lateral Navigation

If content to be displayed needs more than one screen, you can spread content across multiple screens at the same level to avoid losing information near the edges of a circular display. Based on the interaction and space extension features of wearables, the lateral navigation is classified into three types: horizontal navigation, vertical navigation, and tile navigation.

|  |  |
| --- | --- |
| **Horizontal navigation** If content to be displayed needs more than one screen, you can spread content horizontally across multiple screens at the same level to avoid losing information near the edges of a circular display. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171726.72686850136000620946871333852190:50001231000000:2800:C89AA63423DB1789A88FB5A4D2DEE0C99B6BC8BB53F75207A756A20CC3FEE393.png) |
| **Vertical navigation** If content to be displayed needs more than one screen, you can spread content vertically across multiple screens at the same level. This is achieved using the vertical navigation, which expands the watch space upwards and downwards. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171726.52984657837837533310100663878900:50001231000000:2800:4DB1889DF3E571CDEB90E5565F7CB76EBBFAECE5A2014409B3E97BBEFB0977D9.png) |
| **Tile navigation** If content to be displayed needs more than one screen, you can tile the content vertically in the extended area of the same page. This is achieved using the tile navigation. Different from the vertical navigation, tile navigation displays content on the same page without a screen switch. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171726.78330756386859888211766387868083:50001231000000:2800:59EBBBC6C257E73AB3FC1C4EF8EC0D462AA1E42B8C6641A38301ADFC76DD9A9A.png) |

#### How to Use

In practice, different navigation types are often combined/used together. Some complex functions need one or two navigation types: mostly hierarchical navigation and lateral navigation.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171726.22395968441003165072941261683542:50001231000000:2800:82E502A005F0B4C2F0EA8CDBF5D04E1DE90F4CE6C2B048CC04A997A464F237C4.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171726.18171664495968671013010554159883:50001231000000:2800:20DC1D0FC869FB835A7F626016361F60A30C2A918CEA6D639C7D228427F59793.png) |
| As shown in the figure, the sports application uses both hierarchical navigation and vertical navigation to display exercise information on the watch. | As shown in the figure, with the recommendation screen as the home screen, Huawei Music on the watch allows users to access secondary navigation panels via a right-swipe gesture. |
