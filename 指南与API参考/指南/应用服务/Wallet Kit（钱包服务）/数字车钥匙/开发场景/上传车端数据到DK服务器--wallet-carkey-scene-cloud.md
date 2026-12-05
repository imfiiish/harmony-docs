---
title: "上传车端数据到DK服务器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-cloud
fileName: wallet-carkey-scene-cloud
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 数字车钥匙 > 开发场景"
updated: "2026-11-30 07:09:23"
---
# 上传车端数据到DK服务器

车端可通过钱包提供的通道上传自定义数据，用于获取DK服务器存储的钥匙状态、权限信息等云端数据，钱包作为中间桥梁透传交互数据，提供完整的业务闭环渠道。

#### 交互流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/dwSxCgOmRumtSLPZPuDuJQ/zh-cn_image_0000002798152976.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D92EEB63CCB13DB54368FCC8E76F2AC93E6C2DA42031AC061178EE9215D706C)

#### 典型场景

当车辆的车钥匙**首次**开通且完成认证之后，车端需要上传数据给DK服务器，DK服务器处理之后返回结果给车端。可参考[上传车端数据到DK服务器](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-carkey#上传车端数据到dk服务器)进行适配。
