---
title: "多设备地图导航界面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-navigation
fileName: multi-travel-navigation
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 多设备界面开发案例"
updated: "2026-11-30 08:00:19"
---
# 多设备地图导航界面

#### 概述

本文从当前常见的多设备应用场景中，选取地图导航应用作为典型案例，详细介绍“一多”在实际开发中的应用。

地图导航应用的核心，是实现地图画布、地点搜索、路线规划与导航状态这四大模块间的流畅切换与稳定协同。既要保障用户在不同设备上打开应用时，获得连续一致的搜索与导航体验，避免搜索面板遮挡地图Logo、定位按钮和路线信息，同时也要充分利用折叠屏、平板和电脑的大窗口能力，获得更好的视觉观感与交互体验。

当前应用已适配的设备包括：直板机、双折叠（Mate X系列）、三折叠、阔折叠、平板和电脑。

开发者在开发地图导航应用前，需要进行前置开发准备：

- 申请位置权限，可参考申请位置权限开发指导；
- 开通地图服务，可参考Map Kit指南中的开发准备；
- 若需体验实况窗功能，可参考Live View Kit（实况窗服务）中的开发准备。

在阅读本文前，建议开发者先了解[ArkUI（方舟UI框架）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui)和[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)相关知识。

下文将从UX设计、工程管理、页面开发三个角度，详细介绍地图导航应用在多设备开发中的最佳实践，为开发者提供可参考的落地思路。

- UX设计：介绍地图导航应用在不同设备上的交互逻辑和通用设计要点，可供同类地图导航应用开发者直接参考复用。
- 工程管理：推荐“一多”应用采用分层架构，通过清晰的目录结构组织地图容器、地点探索、实况窗和产品入口。
- 移动端页面、电脑端页面：按照实际应用开发流程，以页面为基本单元，分别讲解移动端、电脑端页面在窗口适配、页面开发、交互开发及功能开发等环节的设计思路与具体实现方法。

#### UX设计

出行导航类场景通常包含查询地点信息、路线建议、导航、打车等核心功能，用户可以通过悬浮面板体验到面板与底层地图间的交互，围绕此核心场景，此类应用有如下特点：

- 手机使用底部半模态面板，其他设备上使用侧边半模态面板。
- 面板支持多档位高度滑动调节。
- 面板默认高度，需要依据屏幕尺寸的不同而有所区分，充分发挥屏幕尺寸优势。
- 折叠屏&平板上侧边的半模态面板支持用户自行拖拽至左侧或右侧位置。
- 建议折叠屏和平板等宽屏设备上，Tab放置在半模态面板内。

地图导航应用的UX设计可参考[出行导航类](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/travel-and-navigation-0000001957391017)多设备响应式设计指南，设计参考图如下所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/h_tqmLeqSVuAudih_Gleew/zh-cn_image_0000002584589316.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DA78733378B64BF24C8DA83A0996C44271DDE7735EC6C122B0BEBFC1194104A)

#### 工程管理

考虑到“一多”工程代码的复用性和可维护性，推荐开发者使用分层架构组织代码工程。分层架构将项目工程划分为产品定制层（products）、基础特性层（features）和公共能力层（commons）三个层级，各层级权责清晰、各司其职，为开发者提供了一套清晰、高效且可扩展的设计架构。关于分层架构的具体设计细节，可参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)。

#### 创建工程

建议开发者参考[多设备工程部署与发布](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-ide)相关内容，掌握分层架构工程的创建与配置方法后，创建出模板项目工程。然后根据地图导航应用的开发需求进行针对性修改，确保工程架构贴合实际业务需求。

#### 工程结构

在创建“一多”工程时，开发者会面临工程结构目录的划分问题。考虑到复用性和可维护性，本文以地图导航应用为例，提供推荐的参考方案。

HarmonyOS的分层架构主要包括三个层次：产品定制层、基础特性层和公共能力层，为开发者构建了一个清晰、高效、可扩展的设计架构。更多详情请参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)的逻辑设计。

地图导航应用根据一多推荐的commons、features、products的“三层工程架构”划分目录。各层级设计如下：

- commons层：集中存放窗口管理、断点工具、定位状态、地图状态和公共常量等需要被不同页面依赖引用的内容，实现代码复用并减少冗余。

