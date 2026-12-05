---
title: "系统架构"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/smart-cockpit-system-architecture-0000002623086005
fileName: smart-cockpit-system-architecture-0000002623086005
lang: cn
section: "设计 > 应用设计 > 针对多设备设计 > 智能座舱"
updated: "2026-06-12 08:55:07"
---
# 系统架构

#### 桌面架构

#### 桌面层级

桌面架构是智能座舱屏幕依据交互权重、视觉优先级划分的界面交互逻辑。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/ZxQL85CPREO9m3LHJjYFZw/zh-cn_image_0000002622978063.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CDC5C190220C3FEA4BA388BD3F12210D91AA8A9843109860B9720BF71CD7167)

从屏幕顶部下滑，可拉出控制中心。

点击状态栏时间显示/桌面时钟组件，可进入AOD/屏保。

双指捏合/长按空白处，可进入桌面编辑（包含主题、卡片、壁纸设置）。

点击3D百变空间卡片，可进入3D百变空间。

长按工具栏，可进入工具栏编辑。

**通知/Toast**

通知/Toast是轻量化临时提示组件，用于推送状态变更、消息提醒、操作反馈，包含通知弹窗、Toast文字提示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/IkXpsushQyu1Qv7d7bDBpg/zh-cn_image_0000002592498632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9CD2EC026287044888F166D5B7163B648DEBDFD32B3B6672713BCA1B29C6F7C)

**PIP**

PIP画中画是以小窗口形式悬浮展示的独立画面，典型应用为窄道影像、倒车影像、视频小窗等行车及影音画面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/qTbo7HheSfGi4Imof_e4wA/zh-cn_image_0000002623098191.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C4E4C35AC44A8ACAFA5185CDD32BD83CF2D1ADB147E943736F798763A11D1EA)

#### 桌面卡片

#### 卡片简介

将 HarmonyOS 应用和元服务的重要信息以卡片的形式展示在桌面，用户可通过快捷手势使用卡片，通过轻量交互行为实现服务直达、减少层级跳转的目的。卡片的核心理念在于提供用户容易使用且一目了然的信息内容，将智慧化能力融入到服务卡片的体验中供用户选择。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/qAoYFSdeRneKrc0tNJe7UQ/zh-cn_image_0000002592658556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EDCBF7A7CEC2655FFB910A5A01DEB139DA3CD7C6EBF2748369F0088C5F83DF6)

**卡片尺寸与基本参数**

卡片按照桌面宫格布局，以4*10与4*12分为3种尺寸。不同大小屏幕之间卡片比例拉通。移动端（PAD）卡片可在车机平台复用，但必须严格遵循车机卡片设计规范。复用过程中需特别注意处理不同屏幕尺寸和显示比例带来的适配差异，并确保所有设计元素、交互逻辑及信息层级均符合车机特定的显示、操作及安全要求。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/482ajQ_aR0-JPHeVVcp8LA/zh-cn_image_0000002622978067.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F0AA8A68F1A5742FFFDD0687493CFB739962A4350A270DF3BA22677B1464689)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/WhRFGRi7RN6WeBVlgIDRTw/zh-cn_image_0000002592498636.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=A62C409F0738DB06207FC1A355E421057D43468CA12B28278F1EF8FC387EC5B7)

**卡片圆角**

卡片圆角半径统一为 16vp。设计时须保证卡片信息在卡片边距范围内，确保核心信息及关键视觉元素始终完整显示于安全区，避免因圆角剪裁导致内容缺失或被遮挡。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/oFqJvdeNQVOpHopA3vZDMw/zh-cn_image_0000002623098197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C00B66C20A70F94168B70006DEEA05271A86CD4D1E48ED0206098B31A00B530)

**卡片边距**

车机卡片边距分为内容边距与控件边距。其中内容边距为12vp；控件边距为8vp。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/5GJyH99aT4KWxav9GejaRQ/zh-cn_image_0000002592658560.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=A895147E9B010A7C13DBD4DC9204B64C190FCDA7266A7CDDCCF362E824D015B7)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/Q4uITTyORaqUSvQuJVIpvQ/zh-cn_image_0000002622978073.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A4E8C3E2E1BBD5CEFD3AC51DB5B0F371B1B29223247547133FF733795FC8A3D)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/0eWSKbjjQCmIrHoEIGTKFg/zh-cn_image_0000002592498640.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0A67F1CB49485684B75C8B7896A6FB57843042F768AFCFC7A17FD9117C26898)

**卡片色彩**

文本色彩跟随车机系统色彩，与手机保持一致。特殊卡片色彩定制化。

