---
title: "多设备图片美化界面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-picture-app
fileName: multi-picture-app
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 多设备界面开发案例"
updated: "2026-11-30 08:00:51"
---
# 多设备图片美化界面

#### 概述

本文从当前常见的多设备应用场景中，选取图片美化应用作为典型案例，详细介绍“一多”在实际开发中的应用。

图片美化应用的核心功能是用户交互，主要功能模块包含对话聊天、通讯录和社交圈等。开发者在开发“一多”应用时，常面临多端适配问题。本文针对图片美化应用的常见多端适配问题，提供解决方案。

应用当前已适配的设备包括：直板机、双折叠（Mate X系列）、三折叠、阔折叠、平板和电脑。

阅读本文前，开发者需熟悉[ArkUI（方舟UI框架）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui)和[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)相关知识。

下文将从UX设计、工程管理、页面开发三个角度，介绍图片美化应用在多设备开发中的最佳实践。

- UX设计：介绍图片美化应用的交互逻辑和通用设计要点，对于类似的设计要点，开发者可以直接参考。
- 工程管理：推荐“一多”项目采用分层架构，明确各层逻辑。同时，介绍图片美化应用适用的三层架构配置。
- 移动端页面和电脑端页面：遵循实际应用开发流程，以页面为基本单元，逐项讲解各页面在窗口适配、页面开发的设计思路与实现方法。

#### UX设计

图片美化应用的UX设计可参考社交通讯类多设备响应式设计指南的[拍摄美化类](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/responsive-design-examples3-0000001746498074)章节，设计参考图如下所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/PfBZcS1ZTGOvqeCoR86Y-w/zh-cn_image_0000002610145561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6F628F85631AA3E99A318C077A24BD4E0B1C0C44E6BECAA7B171BB73F96D60F)

#### 工程管理

为确保“一多”工程代码的可复用性与可维护性，推荐开发者采用分层架构组织代码工程。分层架构将项目划分为产品定制层（products）、基础特性层（features）和公共能力层（common）三个层级，各层级权责明确且功能独立，为开发者提供了清晰、高效且可扩展的设计架构。关于分层架构的具体设计细节，可参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)。

#### 创建工程

建议开发者参考[多设备工程部署与发布](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-ide)相关内容，在掌握分层架构工程的创建与配置方法后，创建模板项目工程，并根据图片美化应用的开发需求进行针对性修改，确保工程架构贴合实际业务需求。

#### 工程结构

图片美化应用基于推荐的分层架构，按products、features、common三个层级组织代码工程。每个层级的设计如下：

- products层：图片美化应用需适配的设备包括直板机、双折叠（Mate X系列）、三折叠、阔折叠、平板和电脑。由于电脑设备的界面布局与其他设备差异较大，因此在products层单独创建名称为“pc”的HAP包作为电脑端的应用入口；直板机、双折叠（Mate X系列）、三折叠、阔折叠和平板设备的界面布局整体相似，部分差异可通过“一多”自适应布局和响应式布局适配，因此在products层创建名称为“default”的HAP包作为这些设备的应用入口。
- features层：图片美化应用包含两个核心业务模块，分别为照片浏览（multipicturebrowsing）和照片编辑（multipictureediting）。在features层为两个业务模块分别创建对应的HAR包，供products层按需引用。两个业务模块相对独立，互不依赖，便于后续维护与迭代。
- common层：为提升代码复用性、减少冗余，在common层集中存放公共常量、路由跳转工具及窗口管理工具等需被多个模块共用的基础能力，供其他模块统一调用。

工程结构如下：

```
├──features                                   
│  ├──multipicturebrowsing                    // 照片浏览模块
│  │  └──src/main
│  │     ├──ets
│  │     │  ├──constants                      // 照片浏览常量类
│  │     │  ├──datasource                     // 照片数据源类
│  │     │  ├──model                          // 照片浏览模块数据模型
│  │     │  ├──view                           // 照片浏览模块视图
│  │     │  └──viewmodel                      // 照片浏览模块视图模型
│  │     └──resources                         // 照片浏览模块资源
│  └──multipictureediting                     // 照片编辑模块
│     └──src/main
│        ├──ets
│        │  ├──constants                      // 照片编辑常量类
│        │  ├──model                          // 照片编辑模块数据模型
│        │  ├──view                           // 照片编辑模块视图
│        │  └──viewmodel                      // 照片编辑模块视图模型
│        └──resources                         // 照片编辑模块资源
├──multipicturecommon                                     
│  └──src/main
│     ├──ets
│     │  ├──constants                         // 公共常量定义
│     │  └──utils                             // 工具类
│     └──resources                            // 公共资源
└──products                                    
  ├──multipicturedefaultsample                // 手机/平板设备
  │  └──src/main
  │     ├──ets
  │     │  ├──constants                       // 常量类
  │     │  ├──defaultability                  // 入口类
  │     │  ├──defaultbackupability            // 应用数据备份恢复自定义拓展类
  │     │  ├──model                           // 数据模型
  │     │  ├──pages                           // 入口页面
  │     │  ├──view                            // 视图
  │     │  └──viewmodel                       // 视图模型
  │     └──resources                          // 资源文件
  └──multipicturepcsample                     // 电脑设备
    └──src/main
       ├──ets
       │  ├──constants                        // 常量类
       │  ├──model                            // 数据模型
       │  ├──pages                            // 入口页面
       │  ├──pcability                        // 入口类
       │  └──pcbackupability                  // 应用数据备份恢复自定义拓展类
       │  ├──view                             // 视图
       │  └──viewmodel                        // 视图模型
       └──resources                           // 资源文件
```

