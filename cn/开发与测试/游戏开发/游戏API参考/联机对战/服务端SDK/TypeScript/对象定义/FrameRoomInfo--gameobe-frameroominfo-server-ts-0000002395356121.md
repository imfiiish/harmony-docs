---
title: "FrameRoomInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameroominfo-server-ts-0000002395356121
fileName: gameobe-frameroominfo-server-ts-0000002395356121
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > 服务端SDK > TypeScript > 对象定义"
updated: "2026-10-26 08:59:41"
---
# FrameRoomInfo

| Interface Info |
| --- |
| export interface FrameRoomInfo 帧数据房间信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| roomName | string | 房间名称。 |
| customProp | string | 自定义玩家属性。 |
| roomOwner | string | 房主ID。 |
| isPrivate | number | 房间是否私有。 0：公开1：私有 默认值为0。 |
| isLock | number | 房间是否允许其他玩家加入。 0：允许1：禁止 默认值为0。 |
| roomType | string | 房间类型。 |
