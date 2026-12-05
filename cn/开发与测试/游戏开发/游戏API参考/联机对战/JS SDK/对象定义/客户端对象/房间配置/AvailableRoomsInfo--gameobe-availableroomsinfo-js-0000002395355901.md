---
title: "AvailableRoomsInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-availableroomsinfo-js-0000002395355901
fileName: gameobe-availableroomsinfo-js-0000002395355901
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 对象定义 > 客户端对象 > 房间配置"
updated: "2026-10-26 08:59:41"
---
# AvailableRoomsInfo

| Interface Info |
| --- |
| export interface AvailableRoomsInfo 可匹配房间列表信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| rooms | [RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-js-0000002395355913)[] | 单次请求的房间列表。 |
| count | number | 所有房间的总数。 |
| offset | number \| string | 偏移量，作为下一次查询请求的入参。 |
| hasNext | 0 \| 1 | 是否有下一页。 0：有1：无 |
