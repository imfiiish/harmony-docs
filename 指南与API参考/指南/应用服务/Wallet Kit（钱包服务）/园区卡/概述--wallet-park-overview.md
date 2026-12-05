---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-overview
fileName: wallet-park-overview
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 园区卡"
updated: "2026-11-30 07:07:18"
---
# 概述

园区卡是华为钱包推出的面向企事业单位职员或学校学生的门禁解决方案，用户可将自己单位所属的入场凭证（如校园卡）等添加到华为钱包，并使用手机来通过单位门禁。

园区卡依托华为钱包行业标准卡集成方案，基于华为手机“芯-端-云”一体化的安全能力将一卡通模拟至华为钱包内。用户可通过网页、短信、Email、App等多种方式进行添加卡片操作。

#### 系统架构

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/OJy_dNFYRnyRPNmi3kxFJA/zh-cn_image_0000002826632917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=48B2136D944CAD3DF2DA880174DAF9681A50D07D00947CC337C0C85B6B7A0725)

| 角色 | 说明 |
| --- | --- |
| 园区卡后台服务 | 负责园区员工身份认证的云侧实现。 |
| Wallet Kit服务器 | 提供服务器接口，用于开发者进行云云对接，推送园区卡数据。 |
| 园区卡管理平台 | 负责园区卡的管理和发卡。 |
| 园区卡应用/元服务 | 负责园区员工身份认证的端侧实现。 |
| 钱包App | 实现园区卡业务能力，提供刷卡功能。 |
| Wallet Kit框架 | 提供Wallet Kit对外接口。 |
| Wallet Kit Applet | 安全存储园区卡数据，支持nfc刷卡。 |
| 园区卡闸机 | 作为园区门禁和消费受理端，和移动终端进行身份核验与支付扣款。 |

#### UI设计

#### 园区卡开通

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/YMfDhYI9ToqnpeAMH1JHNg/zh-cn_image_0000002826512977.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A1A9ED635CC2C0F05D23DFA4552A9D66D68A4A429FF5069825FF0E6E3F9F826)

#### 园区卡展示

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/Kr9N-9oGRZGRkqRiuKdmZw/zh-cn_image_0000002798152980.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFFF3D63A5EFE9C607E94DBE0E1B20A7BDC3CEE4C0167A105CAEF07FD4203A0C)

#### 接入流程

开发者可以参考以下接入流程，完成园区卡业务相关准备及场景化能力开发。

| 序号 | 步骤 | 说明 |
| --- | --- | --- |
| 1 | 应用开发准备 | 请先参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成基本准备工作和指纹配置，再继续以下开发活动。 |
| 2 | 创建Wallet Kit服务 | 参考开发准备，[创建Wallet Kit服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-prepare#创建wallet-kit服务)。 |
| 3 | 开通园区卡 | 开通卡片，参考[开通园区卡](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-scene-open)章节。 |
| 4 | 查看园区卡 | 查看卡片，参考[查看园区卡](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-scene-view)章节。 |
| 5 | 更新园区卡 | 更新卡片，参考[更新园区卡](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-scene-update)章节。 |
| 6 | 删除园区卡 | 删除卡片，参考[删除园区卡](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-scene-delete)章节。 |
| 7 | 生成展示二维码（可选） | 参考[生成展示二维码](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-scene-qr)章节。 |
