---
title: "更新活动/景点门票"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-ticket-scene-update
fileName: wallet-ticket-scene-update
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 活动/景点门票 > 开发场景"
updated: "2026-11-30 07:09:20"
---
# 更新活动/景点门票

当门票信息发生变更时，如座位变更、入场提醒等，更新钱包中的凭证数据。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/J8zUy3NrQ8ay6M5OY_Nn4g/zh-cn_image_0000002826632931.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C8E31CCA1B6186A38BFC786ADCB6B60F0F3F5BB71393EBD527F4759733C4EA7)

#### 服务端开发

1. 用户进入钱包卡详情页面后，钱包服务器向开发者服务器主动触发检测更新。
2. 开发者服务器检测到变化，通知钱包服务器进行活动/景点门票数据更新，钱包服务端给钱包推送更新通知。