a.卡片基础背景色彩

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/4Tw7tJtVQzmSvVUe1ALm8Q/zh-cn_image_0000002623098199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=510FDAE7AAE993EDBB2DA40D83FEF0C1B5B879F51DD483B0262F7FFF770FA147)

b.卡片按钮图标色彩

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/bLlBZGgeRQug5Sl-c5RKqQ/zh-cn_image_0000002592658562.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=D31987318850B162337BE09BEE5A6AA230E20349C17E168DFA864C0B6F90A0E5)

c.文字色彩

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/dl_h-vOASCebm20Z70uc8Q/zh-cn_image_0000002622978075.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=48D8A369EEB89FE2594AF1FC7FA3E6F63DA3E670C9E7757DEA48988BCEA95217)

**卡片字号**

卡片内可展示空间较小，在字号使用上尽量避免使用大字号。保证内容信息在界面中可以被明确区分且易于识别即可。合理运用 Regular、Medium、Semi-bold、Bold 字重在卡片内的关系，帮助用户在阅读相对复杂的信息卡片时能够及时做出筛选。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/kPKNNc7zRd-sWYrP_5vk2g/zh-cn_image_0000002592498642.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=93631297093D36D539D540024860D413430FB754AF79C23AA61E3388CD4F8E91)

**卡片配图尺寸**

卡片配图大小应遵循以下尺寸规则，避免卡片配图影响标题与正文的正常阅读。配图主体物长度占卡片总长度的0.6倍左右。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/-w0QgoSlQh-ljc-AlT9DEw/zh-cn_image_0000002623098201.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=80F690980E342741934495577C297F19B9DC8135B87143B3449B83AC4CD5F7F8)

**卡片配图分类**

卡片配图应本着直观、简约、统一的效果进行设计。配图分为插画配图与预览图。

a. 插画

插画风格，分为写实风格插画与抽象风格插画。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/A3BgaF4MSJ6VUHupku6PeQ/zh-cn_image_0000002592658564.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E70054A3E8105B5210B467420D769AA6B48FA09B09BF2967F74F5E8DA4B7312)

b. 预览图

预览图包含3D配图、主题与封面图等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/WxMxjdnqQbeFv3nniImRfw/zh-cn_image_0000002622978077.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=241C6CE9A395A005D43034C5F8C0EC0D26EE48EE489ECED7A943FBF4F054FC5B)

**卡片按钮使用原则与样式**

1.卡片按钮类型

卡片中需要点击操作的元素，尺寸不得小于 24vp，热区大小不得小于 32vp，确保用户点击的准确性。卡片按钮样式类别分为分段按钮与独立按钮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/sCQFcMhqT5apbB73HNaGDA/zh-cn_image_0000002592498644.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B48E4C59B0ADD43A3F47264CE3AA4B6E7AD4FF0548C30D39E82F80477F90E59)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/SZwXPCeMRRiFLw7336j21Q/zh-cn_image_0000002623098203.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=A19DE02D05A6C2769D8BA3B68D5571156C7E7527A7B20AE2019E2723FFDDDC92)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/W65h7lOSSCuQAD4bfBrpMg/zh-cn_image_0000002592658566.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=07965331C310E7922CCD29FA0323F381E635AEB96826EB29203EE136D1D86912)

2.按钮状态与形式

按钮分为初始态、选中态、按压态与不可用态四种状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/Iu4OjLxSR_CtRR_6cXHGzA/zh-cn_image_0000002622978079.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7E7D8208BF3D44696FF22EB9377FFD7EEA5C7CA18AD1A83F09CB8107795B360)

#### 数据可视化

**概述**

面向座舱中控桌面，将底层数据转化为卡片可视化图形，让原本隐藏在数据中的驾驶与车辆信息，以直观、友好、视线友好的方式直达用户。在驾驶场景下，这能有效缩短信息获取路径，提升交互效率，同时不分散驾驶注意力。

**如何使用**

部分功能的桌面卡片会基于应用所收集的数据，将其处理结果以可视化形式呈现。例如能量，胎压。这类卡片不仅展示数据的整体参数，也能呈现某一指标在特定时间段内的变化趋势，从而帮助用户快速掌握关键信息。同时，卡片还支持快捷操作，并在用户操作后提供清晰的视觉反馈，进一步增强人车交互的直观性与响应感。

**1.选择合适的数据展示样式。**针对不同场景下数据结构，有的可能是单一功能的进度，有的可能展示不同状态，因此，需要针对数据结构的不同选择合适的组件样式。

**2.合理使用颜色。**数据条控件的颜色应与所展示数据的含义相符，如绿色表示充电。或是可自定义一组套系色彩，呈现功能自己的色彩风格，如不同颜色代表不同空气质量状态。

**类别**