- features层：地图容器、地点探索和实况窗能力相互独立，根据业务职责划分为三个业务模块：地图容器（mapcontainer）、地点探索（poiexplore）和实况窗（maplive）。
- products层：多设备地图导航应用需要适配的设备包括直板机、双折叠（Mate X系列）、三折叠、阔折叠、平板和电脑。由于电脑界面布局与其他设备有一定差异。因此单独创建“pc”的HAP包作为电脑设备应用入口；直板机、双折叠（Mate X系列）、三折叠、阔折叠、平板界面布局整体相似，部分差异可以通过“一多”的自适应布局和响应式布局进行适配，为此创建名为“default”的HAP包作为这些设备的应用入口。

工程结构如下：

```
├──commons                                // 公共能力层
│  └──multitravelbase                     // 公共基础模块
│     └──src
│        └──main
│           ├──ets
│           │  ├──constants               // 公共常量
│           │  ├──model                   // 跨模块共享状态和数据模型
│           │  └──utils                   // 日志、位置、窗口、地图场景、资源文本等公共工具
│           └──resources                  // 公共资源
├──features                               // 基础特性层
│  ├──mapcontainer                        // 地图容器模块
│  │  └──src
│  │     └──main
│  │        ├──ets
│  │        │  ├──model                   // 地图视口、边距等地图容器模型
│  │        │  ├──pages                   // 地图主界面页面入口
│  │        │  ├──view                    // 地图画布、面板容器、PC装饰工具栏等视图
│  │        │  └──viewmodel               // 地图主界面状态管理
│  │        └──resources                  // 地图容器资源
│  ├──maplive                             // 实况窗模块
│  │  └──src
│  │     └──main
│  │        ├──ets
│  │        │  ├──constants               // 实况窗常量
│  │        │  └──viewmodel               // 实况窗控制逻辑
│  │        └──resources                  // 实况窗资源
│  └──poiexplore                          // 兴趣点探索模块
│     └──src
│        └──main
│           ├──ets
│           │  ├──constants               // 兴趣点探索常量
│           │  ├──model                   // 首页展示、地点详情、搜索和路线规划数据模型
│           │  ├──view                    // 首页、搜索、详情、路线规划等视图
│           │  └──viewmodel               // 搜索、地点详情和路线规划视图模型
│           └──resources                  // 兴趣点探索资源
└──products                               // 产品定制层
   ├──default                             // 默认（手机/平板）产品
   │  └──src
   │     └──main
   │        ├──ets
   │        │  ├──defaultability          // 默认产品入口
   │        │  └──pages                   // 默认产品页面
   │        └──resources                  // 默认产品资源
   └──pc                                  // 电脑产品
      └──src
         └──main
            ├──ets
            │  ├──pages                   // 电脑产品页面
            │  └──pcability               // 电脑产品入口
            └──resources                  // 电脑产品资源
```

#### 移动端页面

本章将介绍如何针对直板机、双折叠（Mate X系列）、三折叠、阔折叠和平板设备，使用“一多”的布局能力，实现地图导航应用页面层级“一套代码、多端适配”。同时，介绍上述移动设备的窗口适配方案，以及各页面的交互开发和功能开发。

#### 窗口适配

- 窗口模式
  多设备地图导航示例，根据适配的设备，涉及全屏模式、分屏模式、悬浮窗模式、自由窗口模式，可参考[窗口模式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-mode)。其中分屏模式与悬浮窗通常无特殊设计，可通过系统方式进入。应用监听窗口尺寸变化，[通过断点刷新UI](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617)，将自动适配全屏、分屏、悬浮窗、自由窗口模式下的布局。

