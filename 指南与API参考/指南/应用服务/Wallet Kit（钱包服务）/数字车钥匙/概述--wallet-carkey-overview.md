---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-overview
fileName: wallet-carkey-overview
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 数字车钥匙"
updated: "2026-11-30 07:07:17"
---
# 概述

华为数字车钥匙基于华为钱包"芯-端-云"一体化安全能力，集成SE、TEE等安全芯片能力，满足ICCE标准，支持NFC、蓝牙、星闪等多种连接方式，可将车钥匙功能数字化集成至移动终端，无需实体钥匙即可实现车辆开门、启动、无感解闭锁等功能。

#### 系统架构

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/t8nJtq6vR7WgHLaljwdcbQ/zh-cn_image_0000002826632903.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=05D4E3BF3ACB62A2E3BC5159A2157239BBBC71EC9348E54FB106BD57ACB11FE5)

| 角色 | 说明 |
| --- | --- |
| 开发者服务器 | 负责车辆管理和车主身份认证的云侧实现。 |
| Wallet Kit服务器 | 提供服务器接口，用于开发者进行云云对接，推送车钥匙数据。 |
| 车云钥匙管理平台 | 负责车钥匙的管理和发卡。 |
| 车主App | 负责车辆管理和车主身份认证的端侧实现。 |
| 钱包App | 实现车钥匙业务能力，提供刷卡、车控、无感解闭锁等功能。 |
| Wallet Kit框架 | 提供Wallet Kit对外接口。 |
| ICCE Applet | 安全存储车钥匙数据，支持nfc刷卡和无感钥匙认证。 |
| 车辆 | 负责车钥匙系统的车端实现。 |

#### UI设计

#### 车钥匙开通

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/EYSLkdH8Q0-Jftk10iaZGA/zh-cn_image_0000002826512961.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEBDE4420B4BF46F1D2E59948D33E1CB3E698B91A081F1547B285AA44FA10E13)

#### 车钥匙展示

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/4IUPvz2FSo-8OgW2DDNEJg/zh-cn_image_0000002798152966.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3EB9138EF28D8A1D9C8AD205D983B763CE1323B451D373714EF29A4A35B470D)

#### 典型交互场景

**用户持手机在车主App申请开通车钥匙：**

DK服务器将钥匙卡片信息通过钱包服务器传递给华为钱包，同时写入到手机安全芯片的车钥匙 Applet实例。

**车辆和移动终端的通信方式：**

- 车辆NFC模块（通常位于主驾后视镜，主驾B柱）使用NFC通道和终端设备安全芯片通信。
- 车辆BLE模块通过蓝牙通道与终端设备的安全芯片通信。
- 车辆SLE模块通过星闪通道与终端设备的安全芯片通信。

#### 接入流程

开发者可以参考以下接入流程，完成数字车钥匙业务相关准备及场景化能力开发。

| 序号 | 步骤 | 说明 |
| --- | --- | --- |
| 1 | 应用开发准备 | 请先参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成**企业应用**基本准备工作和指纹配置，再继续以下开发活动。 |
| 2 | 准备信息 | 参考[开发准备](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-prepare)，准备相关图片素材及配置信息。 |
| 3 | 创建Wallet Kit服务 | 在AGC上[创建Wallet Kit服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-prepare#创建wallet-kit服务)。 |
| 4 | 开通车钥匙 | [开通](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-open)数字车钥匙，包括添加前检查、申请车钥匙、激活车钥匙等。 |
| 5 | 查看车钥匙 | [查看](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-view)本设备开通的数字车钥匙。 |
| 6 | 更新车钥匙 | [更新](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-update)数字车钥匙实例。 |
| 7 | 使用车钥匙 | [使用](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-control)数字车钥匙，包括查询连接状态、配对连接、发送车控指令等。 |
| 8 | 迁移车钥匙 | 数字车钥匙从旧设备[迁移](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-migration)至新设备。 |
| 9 | 删除车钥匙 | [删除](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-delete)本设备开通的数字车钥匙。 |
| 10 | 上传车端数据到DK服务器 | 通过钱包提供的通道[上传车端数据](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-scene-cloud)，实现车端与DK服务器之间的通信能力。 |
