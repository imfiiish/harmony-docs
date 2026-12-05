---
title: "AvailableRoomsResponse"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-availableroomsresponse-server-ts-0000002361676168
fileName: gameobe-availableroomsresponse-server-ts-0000002361676168
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > 服务端SDK > TypeScript > 对象定义"
updated: "2026-10-26 08:59:41"
---
# AvailableRoomsResponse

| Interface Info |
| --- |
| export interface AvailableRoomsResponse : [BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-server-ts-0000002361516296) 获取房间列表响应。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| rooms | [RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-server-ts-0000002395356105)[] | 房间信息列表。 |
| count | number | 当前查询返回的房间个数。 |
| offset | string \| number | 分页查询偏移下标。 |
| hasNext | 0 \| 1 | 是否有下一页。 0：没有1：有 |