- 窗口方向
  通过设置[setPreferredOrientation()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9)设置应用窗口方向，在地图导航应用中，[Orientation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-e#orientation9)参数设置为FOLLOW_DESKTOP，使应用跟随桌面的旋转策略。在该旋转策略下，在类直板机上推荐仅竖屏显示，在双折叠展开态、三折叠展开态、平板等大屏幕场景下推荐四方向旋转并受控制中心的旋转开关控制。具体说明可参考[为应用配置旋转策略](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-direction#section714419371037)。

- 窗口沉浸式
  为了更好的视觉观感，地图导航应用通常将底部的地图画布设置为全局沉浸。根据UX设计，需要实现不同窗口模式（全屏、分屏、悬浮窗）下窗口的沉浸式，可参考[窗口沉浸式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive)。全屏、分屏和悬浮窗的沉浸式均可通过[setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9)实现，并进行动态安全区避让。

#### 地图容器页

地图容器页是地图导航应用的基础页面，负责承载地图画布、操作按钮和业务内容面板。多设备效果图如下：

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **横向（/纵向）断点** | **sm/md** | **sm/lg** | **md** | **lg、xl** |
| 地图容器 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/7QaSLa2qTKODj5WMRvN0Ug/zh-cn_image_0000002614789049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFFEC77C27DD54A34D5096DD3C82706D98CC48EE4A1C1797D730624B567E13AC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/px72JVy6TQ6R2AIyrnGLUQ/zh-cn_image_0000002614909157.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E69B4C6C3D7B2F60876AE49F393E79213B58AA3D48A65D841765399CEE2E23E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/SCzo12qETrCTxGEn_KE_hQ/zh-cn_image_0000002584429380.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CE71620DF50460AD7D2C688285039EF30AC42758C53B3C50BF1FD19970514BD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/IQ1g9TCVRN-z1WjwTNTFVw/zh-cn_image_0000002584589320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=809AACB740E2E492A4AAC6D79EF5F6ADCC7D1833E1FCFB139C954D9336094460) |

**界面开发**

在移动端的地图容器页，信息面板覆盖在地图画布上，主要包含以下区域：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 地图画布 | 使用[Map Kit（地图服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-kit-guide)的[MapComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-mapcomponent#mapcomponent)创建地图，并通过[MapComponentController](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#mapcomponentcontroller)更新定位、标记和路线。 |
| 2 | 信息面板 | 自定义信息面板承载业务内容，使用[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)组件覆盖在地图上展示。 |

在不同设备形态下，可以将设备的窗口断点映射为地图面板不同布局，屏蔽业务对设备类型的直接感知。覆盖式布局再根据断点细分为底部面板、底部Mini面板和悬浮面板。

|  |  |  |  |
| --- | --- | --- | --- |
| **设备或窗口场景** | **横向（/纵向）断点** | **内容面板形态** | **设计说明** |
| 直板机、Pura X内屏 | sm/lg | 底部面板 | 三档高度，地图横向空间有限，面板从底部展开，保留地图主要信息。 |
| Pura X外屏 | sm/md | 底部Mini面板 | 两档高度，小方形屏需减少面板遮挡，优先展示核心信息。 |
| 双折叠、三折叠、平板 | md、lg、xl | 悬浮面板 | 面板悬浮在地图侧边，可同时查看信息面板与地图点位。 |

**交互开发**

地图容器页主要处理容器级交互，不承载具体业务页面的交互逻辑，包含以下交互：

- 面板档位/位置切换：底部面板支持上下拖动切换高度档位，悬浮面板除了支持高度档位切换外，还支持左右拖动切换吸附位置。面板交互完成后，地图容器根据面板高度、侧边位置和可见状态重新计算地图可视区域，使地图Logo、定位控件和路线内容避开面板区域。

底部面板通过[PanGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pangesture)监听上下拖动，悬浮面板通过PanGesture监听上下和左右拖动；面板高度或位置变化后，地图容器重新计算地图Padding，并调用Map Kit的MapComponentController.[setPadding()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setpadding)更新地图可视区域。

面板档位/位置切换示意图如下所示（以首页为例）：

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **横向（/纵向）断点** | **sm/md** | **sm/lg** | **md** | **lg、xl** |
| 低档位 | / | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/tGGqutL9Sb6qxSW49ZQ2eA/zh-cn_image_0000002614789055.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=35A774E1987198538661010B1128C6774A2F90B1D5E648C2AFCCEC58FDBDC109) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/zq1Jts-oQuCvV3EoIOl1Pg/zh-cn_image_0000002614909159.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A3D3430E91980094DB09DE4073F5CC780F0B6868FDB8D8A182C3E92701B5E1C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/zKyKmHsdRrGMTK0SK6AYBA/zh-cn_image_0000002584429382.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F158B20A0C81AB6AB17B53DC2B816B38568E0388704D7CA64DEC832E56313E83) |
| 中档位 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/mP0O-BbpR2GqgIpQul_eaQ/zh-cn_image_0000002584589322.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD46C795D8B9E3A80EA50126AC4E3AA6448A3D854F03C2EFF181730D4AD447B3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/iBHxbfQ6Rh244r0pfogzjg/zh-cn_image_0000002614789057.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3100BD8101660BDD9C861693D3A1B98C8B080DE7BE7E813C9ABA891AD25E462) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/ZTZt5hH6Qb-4xkeC2D0sgQ/zh-cn_image_0000002614909161.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5C2A587D3E81E5A3A508FBDEFCE31B9AB3E4D991D385D1AECE5FD9F764CBB3B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/oErajyWLQx-84eVUI8UHjA/zh-cn_image_0000002584429386.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=96A3273C7C88D7DEC0C04FD0EC1AD92CEE6A96B61D774CCB0A7F523FA5EF8E86) |
| 高档位 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/XY0FpC4PQPGs6dFUOoQrUA/zh-cn_image_0000002584589326.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A66C24FBC15C5823E7C27F5CBF2D74FFA7FEEFCA0880B78A9576F250EAF143EC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/4q6NTboHSUCJaClmeQsWEw/zh-cn_image_0000002614789061.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFC8056D383B6D04B1084694DCBF9A9027D79C71611F85C4F62FDE3F9D529FD0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/oM2HhBf6TNyU9eSAtYWMPA/zh-cn_image_0000002614909167.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB9A72E6FCC3D35F963F346B632FE77C548609E4271305633AAA7105598538E9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/BkXamH-wT--OJoVatkroNw/zh-cn_image_0000002584429390.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2D042350EE2EF6B38BB752F2E3BE5A0CEC224D8E7B94F782E7B15B429D19235) |
| 位置切换 | / | / | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/XVVulVwHRsejMvy1272s2w/zh-cn_image_0000002584589328.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=511536F71BF357B912FB69812EFC497AA47048A0EF22AF24134E03047EAAA501) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/atOy5FahRgm5KY8cZEL-_w/zh-cn_image_0000002614789063.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3C93D4F5ED88C5DA85099869B23939409983CDD4E5AE23D3AC4F0E1B8624BD8) |

