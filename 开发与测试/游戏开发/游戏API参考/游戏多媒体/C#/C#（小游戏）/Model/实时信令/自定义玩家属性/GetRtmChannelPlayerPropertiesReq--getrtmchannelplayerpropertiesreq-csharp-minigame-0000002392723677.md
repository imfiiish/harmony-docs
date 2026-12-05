---
title: "GetRtmChannelPlayerPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-csharp-minigame-0000002392723677
fileName: getrtmchannelplayerpropertiesreq-csharp-minigame-0000002392723677
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏） > Model > 实时信令 > 自定义玩家属性"
updated: "2026-10-26 08:59:42"
---
# GetRtmChannelPlayerPropertiesReq

| Class Info |
| --- |
| public class GetRtmChannelPlayerPropertiesReq 查询RTM频道内玩家自定义属性请求。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| OpenIds | List<string> | 玩家ID集合。最多支持100人。 |
