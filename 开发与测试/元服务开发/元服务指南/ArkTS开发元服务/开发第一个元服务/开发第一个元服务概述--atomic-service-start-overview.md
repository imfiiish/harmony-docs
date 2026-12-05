---
title: "开发第一个元服务概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-service-start-overview
fileName: atomic-service-start-overview
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 开发第一个元服务"
updated: "2026-11-27 07:14:26"
---
# 开发第一个元服务概述

本文档适用于HarmonyOS元服务开发的初学者。

为了帮助您快速了解元服务工程目录的构成，并熟悉元服务开发流程，我们将构建一个简单的元服务：

- 带有一张2*2的具备简单动画效果的服务卡片，图标采用工程默认，作为元服务入口。
  如果不创建元服务卡片，可通过负一屏的元服务图标作为元服务入口。图片样式规范请参考[元服务设计基础信息-图标](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-overview-0000001900384976#section158386422413)。
  卡片效果如下图所示。
  **图1**元服务卡片按钮点击动画效果 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/EPIO6pcQTZGCI1LgdfndVQ/zh-cn_image_0000002744123499.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=386D6A23A74ACB4328BB9286B0E2F735677FEE47817649A65078DD728E9FA0CA)
  API 11 Stage模型及以上，创建元服务工程或在元服务工程中创建模块时，不再默认创建服务卡片和EntryCard。
  当前示例将单独新建一个元服务卡片。
- 元服务首页具有页面跳转/返回功能，如下图所示。
  **图2**元服务的页面跳转效果 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/plthtNjPToO_FPkMx0s8xQ/zh-cn_image_0000002714364626.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=26F55339210BB1443958435B8CC3AB8BB940D92BC34E67BC4B04E1660EAF149A)

#### 工具准备

安装最新版

DevEco Studio

。

本文以DevEco Studio 5.0.3.403 Windows版本为例。

完成上述操作后，可参照以下任一章节进行下一步体验和学习。
