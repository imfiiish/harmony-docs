---
title: "UpdateRoomInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroominfo-js-0000002395196017
fileName: gameobe-updateroominfo-js-0000002395196017
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 对象定义 > 房间对象"
updated: "2026-10-26 08:59:41"
---
# UpdateRoomInfo

| Interface Info |
| --- |
| export interface UpdateRoomInfo 可更新的房间信息。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| roomName | string | Optional | 房间名称，长度不超过64个字符。 |
| customRoomProperties | string | Optional | 自定义房间属性，最大支持2048个字符。 |
| ownerId | string | Optional | 房主的玩家ID。 |
| isPrivate | number | Optional | 房间是否私有。 0：公开1：私有 |
| isLock | number | Optional | 房间是否锁定。 0：非锁定1：锁定 说明： 锁定状态的房间允许查询，但不允许加入。 |
| roomType | string | Optional | 自定义的房间类型。 |
