---
title: "布局基础"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-layout-basics-0000001795579413
fileName: design-layout-basics-0000001795579413
lang: cn
section: "设计 > 应用设计 > 通用设计基础 > 布局"
updated: "2026-08-24 11:20:52"
---
# 布局基础

布局不是静态固定的，当显示环境发生变化时，如横竖屏切换、调节字体大小、应用分屏，要及时调整内容的布局方式以适应变化。

通过调用断点系统、栅格系统、媒体查询、自适应布局和响应式布局能力就可以让内容更好地适配显示环境的变化。综合运用布局基础能力，可实现常用页面结构的多设备适配。

随着终端设备形态日益多样化，应用设计需要考虑界面安全区及避让区的属性，适配不同的屏幕尺寸、屏幕方向和设备类型。HarmonyOS在设计之初就面向全场景、全设备进行定义。系统整合了手势、基础交互、视效等维度的基础能力，确保不同终端（手机、平板、手表、IoT 设备等）的交互逻辑和视觉风格高度统一，用户无需重复学习，保证体验最优解。

**布局完整**。设备在折叠/展开或横竖屏切换时，应用窗口的组件、图片、视频等元素应避免出现错位、截断、变形、模糊等问题。

**响应式设计。**避免使用固定像素来作为界面布局或元素尺寸的定义，对于留白空间可以使用弹性布局或增加 Blank 等组件来实现动态伸缩。配合媒体查询、宽度及高度断点来进行动态判断，尽量使用流式排版来进行布局定义。

**移动优先**。将应用需要适配的设备类型或断点区间进行汇总，按照最小到最大的比例进行优先级适配，先保证最小屏幕的内容、功能及界面布局完整性后，再逐步向更大比例设备进行延展和功能适配。极端情况下，需要牺牲部分功能体验，确保最小集的完整呈现。

#### 窗口状态

在 UX 设计中需要针对不同类型设备，或同一类型设备的不同状态来改变布局样式等。状态感知 (媒体查询能力) 提供了丰富的媒体特征监听能力，可以监听应用显示区域变化、横竖屏、深浅色、设备类型等等，状态感知为系统底层能力， UX 设计时只需定义在不同场景下对应的设计表现。

根据响应式布局的场景需要，支持以下四种查询类型：

#### 设备类型

支持手机、平板、电脑、智慧屏、手表多设备类型查询。

在进行多端设计时需要对于一些特殊设备的布局和控件特殊定义，例如智慧屏上的按钮和平板按钮的视觉样式不同，利用设备查询能力能判断当前处于什么设备，以调用对应样式的组件。

#### 窗口宽度/高度

支持设备屏幕宽高查询，对于应用窗口支持自由缩放的设备，也支持应用窗口宽高的实时变换监听。

屏幕、窗口的宽高查询能力将帮助应用判断当前处于什么断点和栅格，从而判断应用架构和界面布局响应何种变化。

#### 折叠屏窗口状态

支持以下折叠屏窗口状态的查询：

- 折叠方式 (内外折/上下折)
- 折痕位置
- 折叠状态 (折叠/开合)
- 悬停状态 (内折悬停/外折悬停)

#### 横竖屏状态

支持横竖屏切换查询。

#### 虚拟像素单位：vp

虚拟像素 (virtual pixel) 是一台设备针对应用而言所具有的虚拟尺寸 (区别于屏幕硬件本身的像素单位)。vp 是灵活的单位，它可在任何屏幕上缩放以具有统一的尺寸体量。它提供了一种灵活的方式来适应不同屏幕密度的显示效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/49i-5_g0TdiB_OX__1QfaA/zh-cn_image_0000001748698576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=717736D8D3E06D2156E309957F6B4A16968EC562E0C1F0265DB386DD2753AD4A)

使用虚拟像素，使 UI 元素在不同密度的设备上具有一致性大小视觉感受

#### 字体像素单位：fp

字体像素 (font pixel)默认情况下与 vp 相同，即默认情况下 1 fp = 1vp。如果用户在设置中选择了更大的字体，字体的实际显示大小就会在 vp 的基础上乘以 scale 系数，即 1 fp = 1 vp * scale。

#### 8vp 网格系统

基于 8vp 为网格的基本单位可以对 UI 界面上元素的大小，位置，对齐方式进行更好的规划，可以构建更有层次感、秩序感，以及多设备上一致的布局效果。一些更小的控件，例如图标大小也可以对齐 4vp 的网格大小。

#### 断点系统

断点以应用窗口宽度和宽高比信息为参照，在宽度和宽高比的维度上分成了几个不同区间 (即不同的断点)。当窗口宽度和宽高比从一个断点变化到另一个断点时，可根据 UX 设计方案实现不同的页面布局效果 (如将页面内容从单列排布调整为双列排布甚至三列排布等) ，以获得更好的显示效果。

在应用进入分屏或多窗模式时，窗口尺寸应为分屏或多窗后的窗口尺寸。

**断点的设计原理**

提升全场景体验，需考虑多种窗口变化连续性。应用页面布局设计时推荐遵循以下原则：