**功能开发**

地图容器页负责地图实例和地图基础能力的初始化，同时统一维护地图与业务面板之间的状态联动。首页、地点搜索、地点详情和路线规划等业务页面只更新业务状态，地图容器根据当前状态统一刷新地图内容，避免地图标记、选中地点和路线绘制分散在各个业务页面中处理。

地图容器页功能开发流程如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/Wnm7QhqWR7iFc41Wah4Dig/zh-cn_image_0000002614909169.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E5095F8728B47D7E1E95F2C7EDE71C846D9B9662E4F5A009B6B064615884297)

地图容器页主要包含以下功能：

- 创建地图组件：使用Map Kit（地图服务）的MapComponent创建地图实例，并通过回调获取MapComponentController，为后续定位、标记、路线绘制和地图避让提供控制入口。获取MapComponentController后，开启我的位置、复位按钮、实时路况和建筑物显示等地图基础能力；其中，复位按钮用于快速回到当前位置，底部面板场景下可隐藏缩放控件，避免控件与面板重叠。
- 设置当前位置：定位成功后，地图容器通过MapComponentController.setMyLocation()设置当前位置，并在坐标转换后通过MapComponentController.animateCamera()移动地图镜头，保证用户进入页面后能快速看到当前位置附近的地图内容。
- 更新业务状态：业务页面更新当前地图状态、选中地点、搜索结果和路线数据，地图容器监听状态变化，并统一触发地图内容刷新。
- 刷新地图内容：地图容器根据当前业务场景区分首页、搜索结果、地点详情和路线规划等场景。

#### 首页

首页是用户进入应用后的默认业务面板，主要承载搜索入口、常用出行功能、地点推荐和快捷操作。该页面的目标是让用户快速发起搜索或选择目的地，同时尽量不破坏地图浏览体验。多设备效果图如下：

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **横向（/纵向）断点** | **sm/md** | **sm/lg** | **md** | **lg、xl** |
| 面板类型 | 底部Mini面板 | 底部面板 | 悬浮面板 | 悬浮面板 |
| 首页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/896GPwcwQGaS88MQ9GF0hg/zh-cn_image_0000002584429392.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CE5A5B2215033E51F87679A41B49C313A10D314F664A4D6F96ADEEA9F71F986) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/QwR-OY0tT1isrTKYPk-FgQ/zh-cn_image_0000002584589330.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E30871E3025566BE2CED2B0DA280CF0B4CFD513D051462348D9CA3F3EB67C493) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/HFQE3o33T6KwnsKassoxDA/zh-cn_image_0000002614789065.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A23DDCE22E6CFDD2FE97A6BB57E44D3F91E6B1747AC655AC587B03CE8ED628F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/0egtG-MjQI-_OYGH9B7Jfg/zh-cn_image_0000002614909171.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2929A0118C95605B4E1F8CB05949A446A06202A98616C93BEF51BAEAC7DD4B95) |

