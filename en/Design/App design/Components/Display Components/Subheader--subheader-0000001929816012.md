---
title: "Subheader"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/subheader-0000001929816012
fileName: subheader-0000001929816012
lang: en
section: "Design > App design > Components > Display Components"
updated: "2025-10-31 08:48:03"
---
# Subheader

Subheaders are used to structure the layout by marking sections and providing concise summaries of what these sections contain. For details about the style and attribute configuration of subheaders, see [SubHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164802.44464068589911300798840889645487:50001231000000:2800:FA08836C8E0EB50D934FE6504F9F70EAEC2ACE17CE6F927C629A614EB96C5991.jpg)

#### How to Use

Subheaders are textual elements designed to display secondary titles or group headings. They are typically located at the top of grouped content, providing an overview and facilitating further actions. For example, on the settings page, they can be used to categorize options. Subheaders are also used in content-rich pages, often with a **More** option on the right side, allowing users to navigate to other pages.

Subheaders should be succinct and to the point, ideally not longer than 4–5 words to maintain a clean UI layout and help users quickly scan and comprehend the content. There should be a clear visual hierarchy between subheaders and main titles, which can be achieved through variations in font size, color, and weight. In addition, ensure that there is adequate spacing between the subheader and the following content for better readability.

For functional options on the right side of a subheader, consider using a text button when there is only one option and icon buttons when there are multiple options. For scenarios requiring navigation to a new page, for example, reading or music playlist scenarios, adopt the convention of appending a right arrow to the **More** label. Stick to a single subheader style across your app UI to improve the comfort of reading and align user expectations with the functionality of the UI.

**Types**

Subheaders come in two main flavors: list subheaders and content subheaders. The primary distinction between them is the size, color, and font weight of the text they display.

List subheaders feature smaller text with subdued color contrast, making them suitable for efficiency-driven UIs, such as settings pages, where they group and describe various features. These subheaders should serve as subtle design elements and not stand out too prominently.

On the other hand, content subheaders are used in content-rich pages with larger text and bolder font weights, making them more noticeable and ideal for drawing attention to key content areas within the app.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164802.54290129791503287873396170480838:50001231000000:2800:32043E2AF18CD618B59D7397AE35D04778771C7F6508A6D81EC54D65CFC2C4F8.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164802.78171882195345264404075290263026:50001231000000:2800:F91004EB6AA8CF31093FDB45E46DE13451E9C210931083B5DC00A8A3B5D94F67.png) |
| List subheader | Content subheader |

**Default Style**

Subheaders, as composite components, consist of left- and right-side elements, which you can customize for various layouts.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164802.37489397211667649834830865112478:50001231000000:2800:2822D1564D311A0A6CFF080A150D07C09394A629BEFFE514D7F01BC985853884.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164802.98201827171868683518786783917577:50001231000000:2800:4600EE7F42E9286AB53A60F6AC08DD0B6F6E520D4066CD2DF16B06CE937042BD.png) |
| **Left-Side Elements** The left side typically displays text content divided into primary and secondary titles, both of which can be used independently. | **Right-Side Elements** The right side mainly features functional elements intended to perform actions. These elements are primarily activated through touch events that trigger navigation or execute commands. |

**Layout Principles**

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164802.50271280406504938409203727942417:50001231000000:2800:71CBC7D87FD4E66DA642F1A1B93D42EF5144B33569EEAAEDC8A5E2AFC2F20693.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164803.31634291417822499882010803408821:50001231000000:2800:BA93C9F82A727D871B04E3D5870218092A7180BB1961BC54F70E50E48D9B9203.png) |
| List subheaders may be displayed directly on the UI or in a card view. Regardless of the presentation, list subheaders are always aligned with the text. | Where a card layout is not used, subheaders are aligned left and right with the text by default, following the device's default margin settings. |
|  |  |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164803.45328841917554223248833458242411:50001231000000:2800:6414856CC64DA1CE6EAB751807235D274640989E7E2A480D30057A0924C36C07.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164803.42439758318534089023768799403878:50001231000000:2800:B777532EB1E8EB9EBADE1EAB1D2BF5E866FD17BA25577DF3AAB62371B6700D1F.png) |
| Content subheaders are always aligned with the grid, card, or image edges on the UI. When displayed above multiple grids, content subheaders are aligned left with the grid edges. | In card views, content subheaders have a default padding of 12 vp on both sides. |

**Subheader on Wearables**

In addition to the preceding guidelines, subheaders on wearables are subject to the following rules.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164803.77871197140321554752924334317623:50001231000000:2800:E273CD6F0C6EC4BC6A2CE4434247370646E648D3C55E599BB42798AA1491D552.png)

**Visual Rules**

· Make sure the text is center-aligned and bottom-aligned.

· The normal font size is 15 vp. If the text is too long, try wrapping it to a maximum of three lines first. If it still does not fit, decrease the font size by three points. Truncate the text if necessary.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164803.01414183639597194957714396242379:50001231000000:2800:8C3CB3E6F0BAA4AAC37405A5674BF2436F60F1539F1C94A7D4750C97CCA2B29F.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164803.86447602416488211671232263139947:50001231000000:2800:999EF29A6C5CF1403F898AAB917FFF743CB092A78EAF24F01E4E282AAB63B57E.png)

#### Development Documents

[SubHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader)
