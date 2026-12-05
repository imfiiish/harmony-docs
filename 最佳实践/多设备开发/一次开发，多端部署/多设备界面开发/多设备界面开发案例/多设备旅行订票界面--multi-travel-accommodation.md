---
title: "多设备旅行订票界面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-travel-accommodation
fileName: multi-travel-accommodation
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 多设备界面开发案例"
updated: "2026-11-30 08:00:10"
---
# 多设备旅行订票界面

#### 概述

本文从目前流行的垂类市场中，选择旅行订票垂类作为典型案例详细介绍“一多”在实际开发中的应用。本文选择首页、时间选择页、查询车票页、填写购票信息页、提交订单页等11个典型页面进行开发，遵从多设备的“差异性”、“一致性”、“灵活性”和“兼容性”，能够让开发者快速高效地掌握“一多”能力并实现旅行订票应用的相关功能。

旅行订票应用在垂类核心功能上进行了独特设计：

- 首页支持沉浸式浏览，将整个页面设置背景图，同时设置全屏显示，使用户阅读时有更加沉浸的体验。
- 时间选择页及低价日历页根据设备不同有更好的体验效果，手机支持页面跳转，其他大屏设备支持日历弹窗。
- 查询车票页支持车票筛选功能，方便用户快速定位目标车票。
- 查询车票上滑支持沉浸式浏览，隐藏日期筛选等信息，方便用户获取更多信息。
- 酒店详情页支持顶部banner根据设备不同有不同的展示效果，使用户在不同设备上有更好的体验。

当前系统的产品形态包括直板机、双折叠（Mate X系列）、平板三种。下文的具体实践将围绕这些产品形态展开，并从UX设计、架构设计和页面开发三个角度提供符合“一多”原则的参考样例，介绍“一多”旅行订票应用在开发过程中的最佳实践。

- UX设计章节介绍旅行订票应用的交互逻辑和通用的设计要点，对于类似的设计要点，开发者可以直接拿来使用。
- 架构设计章节推荐“一多”应用使用目录结构更清晰的三层架构，具体包括：数据层、逻辑层和展示层。
- 页面开发章节会将页面划分为不同区域，按照区域的开发顺序，介绍如何使用自适应布局和响应式布局实现不同的UI效果，具体区域包括：头部、内容区和底部。

阅读本文前，开发者需熟悉[ArkUI（方舟UI框架）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui)和页面开发的“一多”能力（参考[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)）。下文将详细介绍它们在“一多”开发实践中如何使用。

#### UX设计

[旅游住宿类](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/tourist-accommodation-0000001957241545)的多设备响应式设计指南可参考如上链接。

#### 架构设计

HarmonyOS的分层架构包括产品定制层、基础特性层和公共能力层，为开发者提供了一个清晰、高效、可扩展的设计架构。详细信息请参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)的逻辑设计。

#### 页面开发

本章介绍旅行订票应用中如何使用“一套代码、多端适配”的布局能力，完成页面层级的开发。下文将从不同页面展开，详细介绍每个页面区域使用的具体布局能力，帮助开发者从零开始进行旅行订票应用的开发。

#### 首页

旅行订票应用首页提供买票窗口，解决用户订票和预约酒店需求。首页内容围绕这一功能设计。

