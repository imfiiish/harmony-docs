---
title: "GMMEError"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gmmeerror-csharp-native-0000002359123668
fileName: gamemme-gmmeerror-csharp-native-0000002359123668
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Exception"
updated: "2026-10-26 08:59:40"
---
# GMMEError

| Class Info |
| --- |
| public class GMMEError 游戏多媒体SDK的返回码。 |

#### 返回码

| 返回码 | 值 | 描述 |
| --- | --- | --- |
| SUCCESS | 0 | 成功。 |
| INNER_ERROR | -1 | 内部系统错误。 |
| PARAM_INVALID | 1002 | 参数错误。 |
| GET_CONVERT_SYNC_LOCK_FAILED | 1003 | 内部处理错误。 |
| CONVERT_SYNC_METHOD_EXCUTE_FAILED | 1004 | 内部处理错误。 |
| AGC_AUTH_ERROR | 2001 | 内部处理错误。 |
| NET_ERROR | 9001 | 网络错误。 |
| MME_SDK_INNER_ERR | 3001 | SDK内部错误。 |
| GAME_AUDIO_ENGINE_INIT_FAIL | 3002 | 实例初始化失败。 |
| GAME_AUDIO_ENGINE_PARAM_ERROR | 3003 | 初始化游戏多媒体实例的参数错误。 |
| GET_SERVICE_PARAMS_FAILED | 3004 | 获取云侧服务参数失败。 |
| REFRESH_SERVICE_PARAMS_FAIL | 3005 | 刷新游戏多媒体实例参数失败。 |
| JOIN_ROOM_FAILED | 3006 | 加入房间失败。 |
| RTC_OPERATION_ERROR | 3007 | 实时语音功能失败。 |
| FREQUENT_OPERATION_ERROR | 3008 | 频繁操作错误。 |
| ROOM_SWITCH_FAILED | 3009 | 房间切换失败。 |
| TEAM_ROOM_NOT_SUPPORT_MUTE_ONE_PLAYER | 3010 | 小队房间不支持屏蔽单个玩家。 |
| VOICE_TO_TEXT_FEATURE_DISABLE | 3011 | 语音转文本功能未开通。 |
| VOICE_TO_TEXT_FAILED | 3012 | 语音转文本失败。 |
| WEBSOCKET_NOT_CONNECTED_ERROR | 3013 | WebSocket未连接。 |
| VOICE_NOT_RECORDED | 3014 | 音频未录入。 |
| VOICE_TO_TEXT_THIRD_INVOKE_ERROR | 3015 | 调用语音转文本三方接口错误。 |
| LOGIN_MMPS_ERROR | 3016 | 初始化游戏多媒体实例，认证鉴权处理失败。 |
| GET_AGC_TOKEN_ERROR | 3017 | 获取HarmonyOS 开发者中心token失败。 |
| NOT_SUPPORT_MUTE_YOURSELF | 3018 | 不支持屏蔽自己。 |
| NATIONAL_ROOM_NOT_SUPPORT_FORBID | 3019 | 国战房间不支持禁言。 |
| AUDIO_MSG_RECORDING_LAST_UNFINISHED | 3026 | 录制语音消息时，上次的录制尚未结束，请稍后再试。 |
| AUDIO_MSG_PLAY_LAST_UNFINISHED | 3029 | 播放当前语音消息时，上次播放的语音消息尚未播放结束，请等待上一次的播放结束再播放当前语音消息。仅Android客户端返回。 |
| AUDIO_MSG_RECORD_UNFINISHED | 3033 | 当前播放的语音消息尚未录制结束，请稍后再试。仅Android客户端返回。 |
| AUDIO_MSG_PLAY_CURRENT_UNFINISHED | 3035 | 当前播放的语音消息尚未播放结束，请稍后再试。仅Android客户端返回。 |
| REQUEST_SEND_TIMEOUT | 3036 | 请求发送超时，最长不能超过4s。 |
| GXE_AUTH_FAIL | 4001 | 网络鉴权失败。 |
| GXE_INVALID_PARAM | 4002 | 网络参数错误。 |
| RTM_DISCONNECTION | 4007 | RTM连接未建立，请检查网络状态或联系华为技术支持。 |
| MMPS_INNER_ERR | 5001 | 内部处理错误。 |
| MMPS_INVALID_PARAM | 5002 | 内部处理错误。 |
| MMPS_AUTH_FAIL | 5003 | 内部处理错误。 |
| SERVICE_NOT_ENABLE | 5004 | 游戏多媒体服务未开通。 |
| INVALID_SIGNATURE | 5005 | 非法签名。 |
| MMRMS_INNER_ERR | 6001 | 内部处理错误。 |
| MMRMS_INVALID_PARAM | 6002 | 内部处理错误。 |
| PLAYER_ALREADY_OFFLINE | 6003 | 玩家已经离线。 |
| PLAYER_IS_NOT_IN_THE_ROOM | 6004 | 玩家已经不在语音房间中。 |
| ROOM_NOT_EXIST | 6005 | 语音房间不存在。 |
| NOT_MULTI_ROOM_MODE_ONLY_IN_ONE_ROOM | 6006 | 内部处理错误。 |
| PLAYER_ENTER_ROOM_COUNT_EXCEED_LIMIT | 6007 | 玩家进入语音房间的数量超限。 |
| JOINER_COUNT_EXCEED_LIMIT | 6008 | 内部处理错误。 |
| PLAYER_ALREADY_IN_THE_ROOM | 6009 | 玩家已经在此语音房间中。 |
| PLAYER_NOT_EXIST | 6010 | 玩家未登录。 |
| JOINER_COUNT_IN_NATION_ROOM_ALREADY_MAXIMUM | 6011 | 国战房间指挥官数量超过最大值。 |
| PLAYER_COUNT_IN_NATION_ROOM_ALREADY_MAXIMUM | 6012 | 国战房间的群众数量超过最大值。 |
| NATION_ROOM_COUNT_ALREADY_MAXIMUM | 6013 | 国战房间数量超过最大值。 |
| ROOM_TYPE_NOT_MATCH | 6014 | 内部处理错误。 |
| APPLY_FILE_UPLOAD_FAILED | 6015 | 文件上传失败，请联系华为技术支持。 |
| APPLY_FILE_DOWNLOAD_FAILED | 6016 | 文件下载失败，请联系华为技术支持。 |
| HAS_JOIN_ONE_RANGE_ROOM | 6017 | 最多允许加入一个范围语音房间。 |
| RANGE_AND_NATIONAL_ONLY_ONE | 6018 | 范围语音和国战语音房间只能同时存在一个。 |
| ONLY_JOIN_ONE_TEAM_IN_RANGE | 6019 | 在已加入范围语音房间的情况下，最多允许再加入一个小队语音房间。 |
| NOT_SUPPORT | 6020 | 当前语音房间内不支持调用该方法。 |
| OVER_MAX_RANGE_ROOM_IN_APP | 6021 | 当前应用下已超过最大范围语音房间个数。 |
| SPATIAL_SOUND_NOT_INTEGRATE | 6022 | 3D音效插件未集成。 |
| OVER_MAX_PLAYERS_IN_ROOM | 6023 | 超过当前范围语音房间允许加入的最大人数。 |
| MAX_CHANNEL_COUNT_OVER_LIMIT | 6024 | 单个玩家订阅频道数量超限，最多可同时订阅50个。 |
| MAX_PLAYER_COUNT_OVER_LIMIT | 6025 | 频道内玩家数量超限，最多10000人/频道。 |
| RECEIVERS_NOT_EXIST_OR_OFFLINE | 6026 | 指定的消息接收方不在线或不存在。 |
| RE_SUBSCRIBE_CHANNEL_FAILED | 6027 | 网络掉线后自动重连成功，但自动重新订阅频道失败，请手动重新订阅。 |
| MESSAGE_CONTENT_ILLEGAL | 6029 | 消息内容非法，请检查消息内容是否违规。 |
| CHANNEL_NOT_EXIST | 6030 | 频道不存在，请检查频道ID。 |
| PLAYER_NOT_SUBSCRIBE_CHANNEL | 6031 | 玩家未订阅该频道，请前往订阅该频道。 |
| RTC_INNER_ERR | 7001 | 内部处理错误。 |
| AEM_INNER_ERR | 7003 | 内部错误，请联系华为技术支持。 |
