---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/practices-overview-0000001746498066
fileName: practices-overview-0000001746498066
lang: cn
section: "设计 > 应用设计 > 应用设计最佳实践"
updated: "2026-08-14 09:41:15"
---
# 概述

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/e3_tSWmfSEe65o1d2Ywydw/zh-cn_image_0000002594449514.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C8F26B4768B853748CD529FC3C0D9BBF4EBDE8A058651025E88968D95A88817)

随着终端设备形态日益多样化，应用设计需要考虑界面能适配不同的屏幕尺寸、屏幕方向和设备类型。同时还需要保持多设备体验的连续性，改善多端独立的设计、尽可能降低开发者的工作量和维护成本。基于此 Harmony OS 为设计师提供了面向多设备的设计指南，让设计师在进行多端设计时有一套科学的方法，最大限度地减少设计的工作量，保障多端设计在一定程度的一致性。同时 Harmony OS 也提供了对应的技术能力，帮助开发者快速地进行多端应用设计。

本指南结合用户在多端设备上的历史交互习惯、各场景下的使用诉求等，进行了一些设计方法的总结，主要包括如下几个部分：

- 基础要求：在多设备应用设计中需要遵守的基础体验要求，如果不满足基础要求，则会极大损害用户的使用体验。
- 响应式布局：针对部分常见的界面元素提出了宽屏设备上的响应式布局设计范式，避免简单拉伸、放大等导致的一些体验问题。
- 增值体验：在多设备应用设计中可以考虑更多体验上的变化，在合适的场景下提供增值的体验
- 场景化设计参考：针对具体垂类场景应用给出了场景内典型页面的设计建议，方便设计师进行更有针对性的参考和选用。

#### 基础要求

- 导航适配
- 横竖屏&挖孔适配
- 多窗适配
- 弹出框适配
- 键鼠适配
- 体验评估标准

#### 导航适配

**底部导航&侧边导航**

通常手机和折叠屏使用底部页签导航；平板及其他宽屏设备使用侧边页签或侧边栏导航。调用鸿蒙系统提供的控件可自动适配该导航规则。

底部导航&侧边导航的详细设计规范，请参阅[典型布局场景 - 页签栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout)。

|  |
| --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/gDEtaJl9TjKEEStY0jh1Ig/zh-cn_image_0000002594612410.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FCD65145A5754450E27351B8FAC061AE64AAF143162089F8BA0311307436F4D) |

**底部导航条适配**

移动端设备应用内的底部页签、底部工具栏、底部文本，或底部悬浮按钮需要自动抬高避让底部导航条。应用内的可滚动内容，可直接显示在导航条下方，仅当滚动到内容的最底部时需要向上抬高避免被底部导航条遮挡。调用鸿蒙控件，可自动实现以上导航条的避让规格。

沉浸式页面，例如全屏播放视频、游戏、阅读等场景下，超过 2 秒自动隐藏底部导航条，从底部上滑或从顶部下滑可触发恢复显示底部导航条。导航条适配规范&开发指南，请参阅 [系统特性 - 导航条](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/ZkRPapHlQM-OQP_81E6Ebg/zh-cn_image_0000002624971871.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=51BA946C8E5F82B0323497B8588ABF93AB03052FE20BF6C9E6F49C8B0C9BEB5A)

#### 横竖屏&挖孔适配

手机和折叠屏折叠态的应用通常需要适配竖屏布局。仅部分特殊场景例如横屏游戏、长视频需要适配横屏布局。

折叠屏展开态、平板上，应用需要同时适配横屏和竖屏布局。

当设备尺寸比例接近 1:1 时，建议横竖屏使用相同或相近的布局；

当设备尺寸比例差异大时，横竖屏可以使用不同的布局，从而提供更好的使用体验，例如横屏后自动分栏或横屏后自动露出右侧的辅助信息等。

横竖屏适配过程中，需要考虑核心内容或重要交互不要被挖孔区遮挡，如果被遮挡则进行局部内容等避让；可滚动内容或非核心信息无需专门避让挖孔区；要避免因为避让挖孔导致左右侧留白不一致。