目前数据可视化分为进度、范围、图例，文字四大类型。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/Pgu8xAPMSdCQoEQAwa7bKg/zh-cn_image_0000002592498646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=877A341E9C2653D0F906E15978AD078D6E225FDA84062092999DEE3CE0F17D65)

在进行设计时可以根据数据含义使用渐变色等视觉效果，增强数据可读性和色彩的细腻程度。当存在多种状态和数据时，应为不同阶段分配独特的颜色，避免混淆。

a.进度类

适用于显示实时进度，在数据有进度变化时使用，如充电进度，导航。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/JxdBoBzgSIurA-df3Ysnbw/zh-cn_image_0000002623098205.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=DECEACD37CB2D53E6CF6C2B114444663DA56BFD87B0F30EB4160841A930B7F06)

b.范围类

适用于显示一定数值范围内的某个具体数值或实际进度情况。数值环的两侧可分别指示数据范围的最小值和最大值，如空气质量，氧气浓度。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/vQEL2oIaQZ6FJyf0_nlTxg/zh-cn_image_0000002592658568.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A47DF09E33F6D79C64C8ECAD32CF597988BC8CFEBE3E2AF9E827FBF0C072660)

c.图例类

图例用于帮助用户理解抽象视觉属性与数据含义的映射，做到信息文字的简化同时便于理解，例如胎压显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/n8EWktAGSOeBClQPvuwYag/zh-cn_image_0000002622978081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B8878899B7913989FDD6683CA2027792E96D7CF662DBDC8E6A1E952FB8CE68C)

d.数据类

纯文字类桌面卡片适用于信息本质是简短、数字或状态描述的场景，用户主要任务是快速阅读、核对。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/dLxwQsH0RKWoHqMgNLQNlA/zh-cn_image_0000002592498648.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=E99D787361A6E0996F1E47D1AF6251AF88FC024A27303ED218F59B481ECFF101)

**卡片可视化布局**

1.左右布局

当卡片顶部信息层包含标题和按钮的情况且控件范围为正方形的可视化图形时，建议使用左右布局，需间隔卡片边缘12vp，并视情况保持间距。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/DZodOvsxQ3qjhrQtkIZ8AA/zh-cn_image_0000002623098207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=75EC905117D13BC4DAD1FD245C76A27A4AB1FF781AC6125837ADA874E0E97C16)

2.居中布局

当卡片顶部信息层包含标题无按钮的情况适用于大多数控件类型，建议使用居中布局，需间隔卡片边缘12vp，并视情况保持间距。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/w6NXJnz0QAyxoY_vCn9Ctw/zh-cn_image_0000002592658570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CF15E7FEF1A5B82C125BF0650D087A3E087394FB55A0A674A18D65D805D5396)

3.底部布局

当卡片顶部信息层包含标题无按钮的情况且为条形控件，建议使用底部布局，需间隔卡片边缘12vp。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/gai2_UXeS065REG1Q7fBnQ/zh-cn_image_0000002622978083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE6CA509E7A36D389FE136B2EBD8EFBBAE7291F941E82D5233B40786F2A4AC67)

#### 播控中心

**媒体播控**

媒体播控用于显示当前设备正在播放的音视频媒体信息，以及帮助用户高效快捷地管理媒体内容的播放。

媒体播控可用于音乐、视频播放，直播，听书，网页流媒体播放等多种场景，并在不同场景下针对性地提供不同功能与统一的界面体验。

座舱媒体播控共有2种尺寸：即2*2和2*4。

**播控模板构成**

播控卡片模板由媒体信息和播控功能两类内容组成。

**媒体信息**

媒体信息是媒体内容自有的属性类信息，不因用户的播放行为而改变。

媒体信息包括：

1.标题（主、副标题）；

2.歌词；

3.封面图片；

4.资源标签；

5.歌单；

**播控功能**

播控功能是用于控制、管理媒体播放的系统能力。根据媒体内容类型，或应用服务不同，提供给用户的播控功能也会有差异。

播控功能包括：

6.播放/暂停；

7.上一首/下一首；

8.收藏；

10.切换播放模式；

11.播放进度；

12.切换应用资源；

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/AAssmjFvQTiaV8h1gum-2w/zh-cn_image_0000002592498650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=18D780AE8A28C48C1E4FB5ACF97F6971E943157AE72BD229B999247A3800CC95)

#### 多窗口分屏

应用需支持 3 种窗口尺寸，全屏、2/3屏、1/3屏，布局可对应参考平板、折叠机、手机竖屏。应用可支持无级调节功能（推荐）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/6mc0NoQ_Q--2e5rtrSsUKA/zh-cn_image_0000002623098209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E0B6A8F6D2A5BB69DED635709ADE901F04AE5E93BC05E906EA3086686412753)