- 将首页划分为以下6个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/SW_-H6IZRQGF17r5Ge9u0g/zh-cn_image_0000002193850540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C884C847D23C8F2843100F2DA7E6624B61B351AE8C6EF43CF78C88E355C78375) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/u9Vuju3-T8SOVs18ZBQFkg/zh-cn_image_0000002193850524.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FF68DFCC68DA5EE8260718B74616234DF30C9724FF58C40E12D17E3F68B50F5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/bX4OOnS4T2aDlFD_6jPXdQ/zh-cn_image_0000002229450349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=49AC4A95BFEA90B1A06965A734FBB0746A89B2C666B4688F5B1B8F878AC54D88) |
- 分析各个区域的一多能力，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 底部/侧边栏 | 借助[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)监听断点变化改变位置。 |
  | 2 | 顶部控件 | [Select](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-select)和[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)中间增加[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)，实现拉伸能力。 |
  | 3 | 火车票选择 | 使用Tabs组件实现拉伸能力。 |
  | 4 | 功能入口 | 使用[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)，设置在不同断点下的displayCount属性来实现自适应布局的延伸能力。 |
  | 5 | 热门资讯 | 利用响应式布局的[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)，结合[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)和[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)，设置aspectRatio属性实现缩放能力。 |
  | 6 | 酒店预订 | 利用响应式布局的栅格布局，结合Stack组件和Grid组件，设置aspectRatio属性实现缩放能力。 |

#### 时间选择页

旅行订票时间选择页的主要功能是提供出行时间的选择，帮助用户快速确定出行日期，并筛选出相应日期的车票。

- 将时间选择页划分为两个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Fyhei2qXSBqROf65zTOuZg/zh-cn_image_0000002229335941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9667065A91D2F16405FFE7082A54EFD3FEBD8D483760F30C9BB3C3847C6188F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/Me523WguTwa_dfl3EawRoA/zh-cn_image_0000002193850532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=758EFE0BF594D983A127C2B7CE00028B06F102A7F97C395E24BFEC66C44CDD92) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/_ymAy1gqT5arGtNhQkgvfQ/zh-cn_image_0000002229335933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=886930EE235544BBE885EF7E56056DD18E7B72F1F4D2B228A79D085E4699E4E7) |
- 对各区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 日期 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |

#### 查询车票页

旅行订票查询车票页面主要用于筛选车票，帮助用户根据日期、始发站筛选车票，并支持按出发时间、价格和总时长对车票进行排序。

- 将查询车票划分为四个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/Xlp-CuU4RaqvdDp7D6o9Jg/zh-cn_image_0000002229335901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=8109E38CB43F783AA556C22EBBCD0FB84107E8636D0A0A4B6A576D9EECA24467) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/G6sJryQPS_a767T31ResQg/zh-cn_image_0000002229450301.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B048EE04AA133941712D8EA4962FE485F27B18DB4679032A48C5ADD001669C92) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/gIQ8xOEFQ9y61l_mL8ukHA/zh-cn_image_0000002194010068.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9CC4C971FE5F76AA95B38AF4322D6CF78DB6ADF2F610C56473CA7ACCD41B871) |
- 对各区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 日期选择 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |
  | 3 | 车票列表 | List组件实现延伸能力，layoutWeight实现拉伸能力。 |
  | 4 | 功能入口 | List组件实现延伸能力。 |

#### 查询车票上滑

旅行订票查询车票时，上滑动效的主要功能是隐藏筛选信息，以便用户更专注地浏览，获取更多信息。

- 将查询车票上滑动效划分为两个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/N_83dtVVSoCcoyIdYWGJoA/zh-cn_image_0000002194010044.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C604A5C17D7FE1D1F27EE9D8DBE83E996B6409F9EAB8A97343C111F48039D8E2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/pMgjJ50sRqiAa6ZfivYTeg/zh-cn_image_0000002194010028.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4F702961A71E6773B08D2AB9726BE62430648E936E56E754D809DA70A816296) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/aJC8H5GRQMSbzmQ7teT6SA/zh-cn_image_0000002229335877.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9920535B065A199D8746C4DEB7683AC79D003B54BEDD715649DF315458832257) |
- 对各个区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 车票列表 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |

#### 填写购票信息页

旅行订票的填写购票信息页提供订单确认和选择乘车人的功能，方便购票。