**界面开发**

在直板机和Pura X内屏上，首页内容放在底部面板中，低档位优先露出搜索入口和核心功能，高档位展示更多推荐内容。在Pura X外屏上，Mini面板减少内容密度，只保留搜索和关键操作。在双折叠、三折叠和平板上，首页面板以悬浮方式展示在地图侧边，用户可以一边浏览推荐地点，一边观察地图点位。

首页主要包含以下区域：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 搜索入口 | 使用[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件实现搜索框，结合搜索图标、清除图标和提交事件完成地点搜索入口。 |
| 2 | 出行功能区 | 使用网格容器[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)实现，展示出行功能入口，通过[columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnstemplate)设置宫格列数。同时，根据面板的档位切换缩略展示或者全部展示。 |
| 3 | 常用地点区 | 使用响应式组件Column组件实现，以卡片形式展示。 |
| 4 | 景点推荐区 | 使用响应式组件[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)展示推荐地点，并通过属性[listDirection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#listdirection)实现横向浏览。 |
| 5 | 底部Tab栏 | 使用[HdsTabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs)组件实现透明材质的底部页签。 |

**交互开发**

首页主要包含以下交互：

- 搜索入口交互：用户点击搜索框时，通过点击事件触发回调自动将面板提升到高档位；以直板机为例，点击搜索框面板自动升高示意图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/zzIz3QoaTuSqKrXumbrYnA/zh-cn_image_0000002584429394.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD6C1B63B3169B972506DCA63944CE3087167DA27A1B6A0C9C6C84D3472C1061)

#### 地点搜索页

地点搜索页用于承接用户输入关键字后的结果展示。地图导航应用中，搜索结果列表和地图标记须保持一致：列表展示的地点需要同步显示在地图上，用户选择列表项后，地图也应聚焦到对应位置。效果图如下所示：

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **横向（/纵向）断点** | **sm/md** | **sm/lg** | **md** | **lg、xl** |
| 面板类型 | 底部Mini面板 | 底部面板 | 悬浮面板 | 悬浮面板 |
| 默认面板 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/ThxzXL4LSyaHQLQ12k097g/zh-cn_image_0000002584589334.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AF190F8677709707ECE538A87CE2803078C6D581C042BAAAF42F9FC107D8DFB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/lbBY7gz2T0CHOslzLerRGg/zh-cn_image_0000002614789069.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A016B36F28E2033103C3B51EC87AD129229E3DE9CCC2894AA351E47C1796224C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/0D2ibm8iQLmb8rM9Au0A0g/zh-cn_image_0000002614909175.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C69F50E0E0E0E7C4F03E3A74392037C2FA135B97DE98AA67124816FB3D98689) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/Ysxs1aPhRlGs8Ehj4ka-og/zh-cn_image_0000002584429400.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C9C9C4430EDD3AFF44D002FD90C5AB17A0F563E6B5557092F578DA23F735233) |

**界面开发**

在底部面板场景中，搜索结果随面板档位展开：中档位下展示主要结果，高档位展示更完整的列表。在Mini面板场景中，结果信息应简化，避免类方屏上地图被过度遮挡。在悬浮面板场景中，搜索结果列表固定在地图侧边，用户可以同时查看列表和标记点。地点搜索页主要包含以下区域：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 搜索输入区 | 复用搜索栏中的[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)展示搜索词，并通过提交事件重新发起地点搜索。 |
| 2 | 结果列表 | 使用List组件展示搜索结果，高档位中支持纵向滚动浏览。 |
| 3 | 地图标记 | 使用MapComponentController.[addMarker()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#addmarker)添加搜索结果标记，并通过[MarkerOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#markeroptions)配置标记的图标、位置和标题。 |

#### 地点详情页

地点详情页连接地点搜索和路线规划，是用户确认目的地、查看地址信息并发起导航的中间页面。该页面应在有限空间中优先展示地点名称、地址和导航入口，在宽屏空间中补充更多详情信息。多设备效果图如下：

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **横向（/纵向）断点** | **sm/md** | **sm/lg** | **md** | **lg、xl** |
| 面板类型 | 底部Mini面板 | 底部面板 | 悬浮面板 | 悬浮面板 |
| 地点详情页（含长截图） | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/kgnupp1uRqubvOcqCZBrBg/zh-cn_image_0000002584589336.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E13D1FADC1764536C9641F3548CB843FB7FADADF821932E324ECEBE8802A2D2E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/k7PHPfHjREKK3ZDuAVN0RQ/zh-cn_image_0000002614789071.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4755421AC5FB8C87A3287C2C4A5E90DC55A42322A119C81265E92439F9A0D222) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/73Z-7KNgSyK5KJKIDDNemQ/zh-cn_image_0000002614909177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F8F724E1168D03D122466A9633F85E8F512E123213C6AB77459F1533AEBE86E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/G1ia0OOoT1q3II1UxNJsRg/zh-cn_image_0000002584429402.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=342A353827FC92E69A13AB368B4D61E91CF7A43BE7E78D8E81F1D5546FEBAC13) |

