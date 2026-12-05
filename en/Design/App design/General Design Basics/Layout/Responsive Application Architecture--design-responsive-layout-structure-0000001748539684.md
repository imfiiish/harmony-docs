---
title: "Responsive Application Architecture"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-structure-0000001748539684
fileName: design-responsive-layout-structure-0000001748539684
lang: en
section: "Design > App design > General Design Basics > Layout"
updated: "2025-10-31 08:47:17"
---
# Responsive Application Architecture

The responsive layout is also used for application navigation. When an application window changes, the application navigation manner also changes as the window reaches a corresponding breakpoint value. Interaction usability is improved by adjusting the navigation manner.

#### Side Tab

When the window width reaches the corresponding breakpoint value, the **Tab** component at the bottom can be moved to the left using the orientation layout, which improves the interaction usability on large-sized devices.

Side tabs are applicable to content applications with simple navigation structures, such as music and videos.

If the window width is greater than or equal to 840 vp, the side tabs are recommended, with the navigation options of the side tabs inheriting those of the bottom tabs.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164714.02565491902478811633338813523581:50001231000000:2800:161A80E6E7E6D91BBF668A748B8B36FBC94E582E8F93EDBBFCA1B56067923002.png)

#### Split-View Layout

When the window width reaches the corresponding breakpoint value, the pages in parent-child relationship can be split and displayed in parallel. In this way, the display advantages of the screen on large-sized devices can be fully utilized. The split-view layout is applicable to display Settings and SMS on a wide screen.

If the window width is greater than or equal to 600 vp, the split-view layout is recommended. By default, the width ratio of the two columns is 4:6. In specific scenarios, the width ratio can be set to 5:5 or 6:4.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164715.38564203318280404204405040051006:50001231000000:2800:B0140591658920A42D60FB8423E27C6D1139E231DF95D3E6F4C18446DAF57D77.png)

#### Side Navigation Bar

The side navigation bar is a common navigation mode on large-screen devices. With the side navigation bar employed on the interface, users can switch navigation tabs or entries to improve operation efficiency.

- Bottom tabs to the side navigation bar

If the window width is greater than or equal to 840 vp, the bottom tabs can be switched to the side navigation bar. By default, the side navigation bar is embedded in the window container.

If the bottom tabs are transitioned to a side navigation bar, the navigation bar should be expanded accordingly. This expansion might involve increasing the navigation level, adding new navigation options, or incorporating high-frequency functions. If there are no changes to the navigation options beyond a positional shift, side tabs should be utilized instead.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164715.03192554345380971755954165626514:50001231000000:2800:FB8D41BEF3B63D6711EF0DD0B60DEE29FF1568F04F104BFDE1646F9D8898BE35.png)

- Displaying and hiding the side navigation bar

The side navigation bar is displayed by default. Users can tap the icon on the navigation bar to temporarily collapse the side navigation bar, thereby freeing up more screen space for content display, particularly on large-sized devices.

In special scenarios, the side navigation bar can be fixedly displayed on the left of the page, and the collapse icon is not displayed. The fixed display mode does not support the floating display and requires the window width be greater than or equal to 840 vp.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164715.36527699009153127488522379946306:50001231000000:2800:397374AB6BA4B7ED9F1C059883E4BDB94CD4019FF4EC43C13DFE6A9E785F6BA4.png) Side navigation bar displayed | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164715.01407819501215127795277930705290:50001231000000:2800:97E7765AA6F2FD0BE636890795481A8CEF0B5C9A8CF9A7C2D0140E16F42BA4AE.png) Side navigation bar collapsed |

- Embedded and floating display of the side navigation bar

The side navigation bar supports two display modes: embedded and floating. On a large-sized device that supports free window scaling, the display mode is switched when the corresponding breakpoint value is reached based on the window width change.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164715.97845074993968066521757015460401:50001231000000:2800:025615BD2C724D4BDB47834D49E8805949F17BDAED68E8062299B0B3476CFFDF.png) Window width ≥ 840 vp | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164716.22396410073664501450492389363603:50001231000000:2800:82D6B52F1F1424D2710E48624E249B49E5A867EBC166211234419583EE60C5BA.png) Window width ≤ 840 vp |
