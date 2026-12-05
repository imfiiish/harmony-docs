---
title: "UpdateGroupConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updategroupconfig-js-0000002361675964
fileName: gameobe-updategroupconfig-js-0000002361675964
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 对象定义 > 队伍对象"
updated: "2026-10-26 08:59:40"
---
# UpdateGroupConfig

| Interface Info |
| --- |
| export interface UpdateGroupConfig 更新队伍信息参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| groupName | string | Optional | 新的队伍名称。 |
| ownerId | string | Optional | 新的队长ID。 |
| customGroupProperties | string | Optional | 自定义队伍属性，最大支持2048个字符。 |
| isLock | number | Optional | 队伍是否禁止加入。 0：不禁止1：禁止 |