**界面开发**

在直板机和Pura X内屏上，详情页通过底部面板展示，低档位保留地点名称和路线按钮，高档位展示完整详情。在Pura X外屏上，详情内容需要控制层级，避免占用过多地图区域。在双折叠、三折叠和平板上，详情面板浮在地图侧边，用户可以同时确认地点详情和地图位置。

地点详情页主要包含以下区域：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 地点基础信息区 | 将地点名称、营业状态、距离、地址、入口标签和地点图片组织在详情内容顶部，通过固定内边距、固定行高和[maxLines](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#maxlines)控制首屏信息密度，保证底部面板、悬浮面板和侧栏中都能优先展示核心地点信息。 |
| 2 | 扩展内容区 | 将门票推荐、问答和推荐地点等内容放在同一个[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)容器中；当面板为高档位或电脑端侧栏时允许纵向滚动，非高档位时关闭内容滚动，将上下拖动优先交给面板档位切换。 |
| 3 | 底部操作区 | 将收藏、分享、路线和导航操作固定在页面底部，详情内容区通过[layoutWeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight)占据剩余高度，底部操作区保持固定高度并结合安全区避让，保证关键操作始终可触达。 |

#### 路线规划页

路线规划页是地图导航应用的核心业务页面。用户选择目的地后，页面需要展示起终点、出行方式、路线方案列表，并在地图上同步绘制路线。该页面既要保障路线信息清晰，也要保留足够地图空间观察路线走向。多设备效果图如下：

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **横向（/纵向）断点** | **sm/md** | **sm/lg** | **md** | **lg、xl** |
| 面板类型 | 底部Mini面板 | 底部面板 | 悬浮面板 | 悬浮面板 |
| 路线规划页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/0kCP6jh1Sn-zD3fZEDGHzQ/zh-cn_image_0000002584589340.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE28CC44FC26F6DD709B1537EDAF5DF91CD457278EA27556EC15475A7B22238A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/apAFpPgQRD6BVp2cQYNo0g/zh-cn_image_0000002614789075.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E8EB540B48AEE0D9B55B5B8748ACE28843E04DF1A33C42AC30587B3426B8FE4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/FGU8LoX-SLqWcDJLAOLHtQ/zh-cn_image_0000002614909181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DC69B95A14888E3F0C6BC119B6E577B517CC62DA301CB5CE7CDDE44D7782DA2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/F8_iaZulRK2T-vGgvjCiPQ/zh-cn_image_0000002584429406.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1164DEEA12415FB73150E34C26407E191AC1F30A9EE57C34D5CE0D41A9D3F1A) |

**界面开发**

在底部面板场景中，路线规划页中档位优先展示起终点、当前路线摘要和路线列表。在Mini面板场景中，路线信息需要聚焦起终点，减少多方案列表对地图的遮挡。在悬浮面板场景中，路线页面板位于地图侧边，用户可以同时查看路线摘要和地图走向。