|  |
| --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/-9AwdfIfRZO8Iw0plaoBcw/zh-cn_image_0000002594454870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=25B015F6C1A2F576E5FDC1FA0F36B82ACD7ACF8920B5F927BF04F68830AB6533) |

#### 多窗适配

手机和折叠屏折叠态，应用需要适配竖向悬浮窗、上下分屏。仅部分特殊场景例如横屏游戏、长视频，需要适配横向悬浮窗。折叠屏展开态，在以上基础外还需要适配上下分屏。

平板及更宽的设备上 ，应用需要适配自由窗口 (即可任意拖大、拖小、拖宽、拖窄) ，横屏时支持左右分屏，竖屏时支持上下分屏，且支持分屏比例的自由调节。

在多端设备上，长视频、直播、会议、通话等场景，需要支持画中画。多窗的适配设计规范，请参阅[智慧多窗应用适配指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/multi-window-guide)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/pYSXt5gTRZiESsUiFQU8tw/zh-cn_image_0000002625056691.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=366A333725CB74196DD6BF3E97A6C73ECC38A85FCD27689EFCC5351D0767917E)

|  |
| --- |
|  |

#### 弹出框适配

建议调用系统的弹出框控件，避免在宽屏设备上弹出框过宽或过高的问题。

若应用自定义弹出框尺寸，则建议在 8 栅格及以上的设备上，弹出框最宽不超过400vp ；宽屏设备上弹出框的物理高度不超过手机上的该弹出框高度的 1.5 倍。

#### 键鼠适配

平板及更宽的设备上的应用需要进行基础的鼠标、键盘等适配。详细的人机交互要求和适配规则，请参阅 [人机交互](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/hmi-overview-0000001795410269)。

#### 体验评估标准

UX 体验的基础要求和评估标准，请参阅 [应用UX体验标准](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-overview-0000001760867048)。

#### 响应式布局

应用内的页签、搜索、入口图标、广告图、列表、卡片、图片、内容模块等可以灵活地通过形变、延伸布局、重复布局、挪移布局、宫格布局、瀑布流布局等进行宽屏设备上的响应式适配，以达到最佳的信息量和舒适的浏览体验。

布局相关的设计规则，请参阅[响应式布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout)。

- 子页签&搜索
- 入口图标
- 广告图
- 列表
- 卡片
- 详情大图
- 内容模块

#### 子页签&搜索

手机和折叠屏折叠态，搜索和子页签分两排显示。

折叠屏展开态、平板及更宽的设备上 等 ，子页签和搜索可以同一排显示，搜索框根据子页签数量的多少而自适应调整长度。

|  |
| --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/A12AH9RlRzyfBn5KcwsDaA/zh-cn_image_0000002594618332.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EDA67BFA2BA4387836E1C1FEE48E08E4E1720208C65166BF5D32BC05D1F5FF7) |

#### 入口图标

在多端设备上，建议 1 行显示的入口图标数量限制在一定范围内。例如在折叠屏和平板竖屏上一排图标不超过 8 个，在平板横屏上一排图标不超过 13 个，要避免一排图标过多导致信息过密。

|  |
| --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/_zmCiuY9SJGwaOk4pjHPIA/zh-cn_image_0000002330765206.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=565E1DB021DD25B538042C8877F134C821EB19A63BB6327E93E271B16C516158) |

#### 广告图

**卡片广告**

在宽屏设备上建议使用延伸布局和形变进行卡片广告的响应式适配。

例如手机上一张广告卡片，在折叠屏可显示两张广告卡片，在平板显示三张广告卡片。同时基于各端的物理尺寸可进行广告卡片的自适应形变，在宽屏设备上广告卡片更长，在窄屏设备上广告卡片更高。

|  |
| --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/kSn1Q8tyRTej705JXPQryQ/zh-cn_image_0000002364843361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3222FBEDC4712898E1B6E7A84DA5F3EF8DEF1335859FFB549CC8C9F2FC56655) |

**沉浸广告**

