---
title: "Data Panel"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/datapanel-0000001956815481
fileName: datapanel-0000001956815481
lang: en
section: "Design > App design > Components > Display Components"
updated: "2025-10-31 08:48:35"
---
# Data Panel

Traditional data can be transformed into graphs that present information to users in a more intuitive and friendly manner, making it easier for users to get what they need to know. For details about how to develop ring progress data, see [DataPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datapanel). For details about how to develop icon data, see [Gauge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164833.55004364030692078326456039888197:50001231000000:2800:CF0EC9A15017808C9FB6AACBDE7B3FAD3665557CA413A50585F6338723E1A8E8.jpg)

#### How to Use

**Use data panels to display the classification results of data collected by apps.** One example is the change trend of an indicator during a period of time in a chart, such as the stock trend chart and weather temperature change chart. Another example is the comparison of the changes of different datasets during the same period, such as the sales volumes of different products.

**Select a proper data display style.** Different scenarios require different component styles for data structures, such as the overall percentage and multiple data dimensions. If there are many data groups, use a combination of multiple linear progress bars. If there is only one data group, preferentially use a ring.

**Use proper colors.** To display different types of data in an app, mark them in different colors. The color of a data bar must be consistent with the meaning of its displayed data. For example, green indicates ascending, and red indicates descending. Or customize a set of colors to present the color style of the brand.

#### Types

Currently, the component styles for data panels are classified into four types: progress, percentage, range, and line.

|  |  |  |  |
| --- | --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164833.63171606682100588396700326466728:50001231000000:2800:1896D6E7C25FFACF2416EE3551CB95EF0650CD4097A08370C8A079D3C9A4CA2E.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164833.52261812537668576598794347889957:50001231000000:2800:745CE42ED1CCCE8DE4A1F6BA9D3F1F0BB7EF276641B04976E6D912C0826B47CE.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164833.54427351150617374975544113975760:50001231000000:2800:9DD7F71F53EAE7E052EFDCBF5FD93FED0C7A3FC970AD37E657A3E9366BDEB362.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164833.32745836028018533179654966688855:50001231000000:2800:F4078182A05025FAA801530C675DD13773E56F1D47380256110381F75621B3A4.png) |
| **Progress** | **Percentage** | **Range** | **Line** |

During the design, the line width of data bars should be suitable for the screen size, that is, do not make it too thick or too thin. Or you can use visual effects such as gradient colors based on the data meaning to enhance data readability and color fineness. If there are multiple data lines, assign each line with a unique color to avoid confusion.

|  |  |
| --- | --- |
| **Progress** There are two common progress scenarios: indeterminate progress, used when progress is not easily measurable, such as loading network data; determinate progress, used when progress can be tracked in real time, such as downloading an installation package. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164833.94058176879609607141223959266820:50001231000000:2800:1121EB21484D37C3977A6A1C09C6F9F16C5A801FEBAE56FAD8D88C0FC5CAF734.png) |
|  |  |
| **Percentage** The percentage type is used to display the summed statistics of multiple data categories, with the percentage of each data category clearly shown. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164833.74559940255602456508716239207797:50001231000000:2800:D08A36D43186157B4F07C10A5799C0E5BE24F298EA2758CE91CA6C29E2758CE4.png) |
|  |  |
| **Range** The range type is used to display a specific value within a certain range or the actual progress. The two ends of the value ring may respectively show the minimum value and maximum value of the data range. The range component is implemented using the [Gauge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge) component. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164834.80714378998831323153508903575648:50001231000000:2800:1009874ABC79CD8E998756ED3916B8C97EACF35A633F74F026E7D5AA821600D3.png) |
|  |  |
| **Line** By default, the component provides 4 vp tailored rounded corners to meet the display effect in common scenarios. If the data bars are low and rounded corners are large, the data on both sides may be incomplete or difficult to recognize. You can modify the rounded corner size and component height to achieve the line progress bars in different scenarios | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164834.19869173059136271825040690425995:50001231000000:2800:AFFDAE7A9932F965D7BE68545C85BFB23D8B7B09F9679707DC3FBEFF98275091.png) |

#### UI Layout

To ensure that the data ring of the progress or percentage type is responsively changed on different devices, calculate the size of the data ring by following the short edge rule, and then specify the position of the data ring according to the layout such as linear layout or centered layout. The size and position are the key factors of the layout.

**Calculation Rules**

The resource size is determined by the short edge.

Top/Bottom layout in portrait mode: Divide the screen into two parts and compare the width (**w**) and height (**h**). The one with a smaller value is the short edge.

Left/Right layout in landscape mode: Subtracts 48 vp margins from both the left and right edges. Evenly divide the remaining space by percentage. On the narrow part, compare the width (**w**) and height (**h**). The one with a smaller value is the short edge.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164834.44319550345122330214898898600383:50001231000000:2800:4C03E5DA723AFD933751F352F63FC45F87445A1A63E7800CA4F5824F4599BDB0.jpg)

The short edge rule can provide a more appropriate responsive layout based on the screen size.

For a mobile phone in portrait mode, the ring size in the upper part is reduced so that more content can be displayed in the lower part.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164834.26745567400354833052998081238633:50001231000000:2800:B637CFF3EDD3DFCE90F9EACF44BC5E21DA958EDDF28BED9BDB1A0813E8813A0A.jpg)

The display height, width, and rounded corner attributes of the linear data bars are controlled in different containers to provide a component style that better fits the UI layout.

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164834.07625232351440087028269138459652:50001231000000:2800:B72D808DD95603922966301DAB1C897080680A096EB89ABD325898CB11CB7E37.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164834.29064526757808729678863267563509:50001231000000:2800:C751232F2F7C5BA24EFEB609768F9C01DA3918FBD82BE7BD04A321E05AACD443.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164835.39443165681597121577632726136849:50001231000000:2800:7E7862FB03A122FD74BB4C8702E747FDEEAE0ED44626D8192BAEE3328939EF6F.png) |
| Large card or full screen | Small card with high data bars | Small card with narrowed data bars |

#### Development Documents

[DataPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datapanel)

[Gauge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge)
