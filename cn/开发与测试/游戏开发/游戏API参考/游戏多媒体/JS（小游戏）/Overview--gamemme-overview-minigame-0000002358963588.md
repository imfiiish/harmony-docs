---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-overview-minigame-0000002358963588
fileName: gamemme-overview-minigame-0000002358963588
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏）"
updated: "2026-10-26 08:59:34"
---
# Overview

#### Class Summary

| Class | Description |
| --- | --- |
| [GameMediaEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-minigame-0000002392643589) | 游戏多媒体对象。 |

#### Interface Summary

| Interface | Description |
| --- | --- |
| [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-minigame-0000002359123496) | 多媒体对象创建参数。 |
| [RtmConnectionChangedNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-rtmconnectionchangednotify-minigame-0000002358963604) | RTM连接状态变化回调结果对象。 |
| [SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelreq-minigame-0000002359123504) | 订阅RTM频道请求对象。 |
| [SubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelresult-minigame-0000002392723473) | 订阅RTM频道回调结果对象。 |
| [UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelreq-minigame-0000002358963608) | 取消订阅RTM频道请求对象。 |
| [UnSubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelresult-minigame-0000002392643609) | 取消订阅RTM频道回调结果对象。 |
| [PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessagereq-minigame-0000002392723477) | 发送RTM点对点消息请求对象。 |
| [PublishRtmPeerMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessageresult-minigame-0000002358963612) | 发送RTM点对点消息回调结果对象。 |
| [PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessagereq-minigame-0000002392643613) | 发布RTM频道消息请求对象。 |
| [PublishRtmChannelMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessageresult-minigame-0000002359123512) | 发布RTM频道消息回调结果对象。 |
| [ReceiveRtmPeerMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmpeermessagenotify-minigame-0000002392723481) | 接收RTM点对点消息回调对象。 |
| [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmchannelmessagenotify-minigame-0000002358963616) | 接收RTM频道消息回调对象。 |
| [SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-minigame-0000002359123516) | 设置RTM频道内玩家自定义属性请求对象。 |
| [SetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesresult-minigame-0000002392723489) | 设置RTM频道内玩家自定义属性回调结果。 |
| [GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-minigame-0000002358963620) | 查询RTM频道内玩家自定义属性请求对象。 |
| [GetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-minigame-0000002392643621) | 查询RTM频道内玩家自定义属性回调结果。 |
| [DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-minigame-0000002359123520) | 删除RTM频道内玩家自定义属性请求对象。 |
| [DeleteRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesresult-minigame-0000002392723493) | 删除RTM频道内玩家自定义属性回调结果。 |
| [RtmChannelPlayerPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelplayerpropertiesnotify-minigame-0000002358963624) | RTM频道内玩家自定义属性变更通知。 |
| [SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-minigame-0000002359123524) | 设置RTM频道自定义属性请求对象。 |
| [SetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesresult-minigame-0000002392723497) | 设置RTM频道自定义属性回调结果。 |
| [GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-minigame-0000002358963628) | 查询RTM频道自定义属性请求对象。 |
| [GetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-minigame-0000002392643633) | 查询RTM频道自定义属性回调结果。 |
| [DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-minigame-0000002359123528) | 删除RTM频道自定义属性请求对象。 |
| [DeleteRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesresult-minigame-0000002392723501) | 删除RTM频道自定义属性回调结果。 |
| [RtmChannelPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelpropertiesnotify-minigame-0000002358963632) | RTM频道自定义属性变更通知。 |
| [GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-minigame-0000002359123536) | 查询RTM频道信息请求对象。 |
| [GetRtmChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-minigame-0000002392723505) | 查询RTM频道信息回调结果。 |
| [GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-minigame-0000002392643649) | 查询已订阅RTM频道列表信息回调结果。 |
| [GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-minigame-0000002392723509) | 查询RTM频道历史消息请求对象。 |
| [GetRtmChannelHistoryMessagesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-minigame-0000002358963640) | 查询RTM频道历史消息回调结果。 |
| [RtmChannelHistoryMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelhistorymessage-minigame-0000002392643653) | RTM频道历史信息。 |
| [RtmMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagenotify-minigame-0000002392723513) | RTM消息通知。 |
| [RtmMessageContent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagecontent-minigame-0000002358963648) | RTM消息内容。 |
| [RtmChannelMemberInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-minigame-0000002392643657) | RTM频道内成员信息。 |
| [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652) | 返回码对象。 |

#### Enum Value Summary

| Enum | Description |
| --- | --- |
| [EventName](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventname-minigame-0000002392723465) | 回调事件名。 |