音视频等应用，为提供更沉浸的影音娱乐体验，可使用沉浸广告图效果。

应用使用沉浸广告时，建议沉浸广告的背景和广告内容元素分为多个图层，且为宽屏设备提供更长的背景图，或通过智能裁剪为不同宽度的设备裁剪出合适高度的背景图。保持背景图横向铺满整个设备宽度，且要避免背景图过高。广告的图片、文本等内容元素在宽屏设备上响应式布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/BXZ2OivKTdq5sJUP74pL9g/zh-cn_image_0000002624977827.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=73A23FE94723DE8C107650ACF5105E667561CA51EA27864695E8B9A12C5D462C)

|  |
| --- |
|  |

金融理财、生活服务等类型的应用也经常使用沉浸广告图打造更好的营销氛围。需要考虑为多端提供一个适宜的沉浸广告高度，避免在宽屏设备上等比放大导致整个广告过高，导致首屏的信息量过少。

折叠屏和平板横屏时，建议沉浸广告图不超过 0.5 倍的屏幕高度，平板竖屏时建议沉浸广告图不超过 0.4 倍的屏幕高度。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/R-y4V3VER9StpDCc81ynDg/zh-cn_image_0000002594458546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DA3A93A6F451CE7DFBBC3E9D5EB520C73DE52B859707594128385B2259EE0AF)

#### 列表

**列表的重复布局**

在宽屏设备上，为避免结构过于单调且信息量过少，可通过重复布局来改善页面的浏览舒适度和使用效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/5DX02-HSQjKdbAoQvkJXDw/zh-cn_image_0000002364803481.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=A194E021646BAC68478CAFB85810004DC6F9094DF5A722EC6F604E05095A24FE)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/rrl2Ds-qQt2xcxnbzOesjw/zh-cn_image_0000002330925050.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E327B24C98F56C1979ECAB184DCC4DC15536CC20496358A22CFF34513BFAD66)

**列表的挪移布局**

列表结构中的大视频或单张大图片，在宽屏设备上也可以通过图文挪移布局来避免视频或图片显示过大。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/l3VGth6FQ4ykyjuZBY_i1Q/zh-cn_image_0000002364843381.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=09CAE6C6957DE12DE46C47B9C221F0583256606474CC323FE447C4121E92E921)

**列表变瀑布流或宫格**

可以通过从列表到宫格或瀑布流的布局变化，带来宽屏设备上更舒适的增值阅读体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/zm63Q8rAQsa0nbXehtqG_Q/zh-cn_image_0000002594458778.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=D589F7FED3DE559360E3DA0D00CF9340DB476A02A8D87E339DA3E75629A79034)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/gKBK3QxiQr6Gv1QJZqkkhg/zh-cn_image_0000002625058343.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BB98018AB191F9964930316E1B0819CCB107DB49DBE0F26EB0C28DB2276C0CA)

#### 卡片

手机上的单列的卡片，在宽屏设备上，通过分栏 + 瀑布流/宫格布局的方式进行显示适配，提升浏览效率且提供舒适布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/cMX6F-JqQm66AxnTTthUKQ/zh-cn_image_0000002624978361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A823809535392C3CC64F99AE4CCC7075B1A52AA34CB3311B902EE9BA7A989BD)

#### 详情大图

在宽屏设备上，页面内的大图可以通过延伸布局或挪移布局进行适配。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/BWoPFy1MSPOiaevItCVC2Q/zh-cn_image_0000002594620420.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA6B30DE30CCE76CAB519238C9581F1317BBDA6EA3451CE32BB3A3771D22C325)

#### 内容模块

同一个设备上，也可以根据多个模块的内容尺寸进行自适应的挪移布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/TM84HXlPScS_dMVB1GNfjg/zh-cn_image_0000002624980313.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD33B16AA86F0AE4D34CD1908ACDEEB9CBBED5C0344EFC7B7746BF77DF253DCC)

#### 增值体验

