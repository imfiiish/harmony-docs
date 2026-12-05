---
title: "Snack Bar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/component_snackbar-0000002340726169
fileName: component_snackbar-0000002340726169
lang: en
section: "Design > App design > Components > Display Components"
updated: "2026-01-27 09:42:50"
---
# Snack Bar

The snack bar component appears at the bottom of the screen or a fixed position. It is used to provide feedback on user actions, state changes, or lightweight notifications. The component can either disappear automatically or allow users to dismiss it manually, without blocking other operations on the page.

For details about the APIs for development, see [HdsSnackBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssnackbar).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174248.86049069249610121986047736150162:50001231000000:2800:7BB1A2D80A3964BFC16B9652CB87EB546F3692E24168F4737DED02A802021041.png)

#### How to Use

**The snack bar is a lightweight popup component.** It displays real-time information and offers simple actions such as **Undo** or **Retry**. It typically appears at the bottom of the screen, does not scroll with the page, and does not interfere with other interactions.

**The snack bar supports two dismissal modes: timed dismissal mode and persistent mode.** In timed dismissal mode, the snack bar can be set to automatically disappear after 5–10 seconds. To minimize disruption, it should also dismiss automatically when the user scrolls. The persistent mode is typically used for important messages, such as login prompts or permission requests. A close button must be provided.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174248.54914450593665888035164549979345:50001231000000:2800:AE0B91129229ED37E6923E6507196A477EC5E8B999B5ACCBE2B4AD127989D88E.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174248.81270093203257792628952065261776:50001231000000:2800:A5744412917FD60E3E2525ADA53C980ABD0637B249073907FACBAABE0D0651EA.png) |
| Timed dismissal mode | persistent mode |

**Visual Rules**

**Visual Effect**

**Use material effects to enhance immersion.** Semi-transparent materials improve the sense of depth while keeping foreground text readable and avoiding overly dominant background colors that could distract from the overall visual experience.

**Use shadows to reinforce spatial hierarchy.** When the bottom message bar floats above content, shadows help distinguish it from the background and emphasize its visual prominence.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174248.15324115149378341440071743429327:50001231000000:2800:103B0940BCB4A25FFA708C04F0CDA3BDD2D3A002862BB51919926388BEAA3286.png)

**System Color Modes**

Snack bar elements support light and dark modes. Foreground elements can adopt the theme color.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174248.47664961626349821724617744603630:50001231000000:2800:C7F0C3675B86BF20C02B031C6CB3C55777144D54D7AD02DA2F32658913FDEDAE.png) Light mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174248.84148757670423472522578805395373:50001231000000:2800:99CB0E512157C83C8AB484FCCAF3190492209C4A7DC21F6887560691F0587F7C.png) Dark mode |

**Layout Principles**

**Mobile Phone (Portrait)**

By default, the snack bar width adapts to the window width based on the device size. The maximum width is calculated as follows: Window or screen width – Margins on both sides. The snack bar can be stretched up to a maximum width of 400 vp.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174249.36382613104900505214795132690327:50001231000000:2800:D4A6E3AE5881893320D7A18A8A013C7D5F0604BD2F2E59EDA966AD8EBD093247.png) Default distance from the bottom navigation bar: 92 vp | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174249.76255273109740109972272620478710:50001231000000:2800:6F12DCFBB788B9C09FC43833DD08CFEA409EAB6B895B773E8ABB01CF69685196.png) Recommended distance when a bottom tab bar exists: 16 vp above the tab bar |

**Mobile Phone (Landscape)**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174249.09355217415471754607382946925965:50001231000000:2800:028A66EECC3B4B7518FD7B3B311C41A375D07DFE0CA6ED79DAEA2674FDC0AA46.png)

The maximum width is 400 vp.

**Tablet**

The bottom spacing follows the same rules as on mobile phones, and the maximum width is 400 vp.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174249.11625874258659330597616213023797:50001231000000:2800:44200E6CBE0F0654433529D03762719A0F7B67D7233431A986EAD74F56833FE5.png) Tablet in landscape mode | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174249.65453274437398467423980654787670:50001231000000:2800:0482EC87916B1543F004EFBF6970D3A5F433C3D0D6A840FBFE58E3479451E5C9.png) Tablet in portrait mode |

**PC**

The rounded corner and shadow specifications for PCs are different from those for mobile phones. By default, the component includes a stroke to enhance visual recognition.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174249.02554476549923977970743889152269:50001231000000:2800:CD7511F986212A21693FECBB4660F08EF7AC6676B93A3C75F01CFD7695E1E944.png)

#### Development Documents

[HdsSnackBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdssnackbar)