路线规划页的具体信息和实现方案如下表所示：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 地图路线区 | 调用MapComponentController.[addPolyline()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolyline)绘制路线折线，并通过MapController.animateCamera()将地图镜头聚焦于路线图。 |
| 2 | 起终点信息 | 使用[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件展示起点和终点，其中终点回显当前选中的地点名称。 |
| 3 | 出行方式区 | 使用[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)容器横向展示出行方式入口，并通过选中态区分当前出行方式。 |
| 4 | 路线方案列表 | 面板处于高档位时使用List组件纵向展示路线方案，面板处于中档位或Mini面板时使用横向卡片展示前3条路线。 |
| 5 | 底部交互按钮区 | 将收藏、分享和开始导航按钮固定在页面底部，底部操作区保持固定高度并结合安全区避让，保证关键操作始终可触达。 |
| 6 | 返回按钮 | 使用[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)组件，将返回按钮叠放在地图画布上方，使得地图容器聚焦于路线信息。 |

**交互开发**

路线规划页主要包含以下交互：

- 返回地点详情：用户点击返回按钮时，页面通过按钮点击事件触发返回逻辑，调用路线清理回调并将地图状态恢复为地点详情状态，同时通过页面路由退栈NavPathStack.pop()返回上一页。路线清理后，地图侧重新展示当前地点标记，避免路线折线继续停留在详情场景中。
  以直板机为例，返回清除路线并恢复地点标记的示意图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/jmhJqbTJRhy-NOvmX_iP7w/zh-cn_image_0000002584589344.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5D55C61F71F4A1A26363B2C1D4985EC632E267B2E1636386FA26E162CC84BFA)

**功能开发**

路线规划页主要负责路线请求、路线结果处理和地图路线同步：

- 路线请求：页面进入时将地图状态切换为路线规划状态，并清理旧路线；随后优先使用当前定位作为起点，如果当前定位尚未就绪，则等待定位结果。起点坐标会通过map.convertCoordinateSync()完成坐标系转换，再使用Map Kit的navi.getDrivingRoutes()发起驾车路线规划，通过DrivingRouteParams传入起点origins、终点destination等参数。
- 路线结果处理：路线规划成功后，页面保存路径RouteResult.routes，并从首条路线的信息steps中提取RouteRoad数据，用于地图侧绘制路线；同时通过路线步骤中的duration和distance汇总总耗时与总距离，并在路线列表中展示不同路线方案。
- 路线地图同步：路线道路数据准备完成后，页面通过路线就绪回调将RouteRoad传递给地图容器。地图容器将RouteRoad.polyline转换为路线点位集合，调用MapComponentController.addPolyline()接口绘制路线折线，并通过MapPolylineOptions配置折线样式和箭头纹理；随后根据路线点位计算东北角和西南角边界，传入map.newLatLngBounds()生成镜头更新对象，并调用MapComponentController.animateCamera()将路线完整展示在当前地图可视区域内。

#### 实况窗

导航类应用退到后台后，用户仍希望查看距离、车辆信息或导航状态。实况窗可以在通知中心和胶囊区域展示关键状态，减少用户频繁回到应用的操作。

阅读本章节前，开发者需熟悉[Live View Kit简介](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-introduction)及[实况窗支持对接的场景](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-introduction#实况窗支持对接的场景)，并进行[开发准备](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-preparations)。下面将详细介绍实况窗在“一多”开发中的实践。

**界面开发**

实况窗页支持卡片和胶囊两种形态，卡片形态的实况窗展示在通知中心，状态栏的实况窗表现为胶囊形态。点击实况胶囊后，可展示实况卡片。在直板机和折叠屏上，可以进行以下设计：

|  |  |  |
| --- | --- | --- |
| 场景 | 实况卡片 | 实况胶囊 |
| 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/NDLWrcA3TE-DUGmO4hAxYg/zh-cn_image_0000002614789081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=35D0DA8BA11F950DB2C3707C7F4CAF5B28B04AF5666BC313726920293FCCB9FD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/nQ5gtojfT6mzBh3dkdAS6A/zh-cn_image_0000002614909187.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BF79F87B480B7622DB4E84EC495F841E97049BCE7B4B846057FB2EAA1217918) |

实况窗各场景的具体信息和实现方案如下表所示：

