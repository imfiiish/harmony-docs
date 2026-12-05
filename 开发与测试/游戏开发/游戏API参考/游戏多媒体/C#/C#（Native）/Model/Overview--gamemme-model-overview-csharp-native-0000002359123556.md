---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-model-overview-csharp-native-0000002359123556
fileName: gamemme-model-overview-csharp-native-0000002359123556
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Model"
updated: "2026-10-26 08:59:40"
---
# Overview

包含游戏多媒体实例参数和房间定义。

Model类的命名空间为GMME。

#### Class Summary

| Class | Description |
| --- | --- |
| [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-csharp-native-0000002392723529) | 创建游戏多媒体实例参数。 |
| [Player](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-player-csharp-native-0000002392643673) | 房间内玩家信息。 |
| [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-room-csharp-native-0000002359123560) | 房间信息。 |
| [SelfPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-selfposition-csharp-native-0000002392723533) | 自身位置信息。 |
| [RemotePlayerPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-remoteplayerposition-csharp-native-0000002358963664) | 其他玩家位置信息。 |
| [PlayerPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-playerposition-csharp-native-0000002392643677) | 玩家在世界坐标系的坐标信息。 |
| [Axis](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-axis-csharp-native-0000002359123564) | 玩家朝向信息。 |
| [RtmConnectionStatusNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmconnectionstatusnotify-csharp-native-0000002392643689) | RTM连接状态变化回调通知。 |
| [SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/subscribertmchannelreq-csharp-native-0000002392723549) | 订阅RTM频道请求。 |
| [SubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/subscribertmchannelresult-csharp-native-0000002358963676) | 订阅RTM频道回调结果。 |
| [UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/unsubscribertmchannelreq-csharp-native-0000002392643693) | 取消订阅RTM频道请求。 |
| [UnSubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/unsubscribertmchannelresult-csharp-native-0000002359123580) | 取消订阅RTM频道回调结果。 |
| [PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessagereq-csharp-native-0000002358963680) | 发送RTM点对点消息请求。 |
| [PublishRtmPeerMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessageresult-csharp-native-0000002392643697) | 发送RTM点对点消息结果。 |
| [PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessagereq-csharp-native-0000002359123584) | 发布RTM频道消息请求。 |
| [PublishRtmChannelMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessageresult-csharp-native-0000002392723557) | 发布RTM频道消息结果。 |
| [ReceiveRtmPeerMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/receivertmpeermessagenotify-csharp-native-0000002358963684) | 接收RTM点对点消息回调通知。 |
| [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/receivertmchannelmessagenotify-csharp-native-0000002392643701) | 接收RTM频道消息回调通知。 |
| [SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-csharp-native-0000002392723561) | 设置RTM频道内玩家自定义属性请求。 |
| [SetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesresult-csharp-native-0000002358963688) | 设置RTM频道内玩家自定义属性回调结果。 |
| [GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-csharp-native-0000002392643705) | 查询RTM频道内玩家自定义属性请求。 |
| [GetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-csharp-native-0000002359123592) | 查询RTM频道内玩家自定义属性回调结果。 |
| [DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-csharp-native-0000002392723565) | 删除RTM频道内玩家自定义属性请求。 |
| [DeleteRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesres-csharp-native-0000002358963692) | 删除RTM频道内玩家自定义属性回调结果。 |
| [RtmChannelPlayerPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelplayerpropertiesnotify-csharp-native-0000002392643709) | RTM频道内玩家自定义属性变更通知。 |
| [SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-csharp-native-0000002392723569) | 设置RTM频道自定义属性请求。 |
| [SetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesresult-csharp-native-0000002358963696) | 设置RTM频道自定义属性回调结果。 |
| [GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-csharp-native-0000002392643713) | 查询RTM频道自定义属性请求。 |
| [GetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-csharp-native-0000002359123600) | 查询RTM频道自定义属性回调结果。 |
| [DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-csharp-native-0000002392723573) | 删除RTM频道自定义属性请求。 |
| [DeleteRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesresult-csharp-native-0000002358963700) | 删除RTM频道自定义属性回调结果。 |
| [RtmChannelPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelpropertiesnotify-csharp-native-0000002392643721) | RTM频道自定义属性变更通知。 |
| [GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-csharp-native-0000002392723577) | 查询RTM频道信息请求。 |
| [GetRtmChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-csharp-native-0000002358963708) | 查询RTM频道信息回调结果。 |
| [GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-csharp-native-0000002359123608) | 查询RTM已订阅频道列表信息回调结果。 |
| [GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-csharp-native-0000002358963728) | 查询RTM频道历史消息请求。 |
| [GetRtmChannelHistoryMessagesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-csharp-native-0000002392643765) | 查询RTM频道历史消息回调结果。 |
| [RtmChannelHistoryMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelhistorymessage-csharp-native-0000002359123648) | RTM频道历史消息。 |
| [RtmMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagenotify-csharp-native-0000002358963752) | RTM消息通知。 |
| [RtmMessageContent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagecontent-csharp-native-0000002392643769) | RTM消息内容。 |
| [RtmChannelMemberInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-csharp-native-0000002359123656) | RTM频道内成员信息。 |
| [VoiceParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voiceparam-csharp-native-0000002359123660) | 语音转文本所需的音频参数。 |
| [LocalAudioInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-localaudioinfo-csharp-native-0000002358963764) | 播放本地音效文件参数对象。 |
| [AudioPlayStateInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-audioplaystateinfo-csharp-native-0000002392643781) | 音频文件状态信息。 |
| [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-csharp-native-0000002392723637) | 错误结果。 |

#### Enum Value Summary

| Enum | Description |
| --- | --- |
| [HWAudioClipsStateEnum](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwaudioclipsstateenum-csharp-native-0000002359123664) | 音效文件状态枚举类。 |