- 原则一：两个宽度相近的窗口，页面布局应相同。
- 原则二：高度相对宽度较小的窗口，可根据宽高比信息来进行横向窗口或类方形窗口的页面布局差异化设计。

因此，系统设计了横向和纵向断点分别代表窗口的不同特征，作为判断页面布局和交互体验的条件：

- 横向断点以窗口宽度值区分，代表窗口宽度实际大小，会影响用户使用和观看的物理尺寸。
- 纵向断点以窗口宽高比区分，代表窗口相对高度，表示横向比例、方形或纵向比例窗口。

**窗口断点**

根据断点系统划分了几种不同的窗口形态范围。通过窗口的宽度及宽高比可以判断当前在哪个断点区间，并切换相对应的应用架构或布局以符合当前窗口交互特征。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/Ez92xehQR7m88AvQ620v-g/zh-cn_image_0000002321861782.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C72654285A7ED0B38A3FBBD5C18591F91562608A3C08F286E8766D37D288E60)

#### 栅格系统

栅格系统是一个多设备下通用的辅助定位系统，栅格给布局提供一种可循的规律，解决多尺寸多设备的动态布局问题。保证各模块各设备的布局一致性。栅格会跟随屏幕尺寸、窗口尺寸、子容器尺寸的变化而动态变化。

**栅格构成**

栅格系统有 Margins (边距) ，Gutters (间距) ， Columns (栅格) 三个属性。

**Margins (边距)：**

Margin 是元素相对窗口左右边缘的距离，决定了内容可展示的整体宽度，是用来控制元素距离屏幕最边缘的距离关系，可以根据不同的窗口容器尺寸定义不同的 Margin 值。

**Gutters (间距)：**

Gutter 是每个 Column 的间距，控制元素和元素之间的距离关系，决定内容间的紧密程度，可以根据不同的窗口容器尺寸定义不同的 Gutters 值，为了保证较好的视觉效果，Gutters 通常的取值不会大于 Margins 的取值。

**Columns (栅格)：**

Column 是内容的占位元素，其数量决定了内容的布局复杂度，Columns 的宽度在保证 Margins 和 Gutters 符合规范的情况下，根据实际窗口的宽度和 Columns 数量自动计算每一个 Columns 的宽度。不同的窗口容器尺寸匹配不同的 Columns 数量来辅助布局定位。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/7Xn6l4B1QIi1-bHo0boNOA/zh-cn_image_0000001748539692.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA443BD1C6B3EB602D22BB5537D0DD577A068543EE22272294CE46829B825402)

**窗口栅格**

窗口栅格系统是系统提供的一种面向多设备高效适配的辅助布局的定位工具。系统将根据窗口容器的水平宽度自动匹配最佳的栅格数量，以达到内容布局的最佳适应。

0 <= 水平 vp < 600 时：4 Columns 栅格；

600 <= 水平 vp < 840 时：8 Columns 栅格；

840 <= 水平 vp 时：12 Columns 栅格；

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/zqS3uUXmTLWWPL6E6uQ_6A/zh-cn_image_0000002321705998.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D6A4524E208563D89894BCB16BBA96C47D2C0598BA035C088D9E97B0A6BB6C3)

栅格定义：

1. 通用型：margin= 16vp，gutter=8vp，column=4 ；宽松型：margin= 16vp，gutter=16vp，column=4
2. margin=24vp，gutter=12vp，column=8
3. margin=32vp，gutter=16vp，column=12
4. margin=32vp，gutter=20vp，column=12

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/czXpPh9GRcWfc5Vaun2PyA/zh-cn_image_0000002321707114.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=37CB6F1D2863F48EBE0E3F18DCDC59AAF4CF28F84C8A2B1C65861B85D8904D73)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/8WSqOzhdQV6OrK_I2GR-aw/zh-cn_image_0000002355625605.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B863FA203AAD3C9183BA452CAFE8AB038BA1743B670764A0768B970C880896E)

栅格最大使用宽度：

最大使用宽度为 2220vp，当窗口不断拉宽大于 2220vp 时，栅格内的内容区范围不再变化，多出的区域左右留白。

#### 系统安全区

安全区定义了界面可完整显示的区域，确保在安全区内的内容不会被硬件挖孔、圆角等因素截断或遮盖。

#### 手机

基于默认布局规则，手机上需避让顶部信号栏、底部导航条安全区、与两侧margin，有需要时预留键盘占据的空间，考虑安全区的嵌入后能最大化信息的展示效率，使用户感知到应用界面为一个整体。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Y5NAk7CiSfmHxP7-BzFYyw/zh-cn_image_0000002314145688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDCA80194FEA86AF0AA9C2C6A3235C8C43E2652B7B31C66579FE2A9C7528BB2D)

当屏幕中包含多个窗口时，如图示窗口高度比例2:1、1:1、与存在悬浮窗的场景，用户难以看清靠近边缘的内容，应考虑在窗口内居中放置主要内容，并避免过于紧凑的界面布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/_lcMZP1rRRylVpgblzhLQw/zh-cn_image_0000002318808696.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=87CF202C9171F8C25D82A54A157DB83BEB54EFC9AEB5261B9A57E69E91BA8CF9)

