---
title: "MatchRoomConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchroomconfig-js-0000002395196009
fileName: gameobe-matchroomconfig-js-0000002395196009
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 对象定义 > 客户端对象 > 匹配配置"
updated: "2026-10-26 08:59:41"
---
# MatchRoomConfig

| Interface Info |
| --- |
| export interface MatchRoomConfig 房间匹配参数配置。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| matchParams | Record<string, string> | Optional | 自定义匹配参数，最多支持5条匹配规则。 |
| maxPlayers | number | Mandatory | 房间最大支持人数，取值范围为[1, 100]。 说明： 可用于匹配不到房间时创建房间。 |
| roomType | string | Optional | 房间类型。 说明： 可用于匹配不到房间时创建房间。 |
| customRoomProperties | string | Optional | 自定义房间属性。 说明： 可用于匹配不到房间时创建房间。 |
