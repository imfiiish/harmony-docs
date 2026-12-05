---
title: "更新通用凭证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-generalcard-scene-update
fileName: wallet-generalcard-scene-update
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 通用凭证 > 开发场景"
updated: "2026-11-30 07:09:20"
---
# 更新通用凭证

当通用凭证信息发生变更时，如预约时间变更、状态更新等，更新钱包中的凭证数据。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/1Yqapv_4QnuGi-n8UYtkcQ/zh-cn_image_0000002826632931.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=118F7C307241F367B2FF92541F57E272B2B0C10158B75DB85894B19583FDE52F)

#### 服务端开发

1. 用户进入钱包卡详情页面后，钱包服务器向开发者服务器主动触发检测更新。
2. 开发者服务器检测到变化，通知钱包服务器进行通用凭证数据更新，钱包服务端给钱包推送更新通知。