#### 折叠设备

除顶部信号栏与底部导航条以外，需避免将关键信息放置在折叠设备的转轴区（即折痕处），便于悬停态适配，详情请参阅[悬停态](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/foldable-0000002352875141#section183378919119)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/D9RLlfWXQC-g7yDB5OAkow/zh-cn_image_0000002348146349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB6F199CAA5F9D5068D5639B9D67089B9D676944FC94CB38CE532591C421947E)

折叠设备呈展开态并存在多个窗口时，需考虑分屏布局，使关键信息易识别，核心操作易于使用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/KtufADjfTBKjxEEwWGphjA/zh-cn_image_0000002352763377.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B945FEFC656AC43BEB9E8EBC80AA64E5B4EF3D7D7C109C1FC003C22A2BF47A4)

#### 平板

平板基础布局需避让顶部信号栏、底部导航条安全区、与两侧margin（根据断点规则计算）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/Qcl7aVT0S4-TEXHQI_1YLA/zh-cn_image_0000002352769325.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F68945E29C11E8A9D351B16D2CA6C71F96584DC6CA2D23F72355CBFAFC08EB0)

平板布局应额外考虑横排状态下窗口宽度比例1:2，1:1，与2:1分屏浏览的情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/j7XA4vpxQZSbpYI9SkFLRA/zh-cn_image_0000002318853572.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1C490D76BC973EE64B74C71D1BE88070865DC1F39FFCE6C2AA1154E04FC1139)

#### 智能穿戴

智能穿戴产品的信息布局需要根据设备为圆表或方表，以及当前应用的实际内容进行设计。避让水平屏幕边缘间距的同时，在不同的界面架构中，需要考量垂直布局额外进行避让，详情请见[间隔参数](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/spacing-parameters-0000002202912577)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/Gz5rcYq2QWKFK215AM3KPQ/zh-cn_image_0000002314150244.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B5B3D644DD0939E587048FC7E93B625F6BE15F19561933CA4DB37769DA8099C)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/59N4ZB2tRA6bjIP1IWSZtg/zh-cn_image_0000002354011893.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA4246648D1FB957F4C34357D9437DC1E449B77E0D2D689AC21B19E0FFC608E1)

#### HarmonyOS 设备屏幕尺寸

**手机**

|  |  |  |
| --- | --- | --- |
| **机型** | **尺寸px** | **尺寸vp** |
| Mate 60 | 1216x2688 | 374x826 |
| Mate 60 Pro | 1260x2720 | 388x836 |
| Mate 70 | 1216x2688 | 374x826 |
| Mate 70 Pro | 1316x2832 | 376x810 |
| Mate 80 / Mate 80 Pro | 1280x2832 | 366x809 |
| Mate 80 Pro Max | 1320x2848 | 377x814 |
| Pura 70 | 1256x2760 | 372x818 |
| Pura 70 Pro | 1260x2844 | 373x843 |
| Pura 80 | 1256x2760 | 359x789 |
| Pura 80 Pro | 1276x2848 | 365x814 |
| Pura 90 | 1320x2856 | 377x816 |
| Pura 90 Pro | 1256x2760 | 359x789 |
| Pura 90 Pro Max | 1308x2880 | 374x823 |

**折叠屏**

|  |  |  |
| --- | --- | --- |
| **机型** | **尺寸px** | **尺寸vp** |
| Mate X5 | 1080x2504 | 346x802 |
| Mate X5-展开 | 2224x2496 | 712x798 |
| Mate X6 | 1080x2440 | 360x813 |
| Mate X6-展开 | 2240x2440 | 747x813 |
| Mate X7 | 1080x2444 | 360x815 |
| Mate X7-展开 | 2210x2416 | 737x805 |
| Mate XT/XTs | 1008x2232 | 350x776 |
| Mate XT/XTs-双折展开 | 2048x2232 | 712x776 |
| Mate XT/XTs-三折展开 | 3184x2232 | 1108x776 |

**阔折叠**

|  |  |  |
| --- | --- | --- |
| **机型** | **尺寸px** | **尺寸vp** |
| Pura X | 980x980 | 326x326 |
| Pura X-展开 | 1320x2120 | 440x706 |
| Pura X Max | 1264x1848 | 460x672 |
| Pura X Max-展开 | 2584x1828 | 940x665 |

**平板**

|  |  |  |
| --- | --- | --- |
| **机型** | **尺寸px** | **尺寸vp** |
| MatePad Mini | 2560x1600 | 1078x674 |
| MatePad | 2560x1600 | 1280x800 |
| MatePad Pro | 2880x1920 | 1440x960 |

**电脑**

|  |  |  |
| --- | --- | --- |
| **机型** | **尺寸px** | **尺寸vp** |
| MateBook Pro | 2080x3120 | 1094x1642 |
| MateBook Fold | 1648x2472 | 916x1374 |
| MateBook Fold-展开 | 3296x2472 | 1832x1374 |

**穿戴**

|  |  |  |
| --- | --- | --- |
| **机型** | **尺寸px** | **尺寸vp** |
| 圆表 | 466x466 | 233x233 |
| 方表 | 408x480 | 204x240 |
