---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-overview-harmonyos-0000002358963472
fileName: gamemme-overview-harmonyos-0000002358963472
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上"
updated: "2026-10-26 08:59:34"
---
# Overview

#### Class Summary

| Class Name | Description |
| --- | --- |
| [GameMediaEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-harmonyos-0000002392643485) | 游戏多媒体对象。 |
| [GameVoiceEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamevoiceengine-harmonyos-0000002359123376) | 游戏多媒体实时语音类。 |
| [GameSpatialSoundEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamespatialsoundengine-harmonyos-0000002392723349) | 游戏多媒体3D音效类。 |
| [GameVoiceConversionEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamevoiceconversionengine-harmonyos-0000002358963480) | 游戏多媒体语音变声类。 |
| [GameRtmEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamertmengine-harmonyos-0000002392643489) | 游戏多媒体实时信令类。 |
| [GameAudioEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gameaudioengine-harmonyos-0000002359123380) | 游戏多媒体语音消息类。 |

#### Interface Summary

| Interface Name | Description |
| --- | --- |
| [EventHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventhandler-harmonyos-0000002392723353) | 游戏多媒体回调。 |
| [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-harmonyos-0000002392643493) | 多媒体对象创建参数。 |
| [Player](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-player-harmonyos-0000002358963492) | 房间内玩家信息。 |
| [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-room-harmonyos-0000002392723361) | 房间信息。 |
| [VolumeInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-volumeinfo-harmonyos-0000002359123404) | 音量信息。 |
| [SelfPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-selfposition-harmonyos-0000002392723365) | 自身位置信息。 |
| [RemotePlayerPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-remoteplayerposition-harmonyos-0000002358963504) | 其他玩家位置信息。 |
| [PlayerPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-playerposition-harmonyos-0000002392643509) | 玩家在世界坐标系的坐标信息。 |
| [PlayerAxis](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-playeraxis-harmonyos-0000002359123408) | 玩家朝向信息。 |
| [RtmConnectionChangedNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-rtmconnectionchangednotify-harmonyos-0000002392723377) | RTM连接状态变化回调结果对象。 |
| [SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelreq-harmonyos-0000002392643517) | 订阅RTM频道请求对象。 |
| [SubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelresult-harmonyos-0000002359123416) | 订阅RTM频道回调结果对象。 |
| [UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelreq-harmonyos-0000002392723381) | 取消订阅RTM频道请求对象。 |
| [UnSubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelresult-harmonyos-0000002358963516) | 取消订阅RTM频道回调结果对象。 |
| [PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessagereq-harmonyos-0000002359123424) | 发送RTM点对点消息请求对象。 |
| [PublishRtmPeerMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessageresult-harmonyos-0000002392723385) | 发送RTM点对点消息回调结果对象。 |
| [PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessagereq-harmonyos-0000002358963520) | 发布RTM频道消息请求对象。 |
| [PublishRtmChannelMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessageresult-harmonyos-0000002392643525) | 发布RTM频道消息回调结果对象。 |
| [ReceiveRtmPeerMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmpeermessagenotify-harmonyos-0000002359123428) | 接收RTM点对点消息回调对象。 |
| [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmchannelmessagenotify-harmonyos-0000002392723397) | 接收RTM频道消息回调对象。 |
| [SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-harmonyos-0000002392643533) | 设置RTM频道内玩家自定义属性请求对象。 |
| [SetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesresult-harmonyos-0000002359123436) | 设置RTM频道内玩家自定义属性回调结果。 |
| [GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-harmonyos-0000002392723405) | 查询RTM频道内玩家自定义属性请求对象。 |
| [GetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-harmonyos-0000002358963544) | 查询RTM频道内玩家自定义属性回调结果。 |
| [DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-harmonyos-0000002392643541) | 删除RTM频道内玩家自定义属性请求对象。 |
| [DeleteRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesresult-harmonyos-0000002359123448) | 删除RTM频道内玩家自定义属性回调结果。 |
| [RtmChannelPlayerPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelplayerpropertiesnotify-harmonyos-0000002392723417) | RTM频道内玩家自定义属性变更通知。 |
| [SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-harmonyos-0000002392643549) | 设置RTM频道自定义属性请求对象。 |
| [SetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesresult-harmonyos-0000002359123452) | 设置RTM频道自定义属性回调结果。 |
| [GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-harmonyos-0000002392723425) | 查询RTM频道自定义属性请求对象。 |
| [GetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-harmonyos-0000002358963556) | 查询RTM频道自定义属性回调结果。 |
| [DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-harmonyos-0000002392643557) | 删除RTM频道自定义属性请求对象。 |
| [DeleteRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesresult-harmonyos-0000002359123456) | 删除RTM频道自定义属性回调结果。 |
| [RtmChannelPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelpropertiesnotify-harmonyos-0000002392723433) | RTM频道自定义属性变更通知。 |
| [GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-harmonyos-0000002392643561) | 查询RTM频道信息请求对象。 |
| [GetRtmChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-harmonyos-0000002359123460) | 查询RTM频道信息回调结果。 |
| [GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-harmonyos-0000002358963568) | 查询已订阅RTM频道列表信息回调结果。 |
| [GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-harmonyos-0000002359123464) | 查询RTM频道历史消息请求对象。 |
| [GetRtmChannelHistoryMessagesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-harmonyos-0000002392723441) | 查询RTM频道历史消息回调结果。 |
| [RtmChannelHistoryMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelhistorymessage-harmonyos-0000002358963572) | RTM频道历史信息。 |
| [RtmMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagenotify-harmonyos-0000002359123468) | RTM消息通知。 |
| [RtmMessageContent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagecontent-harmonyos-0000002392723445) | RTM消息内容。 |
| [RtmChannelMemberInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-harmonyos-0000002358963576) | RTM频道内成员信息。 |
| [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/errorresult-harmonyos-0000002392643577) | 返回码对象。 |
| [AudioMsgFileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-audiomsgfileinfo-harmonyos-0000002392723453) | 语音消息文件时长和大小信息。 |
| [LocalAudioInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-audiomsgfileinfo-harmonyos-0000002392643581) | 本地音效文件信息。 |
| [LocalAudioClipStateInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-localaudioclipstateinfo-harmonyos-0000002359123476) | 本地音效文件状态信息。 |
| [VoiceParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/voiceparam-harmonyos-0000002392643585) | 语音转文本所需的音频参数。 |

#### Enum Value Summary

| Enum Name | Description |
| --- | --- |
| [LogLevel](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-loglevel-harmonyos-0000002359123384) | 日志级别。 |
| [ConnectionStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-connectionstatus-harmonyos-0000002359123412) | RTM连接状态。 |
| [PlayerRole](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-playerrole-harmonyos-0000002392643497) | 国战房间的玩家角色。 |
| [PlayerForbiddenStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-playerforbiddenstatus-harmonyos-0000002359123392) | 玩家被禁言状态。 |
| [RoomType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-roomtype-harmonyos-0000002358963496) | 房间类型。 |
| [RoomStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-roomstatus-harmonyos-0000002392643505) | 房间状态。 |
| [VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369) | 变声类型。 |
| [HWAudioClipStateEnum](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-localaudioinfo-harmonyos-0000002392723457) | 音效文件播放状态枚举。 |

#### Exception Summary

| Exception | Description |
| --- | --- |
| [HWPGMEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484) | 游戏多媒体错误码。 |