- 将填写购票信息页划分为六个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/ghuA2YzUQy2ifAEbWAHMBA/zh-cn_image_0000002194010032.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D54B73A7CA9A2585BC3CE32839D60C20B5A48B270EEEF0CDC3A433DF3ACEF71) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/_lXJhbdZTyqzS9rEXxcvuQ/zh-cn_image_0000002194010040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B6AADD2B524D7490AB7D702C094A3AC23473825AD4FB397FC2A242C53972F0C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/FepwKgHVSX-XcRfH8JQ_yA/zh-cn_image_0000002194010112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1262AD92BC09301849282891E0118A34AD1E153403E1AE0F6C9DF02A96E6A7D) |
- 对其中的各个区域分析使用的能力，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 日期栏 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)实现日期与按钮的拉伸自适应。 |
  | 3 | 火车票信息 | 使用栅格断点能力，设置在不同断点下实现拉伸能力。 |
  | 4 | 选择乘车人 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)实现选择乘车人卡片拉伸自适应。 |
  | 5 | 协议条款 | 使用栅格断点能力，设置在不同断点下顶部控件实现挪移布局。 |
  | 6 | 提交按钮 | 使用栅格断点能力，设置在不同断点下顶部控件实现挪移布局。 |

#### 提交订单页

旅行订票提交订单页主要展示车票和乘车人信息，方便用户确认订单的正确性。

- 将提交订单划分为五个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/NUB4RtetQWa7LBTqObyLlg/zh-cn_image_0000002194010092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=01370090200A548C6E484DD972018BB3AB5C018DA6D0A5DFB30CB12860C39206) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/x1ela4u0TvyJasN2g9siiw/zh-cn_image_0000002229335921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=32727FB5F907673AE2AA332035CE4DA623D190721D823FB7968A3D3D1743934B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/SHk4lgXfTwmMBianxuYKUA/zh-cn_image_0000002193850512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=250AFAE2CE23A3653F8363CF22ABBEA89D1522D4893D2137C7BF82DEB0F02FA3) |
- 对各区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 日期栏 | 使用拉伸能力实现日期与按钮的拉伸自适应。 |
  | 3 | 车票信息及乘车人信息 | 使用拉伸能力实现模块内部的拉伸自适应。 |
  | 4 | 协议条款 | 使用栅格断点能力，设置在不同断点下实现挪移布局。 |
  | 5 | 提交按钮 | 使用栅格断点能力，设置在不同断点下实现挪移布局。 |

#### 订单信息页

旅行订票订单信息页面展示订单服务详情和车票卡片信息，便于用户查看。

- 将订单信息页面划分为五个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/j4N_6dqGRTWZF4IB1ISa4g/zh-cn_image_0000002194010080.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7180820E457BC8BF1705F4D846D17DB693BA40BD3DDE6E975E5F0AD126E0D127) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/wjYmu24fQVumMKZEn1DvWg/zh-cn_image_0000002229450361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C06CB5DC0D38C4730D08F01D6AB32C9AED862AD4DEA311B486203969A5C301A0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/xN-adoDwQS-qFOfquhEZgw/zh-cn_image_0000002193850488.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1954197DC24D6577162D5537CA523EA88591FF21A7DA51284AE2B2D939D3B82) |
- 对各个区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 火车票订单信息 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |
  | 3 | 订单信息卡片 | Tabs组件实现延伸能力。 |
  | 4 | 服务列表 | Grid组件配合Swiper组件，实现延伸能力与均分能力。 |
  | 5 | 底部/侧边导航 | 使用栅格断点能力，设置在不同断点下Tabs组件的BarPosition属性。 |

#### 已支付订单信息页

旅行订票应用的已支付订单信息页主要用于查看和确认订单信息。