#### 移动端页面

本章介绍如何针对直板机、双折叠（Mate X系列）、三折叠、阔折叠和平板设备上的图片美化应用，使用“一多”布局能力，实现页面层级“一套代码、多端适配”的目标。同时，介绍这些设备上的窗口适配方案。

#### 窗口适配

- 窗口模式
  适配设备支持全屏、分屏、悬浮窗和自由窗口模式，具体参见[窗口模式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-mode)。其中，分屏模式与悬浮窗无需特殊设计，可通过系统方式进入。应用内需监听窗口尺寸变化，[通过断点刷新UI](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617)即可自动适配全屏、分屏、悬浮窗及自由窗口模式的布局。
- 窗口方向
  在类直板机型中推荐仅竖屏显示，在双折叠展开态、三折叠G态及平板等大屏幕场景下推荐支持四方向旋转，并受控于控制中心的旋转开关。图片美化类应用在module.json5配置文件中，建议设置orientation为FOLLOW_DESKTOP，详细说明请参考[窗口方向](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-direction)。
- 窗口沉浸式
  根据UX设计要求，需实现不同窗口模式（全屏、分屏、悬浮窗、自由窗口）下的沉浸式效果，具体实现指南请参考[窗口沉浸式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive)。推荐开发者采用组件级沉浸方案（通过组件设置页面沉浸）实现效果，同时需执行动态安全区避让，确保沉浸式显示效果。自由窗口模式下应使用window.[setWindowDecorVisible()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowdecorvisible11)隐藏标题栏，仅保留右上角三键。此时，应用页面延伸至标题栏区域，实现沉浸式显示效果。

#### 照片浏览页

图片美化应用的照片浏览页主要用于展示照片和提供分类导航，以满足用户查看不同相册照片的需求。根据功能设计，将照片浏览页的相关内容划分为4个区域，效果如下：

| 横向断点 | sm/md（横/纵断点） | sm | md | lg、xl |
| --- | --- | --- | --- | --- |
| 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/y05KYXRkTA2d1ulYkfyadg/zh-cn_image_0000002579625668.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D3BBA222D0F7BD25B5C0B9D74E0364F4483947FA5A52B896C8D4C9DB11C72B0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/_LsqJpqUSP6uE3_tqTSB4Q/zh-cn_image_0000002579785580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FA390A1B0DB42127D852ECC11D2463762AE6E58D81B05B17A6EF66A4866737F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/KHtuRNhXR6KWZO3UQrQ6Fw/zh-cn_image_0000002610065453.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC7168147D9BED7CCCF8DCD7C8FF1A68B3C641A693EDC784E9615D482E6FBA0E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/PGiwpnRrTPGYM-Bm2whBng/zh-cn_image_0000002610145563.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD3DF82B46EBBCE589EF68288AD4A9067663CAA33CE33D9209E7344F99AAEE88) |

**界面开发**

具体介绍及实现方案如下表所示：

