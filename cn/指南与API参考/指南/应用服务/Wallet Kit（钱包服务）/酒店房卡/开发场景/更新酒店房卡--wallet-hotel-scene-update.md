---
title: "更新酒店房卡"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-hotel-scene-update
fileName: wallet-hotel-scene-update
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 酒店房卡 > 开发场景"
updated: "2026-11-30 07:09:20"
---
# 更新酒店房卡

当用户更换房间时，更新钱包中的房卡数据，自动同步为新房间号，无需重新开卡。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/2tmmtNH7QSGV1bFkN0vYJQ/zh-cn_image_0000002798153000.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEEB1AB1C6B0BE9D21B200AD4C41EDD4E3F2EE92F6265410065A48C5898F1DF6)

#### 服务端开发

1. 用户进入钱包卡详情页面后，钱包服务器向开发者服务器主动触发酒店房卡检测更新（每日最多一次）。
2. 开发者服务器检测到变化，通知钱包服务器进行酒店房卡数据更新。
