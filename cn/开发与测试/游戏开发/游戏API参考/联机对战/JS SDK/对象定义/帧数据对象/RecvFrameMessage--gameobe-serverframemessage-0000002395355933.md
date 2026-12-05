---
title: "RecvFrameMessage"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverframemessage-0000002395355933
fileName: gameobe-serverframemessage-0000002395355933
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 对象定义 > 帧数据对象"
updated: "2026-10-26 08:59:40"
---
# RecvFrameMessage

| Interface Info |
| --- |
| export interface RecvFrameMessage 服务端推送消息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| currentRoomFrameId | number | 当前房间的帧数据ID。 |
| frameInfo | [FrameInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameinfo-0000002361516096)[] | 帧消息。 |
| ext | [FrameExtInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameextinfo-0000002361675988) | 附加信息。 |
| isReplay | boolean | 是否为补帧。 true：补帧false：正常帧 |
| time | number | 该帧到达客户端时间戳，即到达时间距离1970年1月1日0点的毫秒数。 |
