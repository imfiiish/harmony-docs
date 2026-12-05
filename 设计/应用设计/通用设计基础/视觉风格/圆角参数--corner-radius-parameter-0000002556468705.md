---
title: "圆角参数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/corner-radius-parameter-0000002556468705
fileName: corner-radius-parameter-0000002556468705
lang: cn
section: "设计 > 应用设计 > 通用设计基础 > 视觉风格"
updated: "2026-08-12 05:57:52"
---
# 圆角参数

圆角是UI设计中对矩形的直角边缘进行圆弧化处理的视觉规范，用于定义容器或控件的边角样式。

在视觉效果上，圆角能够带来一定的活力，并可以起到多种核心作用，包括软化界面锐利感、降低视觉压迫感，明确控件层级与边界，优化触控区域识别性，提升操作舒适度与可访问性，传递产品友好、专业、现代的品牌调性等。

通过设定圆角半径控制圆弧曲率，按控件层级设定固定半径，可以统一界面风格、提升视觉亲和力与触控体验，是现代设计系统的基础视觉属性。

#### 圆角使用原则

圆角的分层构建与使用，核心是建立不同视觉层级间的有序关联，同时确保同一层级的圆角保持统一。

#### 同层统一

为保障界面视觉秩序，同一功能层级、同一类型的控件或容器，需采用一致的圆角半径，避免视觉混乱。

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/rM4lTju0S7m98-oBxbiZ_A/zh-cn_image_0000002556777747.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A0A84A98F1DAAEDF426DBB44298CD6AE8A860C0955E25BB1CABD0A56633FD3C) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/WwMeA6ViQdi3BKhSPAPg7Q/zh-cn_image_0000002525777814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=742281D397B5A7F1AC7AE6116D2AE627CFCB4EBA245D3229506786EB757F3483) 推荐 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/9Sqs156bSa-R5lT3woTH5w/zh-cn_image_0000002556897713.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=F05DE90F108FC4E4526987F69F722C334208A90EEEE76AFE2E1E3009B16825B6) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/XQCTriQZR92H4y4deSFsMw/zh-cn_image_0000002525617872.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=2994EF672ECC8E502F6F6339608CBADB4A3E00CF0100F2797FFCE9B1DA1EE586) 不推荐 |
| 同一类型控件圆角相同 | 同一类型控件圆角不同 |

#### 层级正相关

圆角半径与界面元素的视觉、功能层级呈正相关，层级越高，圆角半径越大，例如半模态、弹出框等顶层元素圆角 > 图片、标签、角标等小控件，以此明确界面层级关系，提升视觉辨识度。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/H6lzssOCQ0SNh6Zwmwr_QQ/zh-cn_image_0000002547781416.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=5575A87303CEE3012CC23DFA9161E287C270D8F2CF6389D822BAC111F869A25D)

#### 通用圆角尺寸

HarmonyOS 视觉系统目前最常使用的圆角参数，广泛应用于图标、卡片、按钮、菜单、半模态、弹出框等场景。

|  |  |  |
| --- | --- | --- |
| **圆角示意图** | **数值** | **场景** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/NXe_UAcCTOShhQBcUzWwlA/zh-cn_image_0000002525321714.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=E97A20EFBF2603EAC4E2BC8FC574EA367F86D8A5B8B508562E49DD61E4DEBFC3) | 4vp | 系统通用超小圆角，适用于标签和角标等 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/pMeLhgIDRL6NDcYnCOAeew/zh-cn_image_0000002525320292.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=4535DBF31DD3C2AE4ED7A4A79703443EFEAE4655FAB32F54AC19AD0F93733DCE) | 8vp | 系统通用小圆角，适用于各类图片和图标等 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/Zl-sC_YgShmf08qiBh6JsQ/zh-cn_image_0000002556521563.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D66D36A3B32C47612ED18A8C4023A07C860760E60F708AF9E1C289DE364C2E0) | 16vp | 系统通用圆角，适用于通知卡片和内容容器等 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/452b-s3gShqEvrXOZ5xBqg/zh-cn_image_0000002525481648.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3D4DB47F5B187E6AAE9CD6B32457EBB36DB2585017EB39D3DD51EA346FE2EB4) | 20vp | 系统通用大圆角，适用于按钮和菜单等 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/WV9J5DwaQjS2xA1yWiF0DQ/zh-cn_image_0000002556361597.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=62DF0576EE50CD388F0A406DB34CFC423C025CDE3014AAB524ABE39047F04560) | 32vp | 系统通用超大圆角，适用于半模态和弹出框等 |

#### 通用圆角使用场景示例

#### 系统通用超小圆角

4vp，适用于界面中尺寸较小、起到辅助标识作用的元素，用于弱化边缘锐利感，保持整体精致、紧凑的视觉效果。

典型场景：标签、角标、小型状态标识、迷你图标背景、细小型控件等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/Ja6MjMAfTMGHEbNfmX_w8w/zh-cn_image_0000002556688061.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F2B0C3F5BE735BD5217FE66CAF9FFCBE535E741E68FF32B4C4A3155EFC734B1)

#### 系统通用小圆角

8vp，作为系统基础圆角，适用于各类常规展示类元素，保证视觉柔和、统一，是界面中使用频率较高的基础规格。

典型场景：各类图片、图标、小尺寸容器、列表内模块、基础功能控件等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/Fig_FKm4SuGUO22_xz3kUQ/zh-cn_image_0000002525528150.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F551CF03DE6026FCBC6964AB56F97877E2016BC6DCA2FF0C508EC4D4E89C33A)

#### 系统通用圆角

16vp，适用于需要突出信息、具备一定独立性的中层级容器与提示类组件，增强界面层次与可读性。

典型场景：通知卡片、普通卡片、内容容器、中型功能面板等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/V1MfK33FQvKZMCFBM6qm2Q/zh-cn_image_0000002556568083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=09C4AF81EA413BCBC77DFAFD290BDA9916AA12E40CEAAB8546EDEC5686832A0C)

#### 系统通用大圆角

20vp，适用于高频交互、需要清晰可点击感知的功能型元素，提升操作辨识度与友好度。

典型场景：按钮、菜单、选项卡、功能入口、常用交互控件等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/31h_oJvJQC-Lia9NqW1N5w/zh-cn_image_0000002525368212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDA5D6329E02DA83B34E15C819C318E8A5E483FDB720DEBB586A73DAA6959EB3)

#### 系统通用超大圆角

32vp，适用于高层级、强聚焦、占据较大视觉比重的弹出与半浮层类组件，强化层级感与现代感。

典型场景：半模态弹窗、大型弹出框、顶层浮层、重点展示容器等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/vRrYEmLFStquZaSP_3lC0Q/zh-cn_image_0000002525363476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A86E15EF34110C93E059F46D244C4DFD470C347BFC2E4BE63A3B36430FE6A60)

#### 系统圆角Token全量表

|  |  |
| --- | --- |
| **Token** | **数值** |
| corner_radius_none | 0 |
| corner_radius_level1 | 2 |
| corner_radius_level2 | 4 |
| corner_radius_level3 | 6 |
| corner_radius_level4 | 8 |
| corner_radius_level5 | 10 |
| corner_radius_level6 | 12 |
| corner_radius_level7 | 14 |
| corner_radius_level8 | 16 |
| corner_radius_level9 | 18 |
| corner_radius_level10 | 20 |
| corner_radius_level11 | 22 |
| corner_radius_level12 | 24 |
| corner_radius_level13 | 26 |
| corner_radius_level16 | 32 |
| corner_radius_level18 | 36 |
