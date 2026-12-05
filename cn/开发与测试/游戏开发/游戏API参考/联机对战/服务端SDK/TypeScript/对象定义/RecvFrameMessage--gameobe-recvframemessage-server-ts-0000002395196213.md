---
title: "RecvFrameMessage"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvframemessage-server-ts-0000002395196213
fileName: gameobe-recvframemessage-server-ts-0000002395196213
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > 服务端SDK > TypeScript > 对象定义"
updated: "2026-10-26 08:59:41"
---
# RecvFrameMessage

| Interface Info |
| --- |
| export interface RecvFrameMessage 服务端推送消息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| currentRoomFrameId | number | 当前房间的帧数据ID。 |
| frameInfo | [FrameInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameinfo-server-ts-0000002361676160)[] | 帧消息。 |
| ext | [FrameExtInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameextinfo-server-ts-0000002395356117) | 附加信息。 |
| isReplay | boolean | 是否为补帧。 true：补帧false：正常帧 |
| time | number | 该帧到达实时服务器的时间戳，即到达时间距离1970年1月1日0点的毫秒数。 |
