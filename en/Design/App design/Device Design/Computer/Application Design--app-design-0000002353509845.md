---
title: "Application Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/app-design-0000002353509845
fileName: app-design-0000002353509845
lang: en
section: "Design > App design > Device Design > Computer"
updated: "2026-02-13 07:50:00"
---
# Application Design

The content area of an application window is used to display information. You need to select the application layout, component elements, and responsive layout based on the service type.

#### Application Layout

Currently, there are three common application layouts on computers.

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154957.35752350887760649045262495399824:50001231000000:2800:9EE063D15DDE14DC5D47363461CCE26A6A374062E0DB16936BF88C60F4794E27.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154957.02442328351064798081964289238532:50001231000000:2800:BEBEF0977C440716F88440E04662425815893663EC587CFB64032C80F44AE98C.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154957.69818077698552532312067172069859:50001231000000:2800:586FFBF4E53F71C7C3C093DECDB29FB9C5810F444318F770A949EA8314B3B27B.png) |
| Single-column layout | Dual-column layout | Triple-column layout |

#### Single-Column Layout

Single-column layout is suitable for applications that have simple hierarchical relationships and focus on content presentation efficiency. You can add a menu bar and toolbar to the top area of the application window to allow for complex operations so that users can focus on the main task area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154957.33806176777533922254579875951833:50001231000000:2800:80FA09F5B5D034D397AEC956EE85B16F1E4FD2B8F3BF509967D3EBFF2DA2C435.png)

#### Dual-Column Layout

This layout applies to applications with a parent-child hierarchical structure and allows them to efficiently display information in the form of a list on the left and content on the right.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154957.01869270867390961700327573599950:50001231000000:2800:6322160176ED6539BC24EF55F3B33CC0D495D429836FA5B2E2A5C7E418DDB4B8.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154958.41066066460735823863990842567599:50001231000000:2800:379493F102A41501C6E99CF62201EE3725DCCAC3AD91FD7E03B74A78CDCDC11C.png) |
| When the content area is a level-1 interface, the title bar and column are displayed at the same level. | When the content area is not a level-1 interface, the back button is displayed together with the title bar. |

The dual-column layout also applies to most mobile applications adapted to large-screen devices. During adaptation, the bottom tab is adapted to the side navigation, the content area on the right occupies a large proportion, and the content and component elements are richer and freer.

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154958.66342303821992833259749631003919:50001231000000:2800:6B2CFFF94C43FEB7AA4A6EE1AEA9E6BC90AED703887E3C24B8A5B3A3130834D1.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154958.76669623491067567972965908905012:50001231000000:2800:84319C2587EF1DF9E58A603DF3238EB24E6F12536DC5160502D958997925759A.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154958.68954576053141370309117941623959:50001231000000:2800:E5649F9A230E441FD130C3F83D1091250FE77BFC17DFE2B0B727FC873568045E.png) |
| Example: drawer button on the left + toolbar on the right | Example: complex composition of the toolbar and search box on the right | Example: segment buttons in the middle of the content area |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154958.99504978829449630295674202233189:50001231000000:2800:FA50D17B15901482CDD9BB419787A320357B8E5674938190EAE3BFCD1D79BE10.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154958.59814638823183898835957460736835:50001231000000:2800:8FD9688BFABA465C082674F100FD79F88D5919D876EF9E6CF3C365DBB03759D1.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154959.04229689129638964014559260033000:50001231000000:2800:99607674ED84E73473FDB0DF1E5A0B3FCCDD39BF727A801D9FD322C4CA85741A.png) |
| Weather | AppGallery | Calendar |

When an application is adapted to a computer window, the side navigation bar is recommended. The navigation bar can carry more information, improving information presentation efficiency and better meeting the use scenarios of an efficiency-oriented device.

#### Triple-Column Layout

This layout is suitable for applications with progressive navigation and complex hierarchical structures, such as office applications and IM social applications.

**Composition**

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Element | Description | Display Area |
| **1** | Drawer button | Collapses the side navigation bar, which is configured based on service requirements. | B Column (list area) |
| **2** | Title bar button | By default, the title bar on the left is not displayed in the content area. Only icons and buttons on the right are displayed. A maximum of three icons are supported. The extra icons are displayed in the last icon (more icon). | B Column (list area) |
| **3** | Zoom-in button | This button can be configured when the non-level-1 interface can be expanded to the entire screen. | C Column (content area) |
| **4** | Toolbar | A maximum of six icons are supported. The extra icons are displayed in the last icon (more icon). | C Column (content area) |

- A common three-column window contains column A (side navigation bar), column B (list area), and column C (content area).
- Other component elements in the window are arranged along the bottom of the column, such as the search entry in column B and the title bar in column C.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154959.50604952214767906692707269539413:50001231000000:2800:5489EDE064667A7DCE2ECC382BBE031458534744F93CC90AF397E948DB014494.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154959.84507049513364915231388240332221:50001231000000:2800:DBAB27E5A06979E9F3F469040CF0F2E2A3148F456D811C6244D5EA3D3E46F76C.png) |
| Window column elements | Example of other window component elements |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213154959.26115172871052199637314185734885:50001231000000:2800:9DCC408BAB07543A483C6D2EE521EC93EF25A22B4ABD74B7B03BBA1CF7EC189C.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155000.63575020613067847566014949073019:50001231000000:2800:B6D11EC4C865DA25139EBDC0CAFCFC9C6C51EA745B753819BAE14F6F63204064.png) |
| Email | Notepad |

#### Layout Switching

- When an application uses the side navigation bar, a drawer button can be offered to allow users to collapse and expand the sidebar, providing a more flexible task operation area.
- To clearly indicate the interface hierarchy after a collapse, the collapsed column B can contain a title bar, whose content should be consistent with the name of the list in column A.
- Users can also directly drag the edge of the column to switch the layout. For details, see Breakpoint System.

#### Using Polymorphic Components

Components of computers are inherited from those of mobile phones, which are extended and adapted for keyboard-mouse and touch interactions, ensuring seamless cross-device compatibility. For example, on a computer, you can add a component description by using a cursor hover state. For details about how to use the components, see the differentiated description of computer components in [Components](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/general_overview-0000001929599380).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155000.78140561096491225987612939162369:50001231000000:2800:FD9E724405820B1738FA76CB217DAF02AAE0D7BC1D910724004182A026473CE1.png)

#### Multi-Window Collaboration

Computers provide a larger display space and more precise interaction operations. During design, you can fully utilize multi-window capabilities to enhance the concurrent task processing capability of applications.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155000.55603687116696188721243038581975:50001231000000:2800:066F10D115C7CBB7082A14CB442E157D2600F54E99C353B5268AC28FB8429F1B.png)