|  |  |  |
| --- | --- | --- |
| 区域编号 | 简介 | 实现方案 |
| 1 | 卡片形态 | 实况窗默认支持多端效果，本应用实现效果为[导航模板](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-create-locally#导航模板)，实况窗拉起时展示在通知中心，点击实况胶囊后展示在状态栏。 |
| 2 | 胶囊形态 | 实况胶囊默认支持多端效果，本应用实现效果为文本胶囊[TextCapsule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/liveview-liveviewmanager#textcapsule)。 |

#### 电脑端页面

本章介绍如何基于现有移动端界面开发方案，实现代码逻辑与布局复用，高效完成地图导航应用在电脑设备上的界面开发。电脑端的地图导航应用大部分交互逻辑与移动端应用类似，本章只展示两者的差异。

#### 窗口适配

- 窗口模式
  地图导航应用在电脑端上支持全屏和自由窗口两种模式，具体实现可参考[窗口模式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-mode)。应用内使用响应式组件，即可根据窗口大小，自动适配全屏和自由窗口模式下的布局
- 窗口沉浸式
  据UX设计规范，需要实现全屏和自由窗口下的沉浸式效果，具体实现可参考[窗口沉浸式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive)。全屏模式下，通过window.[setWindowLayoutFullscreen()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9)实现沉浸式。自由窗口模式下，通过向[window.setWindowDecorVisible()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11)传入false隐藏标题栏，仅保留右上角三键，使页面内容延伸至标题栏区域，实现沉浸式显示效果。

#### 地图容器页

电脑端地图容器页与移动端功能一致，信息面板固定在侧边栏，面板右侧承载地图画布和电脑端装饰工具栏。效果图如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/P2zSoKJHSCOeqZs9OcfIFw/zh-cn_image_0000002584429408.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=756BA47E6570E5149491C3AF44BE39FC3A2884A0F51E258F21E14C4B700C4198)

**界面开发**

电脑端地图容器页使用嵌入式布局组织侧边栏、地图画布和工具栏，主要包含以下区域：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 固定侧栏 | 使用[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)容器固定侧边栏宽度，容器内部复用信息面板承载业务页面。 |
| 2 | 地图画布 | 同[地图容器页](#section1728173982316)地图画布区域的布局实现方案一致。 |
| 3 | 地图操作区 | 使用[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)组件，在地图主区域叠加工具栏区域。 |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/bat7rHQCTQi_St6TGLk4Uw/zh-cn_image_0000002584589348.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0C22407F7E1168927C369C92B792AEEBFD34AB87A2F92D53330931A310560F4)

#### 首页

电脑端首页固定展示在侧栏中，地图主区域保持完整可浏览状态。运行效果如下所示：

**界面开发**

电脑端首页固定展示在侧栏中，主要包含以下区域：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 搜索入口 | 同移动端[首页](#section1813183410226)的布局实现方案一致。 |
| 2 | 出行功能区 |  |
| 3、4 | 地点推荐区 |  |

#### 地点搜索页

电脑端地点搜索页在侧栏中展示搜索结果列表，在地图主区域同步展示搜索结果标记。运行效果如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/BpyH2BKkQiK4We0eHpp_OQ/zh-cn_image_0000002614789083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=43FD7FC6F7AB2022FFDDD03E5FC9A04E301C81EBAF07418B0DCCF76045A55602)

**界面开发**

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 搜索输入区 | 同移动端[地点搜索页](#section12545345162216)的布局实现方案一致。 |
| 2 | 结果列表 |  |
| 3 | 地图标记 |  |

#### 地点详情页

电脑端地点详情页固定在侧栏中，用户可以在确认地点信息的同时查看地图中的目的地位置。运行效果如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/Dfo2CqT3S12NTq6E2iJy4A/zh-cn_image_0000002614909193.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A90F1D34DD5E4582195DB71C4AF6C7AD88DD7430A58B9A888391A0E9985A7A6)

**界面开发**

电脑端地点详情页主要包含以下区域：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 地点基础信息区 | 同移动端[地点详情页](#section6685652152210)的布局实现方案一致。 |
| 2 | 扩展内容区 |  |
| 3 | 底部操作区 |  |

#### 路线规划页

电脑端路线规划页在侧栏中展示起终点和路线方案，在地图主区域展示完整路线走向。运行效果如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/1sK7f4AgQMil1lf7rKfBTA/zh-cn_image_0000002584429410.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D6BBD98B4EC7072D2D3D380FBDB05BD2A31AEDA433B3F9BC82E6B882D35AD11)

**界面开发**

电脑端路线规划页主要包含以下区域：

|  |  |  |
| --- | --- | --- |
| **区域编号** | **简介** | **实现方案** |
| 1 | 起终点信息 | 除返回按钮的位置，同移动端[路线规划页](#section35318452315)的布局实现方案一致。 |
| 2 | 出行方式区 |  |
| 3 | 路线方案列表 | 使用纵向List列表展示路线方案，展示路线策略、总距离和总耗时。 |
| 4 | 地图路线区 | 同移动端[路线规划页](#section35318452315)的布局实现方案一致。 |

#### 示例代码

[多设备地图导航界面](https://gitcode.com/HarmonyOS_Samples/multi-travel-navigation)
