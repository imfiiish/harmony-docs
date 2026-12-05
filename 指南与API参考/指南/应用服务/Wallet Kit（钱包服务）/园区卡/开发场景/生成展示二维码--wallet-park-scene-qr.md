---
title: "生成展示二维码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-scene-qr
fileName: wallet-park-scene-qr
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 园区卡 > 开发场景"
updated: "2026-11-30 07:09:23"
---
# 生成展示二维码

用户可以通过钱包动态展示的二维码，实现支付功能，同时支持实时通知扫码结果并刷新页面。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/eoh7EdWnRPqdKY3qGJmz5Q/zh-cn_image_0000002826632925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=75A4043CDF33806A664FE6A01E4971C831645504D88EA5297C5F168CC7D0A4A4)

#### 服务端开发

接入Wallet Kit服务时，若选择动态二维码方式，开发者服务器需要实现以下服务器接口，以便钱包实时请求二维码，并支持扫码后跳转到结果页。

1. 用户操作钱包进入刷卡页，请求开发者服务器申请二维码。
2. 钱包使用二维码进行扫码，开发者服务器通知扫码结果给钱包服务器，钱包进行扫码结果刷新。
