---
title: "ErrorResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652
fileName: gamemme-errorresult-minigame-0000002358963652
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏）"
updated: "2026-10-26 08:59:35"
---
# ErrorResult

| Interface Info |
| --- |
| export interface ErrorResult 返回码对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| code | number | [返回码](#section7001115218)。 |
| msg | string | 返回信息。 |

#### 返回码

| 返回码 | 值 | 描述 |
| --- | --- | --- |
| SUCCESS | 0 | 成功。 |
| INNER_ERR | -1 | 内部错误，请联系华为技术支持。 |
| PARAM_INVALID | 1002 | 参数错误。 |
| ENGINE_RUNTIME_NOT_SUPPORT | 3001 | 不支持的游戏引擎。 |
| ENGINE_RUNTIME_VERSION_NOT_SUPPORT | 3002 | 引擎版本不支持。 |
| READ_LOCAL_FILE_FAILED | 3003 | 读取本地文件失败。 |
| PLAY_AUDIO_FAILED | 3004 | 播放失败。 |
| RECORD_AUDIO_MSG_FAILED | 3005 | 录制失败。 |
| VOICE_TO_TEXT_FEATURE_DISABLE | 3011 | 语音转文字未开通。 |
| VOICE_TO_TEXT_THIRD_INVOKE_ERROR | 3015 | 语音转文字第三方错误。 |
| GET_AGC_TOKEN_ERROR | 3017 | 获取HarmonyOS 开发者中心Token失败。 |
| LAST_RECODING_NOT_END | 3026 | 上次录制没有停止。 |
| LAST_PLAY_AUDIO_MSG_NOT_END | 3029 | 上次语音消息播放未停止。 |
| CURRENT_PLAY_AUDIO_MSG_NOT_END | 3035 | 当前播放的还未结束。 |
| REQUEST_SEND_TIMEOUT | 3036 | 请求发送超时，最长不能超过4s。 |
| VOICE_TO_TEXT_AUTH_FAIL | 3040 | MLKit鉴权失败，请联系华为技术支持。 |
| GXE_AUTH_FAIL | 4001 | 鉴权失败，请联系华为技术支持。 |
| TOKEN_INVALID | 4002 | 认证失败，请联系华为技术支持。 |
| REQUEST_TOO_FREQUENT | 4003 | 接口请求太频繁，请稍后再试。 |
| AUTH_FAILED | 4004 | 内部错误，请联系华为技术支持。 |
| RTM_CONNECT_MAX_OVER | 4005 | 内部错误，请联系华为技术支持。 |
| RMT_RESOURCE_NO_AVAILABLE | 4006 | 内部错误，请联系华为技术支持。 |
| RTM_DISCONNECTION | 4007 | RTM连接未建立，请检查网络状态或联系华为技术支持。 |
| SERVICE_NOT_ENABLE | 5004 | 服务未开通，请[开通游戏多媒体服务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-enable-0000002338511697)。 |
| AUDIO_MESSAGE_NOT_ENABLE | 5005 | 语音消息特性未启用，请[检查是否已启用](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-minigame-0000002359123496#ZH-CN_TOPIC_0000002359123496__p1481651315118)。 |
| RTM_NOT_ENABLE | 5006 | RTM特性未启用，请[检查是否已启用](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-minigame-0000002359123496#ZH-CN_TOPIC_0000002359123496__p19651185115114)。 |
| APPLY_FILE_UPLOAD_FAILED | 6015 | 语音消息文件上传失败，请联系华为技术支持。 |
| MAX_CHANNEL_COUNT_OVER_LIMIT | 6024 | 单个玩家订阅频道数量超限，最多可同时订阅50个。 |
| MAX_PLAYER_COUNT_OVER_LIMIT | 6025 | 频道内玩家数量超限，最多10000人/频道。 |
| RECEIVERS_NOT_EXIST_OR_OFFLINE | 6026 | 指定的消息接收方不在线或不存在。 |
| RE_SUBSCRIBE_CHANNEL_FAILED | 6027 | 网络掉线后自动重连成功，但自动重新订阅频道失败，请手动重新订阅。 |
| MESSAGE_CONTENT_IS_INVALID | 6029 | 消息内容非法，请检查消息内容是否违规。 |
| CHANNEL_DOSE_NOT_EXIST | 6030 | 频道不存在，请检查频道ID。 |
| PLAYER_CHANNEL_UNSUBSCRIBED | 6031 | 玩家未订阅该频道，请前往[订阅该频道](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-channel-subscribe-minigame-0000002359706994#section1014421318306)。 |
| NET_ERROR | 9001 | 网络出错，请检查网络。 |