- 将已支付订单页划分为三个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/g-sQG8rwRRahN1T_Ox5G-Q/zh-cn_image_0000002229335937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=51FFD46574D8410754E06325EC43BE18DFC58610006361E1967AA949B5534641) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/stng4UDkROywPd1PtYkDKg/zh-cn_image_0000002193850528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5012A8D3123EC6845C7A31E186B0A3D0C302F8464A1A30182B310103426DC745) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/5tIA8BhRRnmmN15YDNle0w/zh-cn_image_0000002229335849.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D81914E85E653B4DA57846DD0999E37D38AC6CDB4B308A424FBB22BC92F03901) |
- 对其中各个区域的分析使用的能力及实现方案如下表所示：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 订单类型选择 | Tabs组件实现延伸能力。 |
  | 3 | 订单信息列表 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |

#### 酒店首页

旅行订票酒店首页主要提供酒店预订服务，满足用户预约酒店的需求。

- 将酒店首页划分为四个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/bCdNCwVnTCeLBZsVWUewsg/zh-cn_image_0000002194010052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D3A344E5139CC0EE32012483EAE6E6EFFD04969C643415579CE85CF43C4C9CC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/BAsq42BATkqre7-TiNnf6g/zh-cn_image_0000002194010116.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D5012D123DB46FDB46EAE913BFB17688326473F188E562A8ADBA6C447494C89) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/o7ofssXYSAayVBRlM-G0aQ/zh-cn_image_0000002194010036.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8CBB94D877CA0830772CA290547112FFBDD9201067A5ECA9E6C31004612168D) |
- 对各个区域使用的多项能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 卡片banner | Swiper组件实现，设置displayCount属性为auto。 |
  | 3 | 酒店推荐 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |
  | 4 | 底部/侧边导航 | 使用栅格断点能力，设置在不同断点下Tabs组件的BarPosition属性。 |

#### 酒店排行榜页面

酒店排行榜页展示酒店排名，方便用户选择。

- 将酒店排行榜页划分为三个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/QQBmNtr2S4aS0Rn5N3eqcA/zh-cn_image_0000002194010108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=50D63410BD905D393AA2D68501EED5F743CE0D3B106904905C43F3D1F961696A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/IzW8wUfET9SIPQeWCeBFmg/zh-cn_image_0000002194010104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=39CC80EEF82C97F9470D0FA66CCB4EC3E75A63567EF1A84DC9E74403FF266DA8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/T0jkqpUUSRC1H-6Zsog79Q/zh-cn_image_0000002194010060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0C3D2FB35FD35101F3EC03BB9162E7A5F17A094CF1DC05951DB6821393AD4E3) |
- 对各个区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 酒店类型选择 | Tabs组件实现延伸能力。 |
  | 3 | 酒店排行 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |

#### 酒店详情页

旅行订票酒店详情页提供酒店的详细信息，包括预览图、房间类型和价格，方便用户选择和预订酒店房间。

- 将酒店详情页划分为四个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/rqI3iTkJSSmlDdw_HEVLxA/zh-cn_image_0000002193850500.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BEC827698BC46E30706B5ABDD39B86D821DC3A2B48540555046BE59ED0E1DA2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/TulQW9IgTkauaCSOAg0RTw/zh-cn_image_0000002229335889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D90BFEE1D3C0C470F000B6E911D43612EC2BEB69F5B42B9434EFC75F22F8816) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/ouNWORLrSqeQA7A2hPOCmg/zh-cn_image_0000002194010056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=70F4502D9082B53DA4D185925ADB64A8F163B92F778E7C4E89BDF6DB2A5EBDE0) |
- 对各个区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 酒店卡片 | 使用[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)实现挪移布局。 |
  | 3 | 订房优惠 | 使用拉伸能力实现文字与按钮的拉伸自适应。 |
  | 4 | 房间详情 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |
- 顶部banner的具体实现

顶部横幅会根据不同的设备类型展示不同的效果。手机支持顶部横幅上滑，图片展开的动画效果。折叠屏设备支持使用Scroll组件展示小图，点击后更换为大图展示的效果。平板设备支持使用Swiper组件滑动切换视图的效果。