1. 沉浸体验：沉浸广告、沉浸浏览、沉浸观影
2. 高效体验：分栏、应用内分屏、缩放
3. 轻交互：浅层窗口、临时双窗、长按预览
4. 跟手交互：跟手弹框、跟手输入
5. 悬停体验：悬停适配、悬停创新

#### 沉浸体验

**沉浸广告**

音视频等应用，为提供更沉浸的影音娱乐体验，或电商购物、金融理财、生活服务等应用为营造营销氛围感，可使用沉浸广告图效果。使用沉浸广告图时，广告图的背景和广告内容元素需要分层，并根据设备的屏幕宽度进行自适应布局。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/AKqXCgisSI21TPEbj3oOPw/zh-cn_image_0000002625060737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A9B408869D997BA771471BCBA6B7A4DA35E37A91461581A5942B075D1598CC9)

|  |
| --- |
|  |

**沉浸浏览**

新闻阅读、社交资讯、生活服务、电商、办公等类型的内容，在详情页浏览内容时，可以通过上滑隐藏标题栏、工具栏，下滑或停留超过一定时长恢复显示标题栏、工具栏的方式，提供更沉浸的浏览体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/4CMQaQBlQxGLXisj-qgrpA/zh-cn_image_0000002594621168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=0688F4665409F5DAA0381843AF979EBD5499D1A9D3BF2BFFE3CCC727D9D09E9F)

|  |
| --- |
|  |

**沉浸观影**

全屏播放视频时，建议提供以下两种体验。

1 ) 减少屏幕旋转。例如在接近方形的折叠屏上，点击全屏播放按钮时，需要避免屏幕旋转导致的观影体验中断。

2 ) 减少弹幕对视频内容的遮挡。例如当屏幕内有黑边时，尽量在上方的黑边显示弹幕，当屏幕内没有黑边时，需要避免弹幕显示过多导致严重影响观影体验。

|  |
| --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/zNMxkDn7ROK4Wn2upwTWGA/zh-cn_image_0000002330925046.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2EE7AE9D1D42336BE3BC9F3DDB8B01CC4A2E6B1BB1B2D39EF78CA6A68D45AEB) |

#### 高效体验

**分栏**

8 栅格以上的设备可支持分栏，适用的设备包括手机横屏、折叠屏、平板及更宽的设备上 等。

办公类、效率型、IM 社交类应用适用于分栏布局，例如自研应用中的邮件、日历、备忘录、文件管理、设置、短信、畅连、联系人等。金融类、电商购物类部分页面，也可以通过分栏提升宽屏上的使用效率。

分栏布局时，允许应用内通过点击“全屏”按钮，从分栏切换至临时全屏或点击“缩小”按钮，从临时全屏恢复分栏。

分栏设计规范，请参阅[响应式应用架构](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-responsive-layout-structure-0000001748539684)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/4wOfofs-RCWQqj0k-621_A/zh-cn_image_0000002625060981.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CD7DDC7FCA8668BFC163D947D066161B213F58C97D4F6AE2CFC35378972CF00)

**应用内分屏**

文档编辑、阅读、购物、IM 对话、通话等场景，通常需要进行多个内容对比或多个任务协同。

此类场景下，建议通过页面内的“分屏”按钮触发任务分屏。形成分屏后，“分屏”按钮自动切换为“全屏”按钮，点击“全屏”按钮，即退出另一侧的分屏任务，让当前焦点所在的任务回到全屏。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/39SH8UZGTN-e3U6t3EhUyw/zh-cn_image_0000002624980875.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEA38BA0A184364C85B997E7B54EAAEBAA0F4F2D309903AE2CDABFE312EF91F0)

**缩放**

瀑布流或宫格布局，建议支持通过双指缩放进行布局列数的调整，从而满足效率型和大图浏览型的不同用户诉求。

新闻详情、网页详情、笔记、文档等图文阅读类页面，建议支持通过双指缩放调整文字大小。

