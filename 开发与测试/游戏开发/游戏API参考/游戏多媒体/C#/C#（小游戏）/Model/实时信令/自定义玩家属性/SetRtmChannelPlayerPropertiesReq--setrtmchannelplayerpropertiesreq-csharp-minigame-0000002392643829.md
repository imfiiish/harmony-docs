---
title: "SetRtmChannelPlayerPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-csharp-minigame-0000002392643829
fileName: setrtmchannelplayerpropertiesreq-csharp-minigame-0000002392643829
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏） > Model > 实时信令 > 自定义玩家属性"
updated: "2026-10-26 08:59:42"
---
# SetRtmChannelPlayerPropertiesReq

| Class Info |
| --- |
| public class SetRtmChannelPlayerPropertiesReq 设置RTM频道玩家自定义属性请求。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| PlayerProperties | Dictionary<string, string> | 频道内玩家属性。属性Key最长100个字节，属性Value最长1948个字节。最多可设置5组。 |