手机上滑展开、下滑收起，主要使用了Scroll组件的onReachStart属性和onWillScroll属性。

```
Scroll(this.scroller) {
  HotelDetailsPictureView({ topLength: this.topLength })
}
.scrollBar(BarState.Off)
.width('100%')
.height('100%')
.onReachStart(() => {
  if (!this.isInitialization) {
    this.topLength = 225;
    this.isInitialization = true;
  } else {
    this.topLength = 460;
  }
})
.onWillScroll((xOffset: number, yOffset: number)=>{
  if (yOffset > 0) {
    this.topLength = 225;
  }
})
```

折叠屏的实现使用Scroll组件支持滚动。小图的点击效果会改变大图内容，点击后将索引值作为参数传递，以修改大图。

```
Scroll() {
  Row() {
    ForEach(CommonConstants.HOTEL_PICTURE_MESSAGE, (item: Resource, index: number) => {
      Column() {
        Image(item)
          .width(CommonConstants.THIRTY_PERCENT)
          .borderRadius($r('app.float.hotel_grade_border'))
          .margin(index === CommonConstants.NUMBER_FOUR ? {} : { right: CommonConstants.FIVE_PERCENT })
          .onClick(() => {
            this.getMainPicture(index);
          })
      }
    }, (item: Resource) => JSON.stringify(item))
  }
}
.scrollBar(BarState.Off)
.margin({ top: $r('app.float.calendar_column_margin') })
.width(CommonConstants.NINETY_PERCENT)
.scrollable(ScrollDirection.Horizontal)
```

```
getMainPicture(index: number) {
  this.mainPictureResource = CommonConstants.HOTEL_PICTURE_MESSAGE[index];
}
```

平板则使用Swiper组件，完成滚动切换视图的功能。

```
Swiper() {
  ForEach(CommonConstants.HOTEL_PICTURE_MESSAGE, (item: Resource) => {
    Image(item)
      .width('100')
  }, (item: Resource) => JSON.stringify(item))
}
.width('40%')
.height('100%')
```

#### 低价日历页

旅行订票低价日历页提供预订房间的功能，帮助用户找到低价时段。

- 将低价日历划分为两个部分，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/_WoNH0c-TsCqY8kLylDiAQ/zh-cn_image_0000002194010064.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECF4E8CA04B7C2A5045C25A07462EA3D0E35F89DB222DBBE86FAEFFFC9004560) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/XniwYTIXRvaZPbM35KKq2Q/zh-cn_image_0000002194010132.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F6DBCEACB22FDDA617F46712B84DA89977C4320DA349425FE28CCC4DA1944AC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/Yvh5ReGbRe2YxqSgG4y3Vw/zh-cn_image_0000002229450373.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD3FDB829349F9AB64168B56318EEFD0D790A6C7B86AAB355B9E1F67568C6199) |
- 对其中的各个区域分析使用的一多能力，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部控件 | 使用栅格断点能力，设置在不同断点下顶部控件实现拉伸能力。 |
  | 2 | 日期 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)实现延伸能力，layoutWeight实现拉伸能力。 |
- 低价日历
  根据栅格布局监听断点变化，根据断点不同实现不同的响应效果。
  ```
  getFoldStatus() {
    if (this.isShowingCalendar) {
      this.dialogController.open();
    } else {
      this.dialogController.close()
    }
  }
  ```
  ```
  Column() {
    Image($r("app.media.cheap_day"))
      .width('15vp')
    Text(CommonConstants.ROOM_BUTTON_MESSAGES[5])
      .font({ size: '8fp', weight: 500 })
      .opacity(0.4)
  }
  .onClick(() => {
    if (this.breakPoint === 'sm') {
      this.pageInfos.pushPath(new NavPathInfo('LowPriceCalendarPage',[]));
    } else {
      this.isShowingCalendar = true;
    }
  })
  ```

#### 示例代码

- 多设备旅行订票界面
