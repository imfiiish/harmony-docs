---
title: "SetRtmChannelPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-csharp-minigame-0000002392643837
fileName: setrtmchannelpropertiesreq-csharp-minigame-0000002392643837
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏） > Model > 实时信令 > 自定义频道属性"
updated: "2026-10-26 08:59:42"
---
# SetRtmChannelPropertiesReq

| Class Info |
| --- |
| public class SetRtmChannelPropertiesReq 设置RTM频道自定义属性请求。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| ChannelProperties | Dictionary<string, string> | 频道属性。属性Key最长100个字节，属性value最长1948个字节。最多可设置5条。 |
