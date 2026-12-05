---
title: "更新出行凭证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-scene-update
fileName: wallet-travel-scene-update
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 出行凭证 > 开发场景"
updated: "2026-11-30 07:09:20"
---
# 更新出行凭证

当出行凭证信息发生变更时，如登机口变更、延误信息等，更新钱包中的凭证数据。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/E9sZCaKSRFWhTzIVOHcYPw/zh-cn_image_0000002826632931.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C8CBA211FDB54D5B06F485CC44D99574098C30281D30E9AFC4E12B9F5DCFB83)

#### 服务端开发

1. 用户进入钱包卡详情页面后，钱包服务器向开发者服务器主动触发检测更新。
2. 开发者服务器检测到变化，通知钱包服务器进行出行凭证数据更新，钱包服务端给钱包推送更新通知。