| 区域编号 | 简介 | 实现方案 |
| --- | --- | --- |
| 1 | 侧边导航栏 | 使用[HdsNavigation (导航根视图容器)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdsnavigation)实现，通过窗口宽度与高宽比，控制窗口变化时，修改mode单双栏显示。 |
| 2 | 顶部标题栏 | 使用[HdsNavDestination (导航子页面容器)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdsnavdestination)设置[titleBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdsnavigation#titlebar)属性实现。在不同的设备宽度下组件自适应占满一屏。 |
| 3 | 底部导航栏 | 使用[HdsTabs (底部页签)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs)实现，通过[barFloatingStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle)属性设置页签悬浮样式。 |
| 4 | 图片内容区 | 使用[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现，通过[@Env：环境变量](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-env-system-property)修改不同断点下columnsTemplate，显示不同的列数，并设置图片的[aspectRatio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio)属性固定宽高比。 |

#### 照片编辑页

图片美化应用的照片编辑页主要用于一键套用预设滤镜，以满足用户的个性化表达需求。根据功能设计，将照片编辑页的相关内容划分为4个区域，效果如下：

| 横向断点 | sm/md（横/纵断点） | sm | md | lg |
| --- | --- | --- | --- | --- |
| 消息页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/EcWvmt50R3Sk574VsZf5wg/zh-cn_image_0000002579625670.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D69ACDDDCD66C8836DAAB7BD9D0AB8159505C873895F045EEC37189B004F05E8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/ouONxaS0SHilYr731k49MA/zh-cn_image_0000002579785582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9E58EDA2557D894E3A4DE3F47DFB3D048B90D75486B7DB419B93D0CDBDD883A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/WzW-_ulzRQqPpuLdODKuvQ/zh-cn_image_0000002610065457.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=96977D6838647202C145896DC10F18B0BA27178A917FA0CF21B28A245A09D8A9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/32g5KMiRTa2p4Us6Vk7Jyg/zh-cn_image_0000002610145565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA86FC2119E1572B5819CE0424367C19498BD3968C039B84E17DC487A402755E) |

**界面开发**

具体介绍及实现方案如下表所示：

| 区域编号 | 简介 | 实现方案 |
| --- | --- | --- |
| 1 | 顶部标题栏 | 使用[Row](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row)组件自定义TitleView实现。在不同的设备宽度下组件自适应占满一屏。 |
| 2 | 底部/侧边工具栏 | 使用[Flex](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-flex)组件实现，通过窗口宽度与高宽比，控制窗口变化时，子组件排列方向为Row或Column。 |
| 3 | 图片内容区 | 使用堆叠容器[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)组件嵌套[Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image)组件实现，设置图片的[aspectRatio](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio)属性固定宽高比。并通过监听断点变化，动态调整两侧边距。 |
| 4 | 警告弹窗 | 使用[警告弹窗 (AlertDialog)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-methods-alert-dialog-box)实现，仅在PuraX外屏等小屏场景弹出。 |

#### 交互开发

在照片浏览页面，用户可通过双指缩放手势动态调整图片宫格布局的显示大小。双指向外张开时，宫格放大，每行图片数量减少；双指向内捏合时，宫格缩小，每行图片数量增多。效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/aTgRW2HJRO-trdeaJDmFuw/zh-cn_image_0000002788551508.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=11B32830C5F32852F3AC2313C4570307234C15FA3AF4D82862FF9D3D64631838)

使用[PinchGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pinchgesture)实现双指捏合手势触发时，动态修改Grid组件的显示列数。开发详情请参考[手势事件](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-interaction#section182814229423)或[示例代码](#section23671643329)。

#### 电脑端页面

本章介绍如何基于现有移动端界面开发方案实现布局复用，以高效完成电脑设备上图片美化应用的界面开发，同时介绍电脑端的窗口适配方案。

#### 窗口适配

- 窗口模式
  适配设备支持全屏与自由窗口模式，详情请参考[窗口模式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-mode)。应用内监听窗口尺寸变化，[通过断点刷新UI](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617)，即可自动适配全屏与自由窗口模式下的布局。
- 窗口方向
  电脑设备上应用的窗口方向跟随屏幕方向显示，不支持开发者自定义，相关内容请参考[窗口方向](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-direction)。
- 窗口沉浸式
  根据UX设计要求，需在自由窗口模式下实现沉浸式效果。推荐开发者使用window.setWindowDecorVisible(false)隐藏标题栏，仅保留右上角三键，并设置三键大小及右侧显示。此时应用页面拓展至标题栏区域，实现沉浸式显示效果，详情可参考[窗口沉浸式](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive)。

#### 照片浏览页

图片美化应用的照片浏览页主要用于展示照片及分类导航，以满足用户查看不同相册照片的需求。根据功能设计，将照片浏览页相关内容划分为3个区域，效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/-lktpB1uRvihG3C2Urkd0g/zh-cn_image_0000002754317059.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC5ECEA3D2BDF1614D715AA310F7478D713783B9B75F87BE6138FA19C66C0EC7)

**界面开发**

具体介绍及实现方案如下表所示：

| 区域编号 | 简介 | 实现方案 |
| --- | --- | --- |
| 1 | 侧边导航栏 | 同移动端[照片浏览页](#section6120145294418)对应区域的布局实现方案一致。 |
| 2 | 顶部标题栏 |  |
| 3 | 图片内容区 |  |

#### 照片编辑页

图片美化应用的照片编辑页主要用于一键套用预设滤镜，以满足用户的个性化表达需求。根据功能设计，将照片编辑页的相关内容划分为3个区域，效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/_ieCyLpbTbSTgk1C8eT5Xw/zh-cn_image_0000002610065459.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=828778455F7950EAAF0C0A2FAF52DE25E81E74D764087E838F28F3E93FB98C97)

**界面开发**

具体介绍及实现方案如下表所示：

| 区域编号 | 简介 | 实现方案 |
| --- | --- | --- |
| 1 | 顶部标题栏 | 同移动端[照片编辑页](#section36831643877)对应区域的布局实现方案一致。 |
| 2 | 底部/侧边工具栏 |  |
| 3 | 图片内容区 |  |

#### 交互开发

在照片浏览页面，电脑端支持通过触控屏或触控板的双指捏合操作实现图片宫格布局的动态缩放切换，两种交互事件均可由PinchGesture实现，详情可参考移动端[交互开发](#section4985124512505)。

#### 示例代码

- 多设备图片美化界面
