---
title: "MatchPlayerInfoParam"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayerinfoparam-csharp-0000002361676032
fileName: gameobe-matchplayerinfoparam-csharp-0000002361676032
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 客户端对象 > 匹配配置"
updated: "2026-10-26 08:59:42"
---
# MatchPlayerInfoParam

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class MatchPlayerInfoParam 包含匹配规则的玩家信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| PlayerId | string | 玩家联机对战账号ID。 说明： 联机对战服务在初始化后，根据玩家ID为玩家生成的联机对战账号ID。 |
| MatchParams | Dictionary<string, string> | 自定义匹配参数，JSON结构，最多支持5条匹配规则。key为属性名，value为属性值，如 {"level" : "10" , "score" : "100"}。 说明： 该参数中的属性名需要与matchCode所属规则中配置的玩家属性一一对应。 |
