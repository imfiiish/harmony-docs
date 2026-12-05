---
title: "ArkTS卡片界面开发概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-page-overview
fileName: arkts-ui-widget-page-overview
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Form Kit（卡片开发服务） > ArkTS卡片开发（推荐） > ArkTS卡片提供方开发指导 > ArkTS卡片UI界面开发"
updated: "2026-11-30 07:12:09"
---
# ArkTS卡片界面开发概述

ArkTS卡片开发采用通用[ArkTS语言](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/learning-arkts)，开发者可以使用[ArkTS声明式开发范式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-development-overview)开发ArkTS卡片页面。

如下卡片页面由DevEco Studio模板自动生成，开发者可以根据自身的业务场景进行调整。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/qbKM9WPDSciQYtLXDXFnAA/zh-cn_image_0000002826511869.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=4653E4945AE6A951144000AADF817D73FBDADABE2BFFFCB651FA029EFE70FF15)

#### ArkTS卡片支持的页面能力

ArkTS卡片具备JS卡片的全量能力，并且新增了动效能力和自定义绘制的能力，支持[ArkTS声明式开发范式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-development-overview)的部分组件、事件、动效、数据管理、状态管理能力。

对于支持在ArkTS卡片UI界面中使用的接口，会添加“卡片能力”的标记，如：从API version 12开始，该接口支持在ArkTS卡片中使用。同时请留意卡片场景下的能力差异说明。

例如：以下说明表示CircleShape可在ArkTS卡片中使用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/UNAT-HNPTLSw_s85F1fjVQ/zh-cn_image_0000002798151870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8A3C557265A992856D47428E012BDECB9FAA5467BDFF6BB3E729D85AF215062)
