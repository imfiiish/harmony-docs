---
title: "CreateGroupConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupconfig-csharp-0000002395355977
fileName: gameobe-creategroupconfig-csharp-0000002395355977
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 客户端对象 > 队伍配置"
updated: "2026-10-26 08:59:41"
---
# CreateGroupConfig

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class CreateGroupConfig 创建小队参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| GroupName | string | Optional | 队伍名称。 |
| IsLock | int | Optional | 队伍是否禁止加入。 0：不禁止1：禁止 默认值为0。 |
| IsPersistent | int | Optional | 是否持久化。 0：不持久化1：持久化 默认值为0。 |
| CustomGroupProperties | string | Optional | 自定义队伍属性。 |
| CustomPlayerStatus | string | Optional | 自定义玩家状态。 |
| CustomPlayerProperties | string | Optional | 自定义玩家属性。 |
| MaxPlayers | int | Mandatory | 队伍最大支持人数，取值范围为[1, 100]。 |
