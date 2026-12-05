---
title: "Segmented Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/segmentbutton-0000001929853292
fileName: segmentbutton-0000001929853292
lang: en
section: "Design > App design > Components > Selection Components"
updated: "2025-10-31 08:48:26"
---
# Segmented Button

Segmented buttons are used to group and categorize content. They allow users to activate one or more options within a set. For details about the APIs for development, see [SegmentButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164824.85100348614750393364344538231079:50001231000000:2800:99ED2384E785AEB30DA2B474045DEA9913BFA6B14311951696792FF911AE299C.jpg)

#### How to Use

**The segmented button allows users to select one or more options from a group.** On mobile phones, limit the number of options to five. On larger-screen devices, limit it to seven. For a large number of categories, consider using [subtabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#subtabbarstyle9).

**Although each option of the segmented button can be activated, do not use it for editing scenarios.** For example, do not use functions such as deleting, adding, or selecting multiple options in the segmented button. In addition, do not use it for level-1 navigation. For primary navigation, use the [bottom tab](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#bottomtabbarstyle9) to switch the UI.

**The segmented button is usually placed in the application layout and can be displayed below the title bar or above the bottom tab.** By default, the width of a component reaches the container width. You can also customize the width of a component to meet service requirements.

**Each option can display text or icons.** To facilitate reading and understanding, the content in the same component must be in the same format, that is, plain text or combination of icons and text. In addition, the text content should be simplified. Due to the limited space, the text should not be hidden or truncated.

#### Type

Segmented buttons can be categorized as tabs, single-choice, or multi-choice, depending on the use case. In [SegmentButtonOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#segmentbuttonoptions), specify the segmented button style using the **type** property: [tab](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#tab) for sliding tabs, and [capsule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#capsule) for active buttons. When using the capsule type, you must specify whether **multiply** is enabled to determine whether the segmented button supports multiple selections.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164824.48720388071898935310463724221771:50001231000000:2800:BD9F6B886A5EDAB9B0622F29A23C692A70702F77EC1897495588C1F3BA0AEEEF.png)

For tab-type segmented buttons, the default background is white, and selecting a tab switches the entire page content. For single-select and multi-select segmented buttons, the default background is blue, and selecting an option only changes the current view or state without navigating to a different page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164825.36351215861027656453675263786277:50001231000000:2800:8A74E252988241270798E90F6A8E58C07803D218E6E3672AE675FE176CB56301.png)

You can also combine the icon and text styles. You can customize the style by configuring the related properties of [SegmentButtonIconItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#segmentbuttonitemoptionsarray).

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164825.36242584684476507594523413641139:50001231000000:2800:511A787D693C757146313511C9B17617185A8E55C8F3BBFF7CDE7FFFCC33A182.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164825.53475217714553266380732085700857:50001231000000:2800:EBEB98EF6CD0EBEC5E8A9CA4D0DE366804939074FF163D8D9D3BD560800597C2.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164825.85701938412211762115538163740783:50001231000000:2800:E931A8B12A7ABA53FA4D7994B6D3664CA47B947DDCE3309060EA4E1C64FCCF24.png) |
| **Tab-type segmented button** Used to quickly switch between pages. | **Single-select segmented button** Used to select options in a form. The options are text, icon, icon+text, and image+text. | **Multi-select segmented button** Multi-select segmented buttons can be used for a group of buttons that share the same function, such as selecting text styles. |

#### Layout Principles

**Mobile Phone**

**Portrait**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164825.64391019626070349450164126517356:50001231000000:2800:A1C6404BC48E8F1EC182863E43F92C0281BC615A4CCE8ACE5D745AF9C15BC884.png)

**Landscape**

The maximum value is 448 vp in landscape mode.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164825.56853838009244776954445844291747:50001231000000:2800:58ECA44A399B000CF19B62E8CB3BE0DC84454F078CADAAA3FB52386F9A453397.png)

Comply with the same specifications on sheets.

In the scenario where the maximum width of the sheet is 480 vp, the distance between the two sides of the segmented button and the sheet is 16 vp so that the width of the segmented button is the same as that of the full screen displayed.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164825.39821365328006944984808936197827:50001231000000:2800:7B1606200426D7836C0704DEB61B6F6DFE17CF0C0347A8382B6468F79DEED3D3.png)

**Tablet**

**Adaptation Rules**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164825.31667909082638450483892118902512:50001231000000:2800:E01F08E55B447DDCA515CE9F4EFD75C7461287A9FD5BF5B505C1C93802ADAF4F.png)

On a larger screen, the maximum width of a button is 448 vp, and the width does not change with the screen scaling.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164826.68478876231408160733286700180561:50001231000000:2800:D85FD528716BCAB8FE185D62719351CA5742489679A7F6D037884B487DC6B70A.png)

In window-based scenarios such as the sheet, the same rule is used. The maximum button width is 448 vp, which is calculated by subtracting 16 vp on both sides from the container width.

**PC**

On PCs, segmented buttons use smaller rounded corners to match the device style.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164826.14937826256531072217934934974860:50001231000000:2800:542A8AEC651E11621F1BA095396D3B325BEE5A5A0E6A1496680C41E639FDEF4D.png)

For tab-type segmented buttons, the default background is white, and selecting a tab switches the entire page content. For single-select and multi-select segmented buttons, the default background is blue, and selecting an option only changes the current view or state without navigating to a different page.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164826.29294268344022460543014842664542:50001231000000:2800:BE3DDAE6AC19C5C2BA3CAB07E6213040D14D92F96CCFA8316E57BCA444B6B01E.png)

You can combine icon-only and text-only styles, or use an icon-and-text combination. Customize these styles by configuring the component's relevant attributes.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164826.63713748200621259331186748017200:50001231000000:2800:7E89B55C418F74A4EC9C7F68F44131AD7BC98218018A2B3DDD8F135A80600BA4.png)

The width follows the same specifications as on other devices, with a maximum of 448 vp.

#### Development Documents

[SegmentButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton)

[ChipGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup)