双指缩放的设计规范，请参阅[人机交互 - 手势](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/hmi-touchscreen-0000001928273206)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/Fh9jv7_ITpmy8tdU1BjRzQ/zh-cn_image_0000002625061095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBFA3B1501F48D8333C3659FAEE9DBA54AB17A11975446BF07CF20020F5DA31B)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/KonGP5AlSPeNtHlQ5mLxzA/zh-cn_image_0000002594621690.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F49C7CE5C0DC855AE202B81760EC1186C70EBBE8485A546E666E60AF479E799)

#### 轻交互

**浅层窗口**

简单的新建、筛选、添加、浏览，或临时的支付、登录、设置等页面，可以通过浅层窗口避免在宽屏设备上大幅度的页面跳转带来的体验中断。应用可根据自身业务诉求考虑需要调用半模态控件的场景，并选择适合的半模态控件，从而达到浅层窗口的体验。可根据业务特性，采用以下三种浅层窗口样式中的一种。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/BLrhVDIvQpSsKlTZMFX86w/zh-cn_image_0000002330925062.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE040E28EADF24BF31F58583FA14C76E19BD2EFFABA920E6F069AA2E225D42D8)

|  |
| --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/rdBolO-3QJq7ZQS4DHVtog/zh-cn_image_0000002624981165.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C4641A0EBC7ADFE4DC087C2D7720C275E98460F0670F3274849188B51A6CDBB) |

**侧边面板**

除浅层窗口外，在购物、浏览图片、浏览短视频、查看长视频等场景，可通过侧边面板实现边看边评、边看边买等便捷任务处理的轻交互体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/1B8g8b6WREeHY4aBU4O_MQ/zh-cn_image_0000002594461818.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=494E459C294057749A8BD4D732FFFF9690984FC248C7E3560979312EAE76EE84)

**长按预览**

系统提供了长按预览的控件能力，接入控件后可以针对视频、附件等卡片实现长按预览播放、长按预览查看详情的体验，且可以在菜单中加入常用功能。

长按预览菜单的设计规范，请参阅[人机交互 - 手势](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/hmi-touchscreen-0000001928273206)。

|  |
| --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/H5Ag4e-9QYunOmooDNYrNQ/zh-cn_image_0000002624981307.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C32C707C7BD421AD25B976B4D67E675F9CA14A86C14853606A557A4202A1BEA) |

#### 跟手交互

**跟手弹框**

折叠屏展开态和平板的屏幕尺寸较大，弹出框上的操作按钮不易触达。建议针对折叠屏展开态、平板等大尺寸的设备，提供跟手的弹出框。

跟手弹出框需要满足以下条件：

1 ) 仅适用于宽度和高度均>= 8 栅格的设备。

2 ) 是点击顶部，或底部的标题栏/工具栏上的图标/按钮等触发的弹出框，则使用该跟手弹出框样式。

3 ) 跟手的弹框默认和触发按钮左右居中对齐，无法居中对齐时靠近边缘对齐。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/R7-xaa8JS3CXjm46-1ph_g/zh-cn_image_0000002625061527.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9DD33CEA22FC417B65A10D7781F718560D377766A375F7E4966B0A3F65F670F)

#### 折叠屏悬停

折叠屏产品具有独特的悬停态，即用户可以将产品半折后立在桌面上，实现免手持的体验。悬停态场景非常适合不需要频繁进行交互的任务，例如视频通话、播放视频、拍照、听歌等。

悬停态时，中间弯折区域难以操作且显示内容会变形，因此建议页面内容进行折痕区避让适配。建议上半屏内容由中线向上避让 16vp (3 毫米)、下半屏内容由中线向下避让 40vp (7 毫米)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/Ypt3F6EsSkef6rOYiAFGqA/zh-cn_image_0000002594622002.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B69A054E30A9FFC8B68DA20C790762284869503A82EE06D4121BD2441951B25)

悬停态若触发应用内的弹出框、半模态等操作型控件，建议交互型控件在下半屏显示；若触发跟随上下文的控件，例如菜单等，建议跟随触发元素的位置显示。控件高度需要根据悬停态的屏幕尺寸进行最大高度的适配。

悬停态价值场景&适配规范，请参阅[悬停态](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/foldable-0000002352875141#section183378919119)。
