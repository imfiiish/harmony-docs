---
title: "PublishRtmChannelMessageReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessagereq-csharp-minigame-0000002358963792
fileName: publishrtmchannelmessagereq-csharp-minigame-0000002358963792
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏） > Model > 实时信令 > 发布与接收RTM消息"
updated: "2026-10-26 08:59:42"
---
# PublishRtmChannelMessageReq

| Class Info |
| --- |
| public class PublishRtmChannelMessageReq : [RtmMessageContent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagecontent-csharp-minigame-0000002392723705) 发布RTM频道消息请求。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| Receivers | List<String> | 频道内的指定接收玩家。 |
| MessageType | int | 消息类型。 1：文本2：二进制 |
| MessageString | string | 文本消息内容。 |
| MessageBytes | byte[] | 二进制消息内容。 |
| IsAllowCacheMsg | bool | 是否缓存历史消息。 true：缓存false：不缓存 默认为false。 |
| IsContentIdentify | bool | 是否进行内容风控审核。 true：进行内容风控审核false：不进行内容风控审核 默认为false。 |
| IsAdsIdentify | bool | 是否进行广告识别。 true：进行广告识别false：不进行广告识别 默认为false。 |
