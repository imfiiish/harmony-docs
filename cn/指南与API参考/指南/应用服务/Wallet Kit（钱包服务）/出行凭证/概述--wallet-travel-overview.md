---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-overview
fileName: wallet-travel-overview
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 出行凭证"
updated: "2026-11-30 07:07:19"
---
# 概述

出行凭证即在用户购买机票或车票后所产生的电子乘车凭据，用户可在华为钱包中方便查看。

#### 系统架构

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/7KgkRtc4TcG5UDBvAwCvHw/zh-cn_image_0000002826512985.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=501E423B41B57CF936399E148B7E17DE95B9A6307353CC83C2A1143AE6CDE90B)

| 角色 | 说明 |
| --- | --- |
| 开发者服务器 | 负责卡片管理的云侧实现。 |
| Wallet Kit服务器 | 提供服务器接口，用于开发者进行云云对接，推送卡片数据。 |
| 受理端POS | 提供扫码能力。 |
| 开发者客户端 | 负责卡片管理的端侧实现。 |
| 钱包App | 实现数字卡片业务能力。 |
| Wallet Kit框架 | 提供Wallet Kit对外接口。 |

#### UI设计

#### 出行凭证开通

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/oBacIOt4Sqa0PcUrd-CndQ/zh-cn_image_0000002826632939.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B5E1C4B87ED4F9D0F0CBCF98A0FE1A3548752F2E4DEEADA04433C16443D8602)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/jGSkIX75RYWcLLPTRHKB-g/zh-cn_image_0000002826512999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=469F4698925CCF864EC3618564F82B7F06A90C1F9E277D2A14771D88F83207BF)

#### 出行凭证展示

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/wyzCXncpT26kcfRawa6neQ/zh-cn_image_0000002798153002.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=7127C9C5D20DC22C31AF53CCFCD8F7C11E229E404C94A4662D8FAA8A509B2D20)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/RIXpy2ySS0KJDl5XJ7yLVg/zh-cn_image_0000002797993074.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=46B7C082BFE7C3FF0033011879F003B44EAA589156783C7AAE15093FD3068048)

#### 接入流程

开发者可以参考以下接入流程，完成出行凭证业务相关准备及场景化能力开发。

| 序号 | 步骤 | 说明 |
| --- | --- | --- |
| 1 | 应用开发准备 | 请先参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成基本准备工作和指纹配置，再继续以下开发活动。 |
| 2 | 创建Wallet Kit服务 | 参考开发准备，[创建Wallet Kit服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-prepare#创建wallet-kit服务)。 |
| 3 | 开通出行凭证 | 开通卡片，参考[开通出行凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-open)章节。 |
| 4 | 查看出行凭证 | 查看卡片，参考[查看出行凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-view)章节。 |
| 5 | 更新出行凭证 | 更新卡片，参考[更新出行凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-update)章节。 |
| 6 | 删除出行凭证 | 删除卡片，参考[删除出行凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-delete)章节。 |
