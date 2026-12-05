---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/model-overview-csharp-minigame-0000002392723645
fileName: model-overview-csharp-minigame-0000002392723645
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏） > Model"
updated: "2026-10-26 08:59:40"
---
# Overview

包含游戏多媒体实例参数和房间定义。

Model类的命名空间为GMME。

#### Class Summary

| Class | Description |
| --- | --- |
| [EngineCreateParamsForMiniGames](https://developer.huawei.com/consumer/cn/doc/doccenter-games/enginecreateparamsforminigames-csharp-minigame-0000002358963776) | 创建游戏多媒体实例参数。 |
| [RtmConnectionStatusNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmconnectionstatusnotify-csharp-minigame-0000002392723649) | RTM连接状态变化回调通知。 |
| [SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/subscribertmchannelreq-csharp-minigame-0000002392643805) | 订阅RTM频道请求。 |
| [SubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/subscribertmchannelresult-csharp-minigame-0000002359123680) | 订阅RTM频道回调结果。 |
| [UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/unsubscribertmchannelreq-csharp-minigame-0000002392723657) | 取消订阅RTM频道请求。 |
| [UnSubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/unsubscribertmchannelresult-csharp-minigame-0000002358963788) | 取消订阅RTM频道回调结果。 |
| [PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessagereq-csharp-minigame-0000002359123684) | 发送RTM点对点消息请求。 |
| [PublishRtmPeerMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessageresult-csharp-minigame-0000002392723669) | 发送RTM点对点消息结果。 |
| [PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessagereq-csharp-minigame-0000002358963792) | 发布RTM频道消息请求。 |
| [PublishRtmChannelMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessageresult-csharp-minigame-0000002392643825) | 发布RTM频道消息结果。 |
| [ReceiveRtmPeerMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/receivertmpeermessagenotify-csharp-minigame-0000002359123688) | 接收RTM点对点消息回调通知。 |
| [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/receivertmchannelmessagenotify-csharp-minigame-0000002392723673) | 接收RTM频道消息回调通知。 |
| [SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-csharp-minigame-0000002392643829) | 设置RTM频道内玩家自定义属性请求。 |
| [SetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesresult-csh-mini-0000002359123692) | 设置RTM频道内玩家自定义属性回调结果。 |
| [GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-csharp-minigame-0000002392723677) | 查询RTM频道内玩家自定义属性请求。 |
| [GetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-csh-mini-0000002358963804) | 查询RTM频道内玩家自定义属性回调结果。 |
| [DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-csh-mini-0000002392643833) | 删除RTM频道内玩家自定义属性请求。 |
| [DeleteRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesresult-csh-mini-0000002359123696) | 删除RTM频道内玩家自定义属性回调结果。 |
| [RtmChannelPlayerPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelplayerpropertiesnotify-csharp-minigame-0000002392723681) | RTM频道内玩家自定义属性变更通知。 |
| [SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-csharp-minigame-0000002392643837) | 设置RTM频道自定义属性请求。 |
| [SetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesresult-csharp-minigame-0000002359123700) | 设置RTM频道自定义属性回调结果。 |
| [GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-csharp-minigame-0000002392723689) | 查询RTM频道自定义属性请求。 |
| [GetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-csharp-minigame-0000002358963812) | 查询RTM频道自定义属性回调结果。 |
| [DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-csharp-minigame-0000002392643841) | 删除RTM频道自定义属性请求。 |
| [DeleteRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesresult-csharp-minigame-0000002359123704) | 删除RTM频道自定义属性回调结果。 |
| [RtmChannelPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelpropertiesnotify-csharp-minigame-0000002392723693) | RTM频道自定义属性变更通知。 |
| [GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-csharp-minigame-0000002392643845) | 查询RTM频道信息请求。 |
| [GetRtmChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-csharp-minigame-0000002359123712) | 查询RTM频道信息回调结果。 |
| [GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-csharp-minigame-0000002358963820) | 查询RTM已订阅频道列表信息回调结果。 |
| [GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-csharp-minigame-0000002359123716) | 查询RTM频道历史消息请求。 |
| [GetRtmChannelHistoryMessagesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-csharp-minigame-0000002392723701) | 查询RTM频道历史消息回调结果。 |
| [RtmChannelHistoryMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelhistorymessage-csharp-minigame-0000002358963824) | RTM频道历史消息。 |
| [RtmMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagenotify-csharp-minigame-0000002359123720) | RTM消息通知。 |
| [RtmMessageContent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagecontent-csharp-minigame-0000002392723705) | RTM消息内容。 |
| [RtmChannelMemberInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-csharp-minigame-0000002358963828) | RTM频道内成员信息。 |
| [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/errorresult-csharp-minigame-0000002392643857) | 错误结果。 |
