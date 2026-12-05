---
title: "Application UX Standards for Wearables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-wearable-0000002503475023
fileName: ux-guidelines-wearable-0000002503475023
lang: en
section: "Design > App design > Application UX Experience Standards"
updated: "2025-11-28 10:36:20"
---
# Application UX Standards for Wearables

Standards listed in this topic are specific to wearables (including circular and square screens). Additionally, applications must comply with standards applicable to wearables in *Application UX Standards for General Devices*.

8.1 UI Layout

|  |  |  |
| --- | --- | --- |
| Standard No. | 8.1.1 | Circular screen margin |
| Standard Description | To prevent text truncation and difficult tapping of buttons on the screen, safe margins must be set. For circular screen applications, center-aligned text is recommended: Element margin from the left screen edge: 26 vp Element margin from the right screen edge: 26 vp Element margin from the top screen edge: 20 vp Element margin from the bottom screen edge: 6 vp Bottom margin for long pages when scrolled to the end: 40 vp ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183619.14900770402475115990094553787337:50001231000000:2800:B6716E08490AEDC3AEA204887BC86C705101BD5360E47A2B7857C472277D57E2.png) |  |
| Test Method | Open the application on all supported device types. Obtain the margin measurements from all four screen edges and check if they meet the requirements. |  |
| Determination Criteria | When the application is in full-screen mode, verify that all key interactive elements are positioned outside the defined safe margins. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | No system capability is required. Follow the design specifications. |  |

|  |  |  |
| --- | --- | --- |
| Standard No. | 8.1.2 | Square screen margin |
| Standard Description | To prevent text truncation and difficult tapping of buttons on the screen, safe margins must be set. For square screen applications, left-aligned text is recommended: Element margin from the left screen edge: 12 vp Element margin from the right screen edge: 12 vp Element margin from the top screen edge: 12 vp Element margin from the bottom screen edge: 6 vp Bottom margin for long pages when scrolled to the end: 36 vp ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183619.98190319925703196213478456708562:50001231000000:2800:0AFFEC70CAC72065321AFB80B5F1257F3537BFC0FC1131AF6AC97164AF68C77B.png) |  |
| Test Method | Open the application on all supported device types. Obtain the margin measurements from all four screen edges and check if they meet the requirements. |  |
| Determination Criteria | When the application is in full-screen mode, verify that all key interactive elements are positioned outside the defined safe margins. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | No system capability is required. Follow the design specifications. |  |

8.2 Page Indicator

|  |  |  |
| --- | --- | --- |
| Standard No. | 8.2.1 | Page indicator on circular screens |
| Standard Description | When a page has multiple sub-categories and the content of each sub-category can be fully displayed on one screen without truncation, **Swiper** indicators must be used for clear navigation. As shown in the figure, use horizontal page indicators for pages with a horizontal layout and vertical page indicators for those with a vertical layout. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183619.21076520742923862254894230727884:50001231000000:2800:39CFCD9B2C74CD6B2101DC8AA908F27E6AF0D8283E371C123DA4BDE35CE559B6.png) |  |
| Test Method | Open the application on all supported device types. Swipe vertically/horizontally to switch between sub-category pages and verify that the **Swiper** indicators meet the requirements. |  |
| Determination Criteria | Upon initial entry and during screen switching, verify that the page displays **Swiper** indicators, with the number of indicators matching the number of pages and switching synchronously. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [ArcSwiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper). |  |

|  |  |  |
| --- | --- | --- |
| Standard No. | 8.2.2 | Page indicator on square screens |
| Standard Description | When a page has multiple sub-categories and the content of each sub-category can be fully displayed on one screen without truncation, **Swiper** indicators must be used for clear navigation. As shown in the figure, use horizontal page indicators for pages with a horizontal layout and vertical page indicators for those with a vertical layout. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183619.79794288653972626760309264616734:50001231000000:2800:DDC988E3E3013F04004747F5A6347296AED148E3ACF5C8DCF72EDC51382F6906.png) Vertical page indicators: vertically centered, width of 5 vp, spacing of 4 vp, primary focus length of 14 vp, and margin of 2 vp. Horizontal page indicators: horizontally centered, height of 5 vp, spacing of 4 vp, primary focus length of 10 vp, and margin of 6 vp. |  |
| Test Method | Open the application on all supported device types. Swipe vertically/horizontally to switch between sub-category pages and verify that the **Swiper** indicators meet the requirements. |  |
| Determination Criteria | Upon initial entry and during screen switching, verify that the page displays **Swiper** indicators, with the number of indicators matching the number of pages and switching synchronously. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | No system capability is required. Follow the design specifications. |  |

8.3 List Scaling on Circular Screens

|  |  |  |
| --- | --- | --- |
| Standard No. | 8.3 | List scaling on circular screens |
| Standard Description | When a page contains two or more long lists, a scaling effect must be applied. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183619.14102379628280337456728558170709:50001231000000:2800:11E16288E20D0A867E905CC086742AB17BDD65F2B5C5BD964037FE2EBADAB1BD.png) |  |
| Test Method | Open the application on all supported device types. Access long list scenarios and verify that the list scaling capability meets the requirements. |  |
| Determination Criteria | The centered list item is scaled to a fixed 108%. Other list items are scaled down progressively as their distance from the center point increases. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | For details, see [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist). |  |

8.4 Application Icon

|  |  |  |
| --- | --- | --- |
| Standard No. | 8.4 | Application icon |
| Standard Description | Application icons for wearables must be circular, non-layered, with 1 px internal padding on all sides. The overall dimensions must be 152 px × 152 px. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251128183620.79146607443798608036053030110548:50001231000000:2800:5D8F5A61CCDFF07975FB9B6BFA78181E99537D1E1948D3FF950EE65197EC00D1.png) |  |
| Test Method | Obtain the icon shape and dimensions information from the application list and message notifications and check the display effect of the application icon on devices. |  |
| Determination Criteria | The application icon is displayed properly and completely, without noticeable blurring, stretching, compression, or aliasing. |  |
| Standard Level | Mandatory |  |
| Applicable Device Type | Wearables |  |
| Special Items to Be Considered | None |  |
| System Capability | Design specifications |  |
