---
title: "SendToClientInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoclientinfo-js-0000002361675960
fileName: gameobe-sendtoclientinfo-js-0000002361675960
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 对象定义 > 房间对象"
updated: "2026-10-26 08:59:41"
---
# SendToClientInfo

| Interface Info |
| --- |
| export interface SendToClientInfo 发送房间内消息参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| type | int | Mandatory | 消息接收者类型。 0：发送给房间内全部玩家1：发送给房间内除本人外的其他所有玩家2：发送给[recvPlayerIdList](#ZH-CN_TOPIC_0000002361675960__p17901042161111)的玩家 |
| msg | string | Mandatory | 消息内容，最大支持512个字符。 |
| recvPlayerIdList | string[] | Optional | 接收消息的玩家ID列表。 |
