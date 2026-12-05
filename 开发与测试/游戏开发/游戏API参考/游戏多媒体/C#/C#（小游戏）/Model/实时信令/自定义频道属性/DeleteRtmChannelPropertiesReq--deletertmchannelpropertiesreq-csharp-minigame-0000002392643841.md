---
title: "DeleteRtmChannelPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-csharp-minigame-0000002392643841
fileName: deletertmchannelpropertiesreq-csharp-minigame-0000002392643841
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏） > Model > 实时信令 > 自定义频道属性"
updated: "2026-10-26 08:59:42"
---
# DeleteRtmChannelPropertiesReq

| Class Info |
| --- |
| public class DeleteRtmChannelPropertiesReq 删除RTM频道自定义属性请求。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| Keys | List<string> | 频道自定义属性key集合，最多支持5条。 |
