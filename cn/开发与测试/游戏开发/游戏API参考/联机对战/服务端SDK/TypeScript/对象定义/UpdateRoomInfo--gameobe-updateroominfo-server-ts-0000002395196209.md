---
title: "UpdateRoomInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroominfo-server-ts-0000002395196209
fileName: gameobe-updateroominfo-server-ts-0000002395196209
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > 服务端SDK > TypeScript > 对象定义"
updated: "2026-10-26 08:59:41"
---
# UpdateRoomInfo

| Interface Info |
| --- |
| export interface UpdateRoomInfo 可更新的房间信息。 |

#### Property Summary

以下字段均为非必填字段，为空时则不修改该项属性。

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| ownerId | string | Optional | 房间房主ID。 |
| isPrivate | number | Optional | 房间是否私有。 0：公开1：私有 |
| customRoomProperties | string | Optional | 自定义的房间属性。 |
| isLock | number | Optional | 房间是否锁定，锁定状态不允许加入房间。 0：非锁定1：锁定 |
| roomName | string | Optional | 房间名称。 |
| roomType | string | Optional | 房间类型。 |
