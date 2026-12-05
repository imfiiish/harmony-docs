---
title: "使用限制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-restrictions-0000002395350545
fileName: gameobe-restrictions-0000002395350545
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战"
updated: "2026-10-26 08:59:01"
---
# 使用限制

#### 设备限制

设备限制是指联机对战SDK对用户终端的限制。

| 限制项 | 限制 |
| --- | --- |
| 设备品牌 | 无限制。 |
| Android OS | 无限制。 |
| iOS OS | 无限制。 |
| Web浏览器 | Chrome 51及以上Edge 79及以上Firefox 54及以上华为浏览器Safari 10及以上UC桌面浏览器 建议最新版(6.2.4094.1)QQ桌面浏览器 10.4及以上IE11 |
| EMUI（针对华为手机） | 无限制。 |
| HMS Core APK | 无限制。 |
| 应用市场客户端 | 无限制。 |

#### 配额限制

| 配额类型 | 配额 |
| --- | --- |
| 单个房间的maxPlayers值 | [1, 100] |
| 当前游戏所有房间maxPlayers值之和 | 同一时间，所有房间maxPlayers值之和≤10000。 说明： 如需申请调整，您可通过企业QQ：2851508860 / 2851508868联系华为工作人员。 |
| 接口限流 | 不同接口的流控值不同，具体分为： ①发送帧数据（sendFrame）：120次请求/s②房主更新房间信息（updateRoomProperties） + 发送消息给房间内其他玩家（sendToClient） + 发送消息给实时服务器（sendToServer） + 更新玩家自定义状态（updateCustomStatus） + 更新玩家自定义属性（updateCustomProperties） + 请求补帧（requestFrame）：50次请求/s③单个游戏的所有方法限流：10000次请求/s 说明： 如需申请调整，您可通过企业QQ：2851508860 / 2851508868联系华为工作人员。 |
| 补帧数 | 单次最大支持500帧。 |
