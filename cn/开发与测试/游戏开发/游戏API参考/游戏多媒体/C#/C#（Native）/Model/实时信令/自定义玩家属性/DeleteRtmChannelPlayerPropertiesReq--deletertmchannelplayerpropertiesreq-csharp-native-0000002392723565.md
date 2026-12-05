---
title: "DeleteRtmChannelPlayerPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-csharp-native-0000002392723565
fileName: deletertmchannelplayerpropertiesreq-csharp-native-0000002392723565
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Model > 实时信令 > 自定义玩家属性"
updated: "2026-10-26 08:59:42"
---
# DeleteRtmChannelPlayerPropertiesReq

| Class Info |
| --- |
| public class DeleteRtmChannelPlayerPropertiesReq 删除RTM频道内玩家自定义属性请求。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| Keys | List<string> | 频道内玩家自定义属性key集合，最多支持5条。 |
