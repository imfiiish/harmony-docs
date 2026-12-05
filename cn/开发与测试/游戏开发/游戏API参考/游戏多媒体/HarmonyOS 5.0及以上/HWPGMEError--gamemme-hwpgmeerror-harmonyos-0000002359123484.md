---
title: "HWPGMEError"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484
fileName: gamemme-hwpgmeerror-harmonyos-0000002359123484
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上"
updated: "2026-10-26 08:59:35"
---
# HWPGMEError

游戏多媒体错误码定义。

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
| VOICE_TO_TEXT_FEATURE_DISABLE | 3011 | 语音转文本功能未开通，请前往HarmonyOS 开发者中心开通。 |
| VOICE_TO_TEXT_FAILED | 3012 | 语音转文本解析失败，请联系华为技术支持。 |
| WEBSOCKET_NOT_CONNECTED_ERROR | 3013 | 网络连接错误，请检查网络。 |
| LAST_VOICE_TO_TEXT_NOT_END_ERROR | 3014 | 上一次语音转文字未结束。 |
| VOICE_TO_TEXT_THIRD_INVOKE_ERROR | 3015 | 语音转文本三方接口调用错误，请联系华为技术支持。 |
| GET_AGC_TOKEN_ERROR | 3017 | 获取HarmonyOS 开发者中心Token失败。 |
| NOT_SUPPORT_MUTE_YOURSELF | 3018 | 不支持屏蔽自己。 |
| LAST_RECODING_NOT_END | 3026 | 上次录制没有停止。 |
| LAST_PLAY_AUDIO_MSG_NOT_END | 3029 | 上次语音消息播放未停止。 |
| CURRENT_PLAY_AUDIO_MSG_NOT_END | 3035 | 当前播放的还未结束。 |
| REQUEST_SEND_TIMEOUT | 3036 | 请求发送超时，最长不能超过4s。 |
| GXE_AUTH_FAIL | 4001 | 鉴权失败，请联系华为技术支持。 |
| TOKEN_INVALID | 4002 | 认证失败，请联系华为技术支持。 |
| REQUEST_TOO_FREQUENT | 4003 | 接口请求太频繁，请稍后再试。 |
| AUTH_FAILED | 4004 | 内部错误，请联系华为技术支持。 |
| RTM_CONNECT_MAX_OVER | 4005 | 内部错误，请联系华为技术支持。 |
| RMT_RESOURCE_NO_AVAILABLE | 4006 | 内部错误，请联系华为技术支持。 |
| RTM_DISCONNECTION | 4007 | RTM连接未建立，请检查网络状态或联系华为技术支持。 |
| SERVICE_NOT_ENABLE | 5004 | 服务未开通，请[开通游戏多媒体服务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-enable-0000002338511697)。 |
| AUDIO_MESSAGE_NOT_ENABLE | 5005 | 语音消息特性未启用，请[检查是否已初始化该特性](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-engine-harmonyos-0000002304472616#ZH-CN_TOPIC_0000002348453366__zh-cn_topic_0000001718417486_li1851373214)。 |
| RTM_NOT_ENABLE | 5006 | RTM特性未启用，请[检查是否已初始化该特性](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-engine-harmonyos-0000002304472616#ZH-CN_TOPIC_0000002348453366__zh-cn_topic_0000001718417486_li1851373214)。 |
| VOICE_NOT_ENABLE | 5007 | 实时语音未初始化。 |
| PLAYER_ALREADY_OFFLINE | 6003 | 玩家已离线，请检查网络。 |
| PLAYER_IS_NOT_IN_THE_ROOM | 6004 | 玩家已不在语音房间中。 |
| ROOM_NOT_EXIST | 6005 | 语音房间不存在。 |
| NOT_MULTI_ROOM_MODE_ONLY_IN_ONE_ROOM | 6006 | 非多房间模式只能创建或者加入一个房间。 |
| PLAYER_ENTER_ROOM_COUNT_EXCEED_LIMIT | 6007 | 玩家进入的语音房间数量超限，请先离开部分房间。 |
| JOINER_COUNT_EXCEED_LIMIT | 6008 | 内部错误，请联系华为技术支持。 |
| PLAYER_ALREADY_IN_THE_ROOM | 6009 | 玩家已在此语音房间中，请勿重复加入。 |
| PLAYER_NOT_EXIST | 6010 | 玩家未登录，请先完成登录。 |
| JOINER_COUNT_IN_NATION_ROOM_ALREADY_MAXIMUM | 6011 | 国战房间指挥官数量超过最大值，请切换角色。 |
| PLAYER_COUNT_IN_NATION_ROOM_ALREADY_MAXIMUM | 6012 | 国战房间的群众数量超过最大值，请切换角色。 |
| NATION_ROOM_COUNT_ALREADY_MAXIMUM | 6013 | 国战房间数量超过最大值1，请先离开已加入的国战房间，或加入其他类型房间。 |
| ROOM_TYPE_NOT_MATCH | 6014 | 要加入房间的类型与传入的房间类型不一致，请检查房间类型。 |
| APPLY_FILE_UPLOAD_FAILED | 6015 | 语音消息文件上传失败，请联系华为技术支持。 |
| APPLY_FILE_DOWNLOAD_FAILED | 6016 | 语音消息文件下载失败，请联系华为技术支持。 |
| HAS_JOIN_ONE_RANGE_ROOM | 6017 | 最多允许加入一个范围语音房间。 |
| RANGE_AND_NATIONAL_ONLY_ONE | 6018 | 范围语音和国战语音房间只能同时存在一个。 |
| ONLY_JOIN_ONE_TEAM_IN_RANGE | 6019 | 在已加入范围语音房间的情况下，最多允许再加入一个小队语音房间。 |
| THE_API_NOT_SUPPORT | 6020 | 当前语音房间内不支持调用该方法。 |
| OVER_MAX_RANGE_ROOM_IN_APP | 6021 | 当前应用下已超过最大范围语音房间个数。 |
| OVER_MAX_PLAYERS_IN_ROOM | 6023 | 超过当前范围语音房间允许加入的最大人数。 |
| MAX_CHANNEL_COUNT_OVER_LIMIT | 6024 | 单个玩家订阅频道数量超限，最多可同时订阅50个。 |
| MAX_PLAYER_COUNT_OVER_LIMIT | 6025 | 频道内玩家数量超限，最多10000人/频道。 |
| RECEIVERS_NOT_EXIST_OR_OFFLINE | 6026 | 指定的消息接收方不在线或不存在。 |
| RE_SUBSCRIBE_CHANNEL_FAILED | 6027 | 网络掉线后自动重连成功，但自动重新订阅频道失败，请手动重新订阅。 |
| MESSAGE_CONTENT_IS_INVALID | 6029 | 消息内容非法，请检查消息内容是否违规。 |
| CHANNEL_DOSE_NOT_EXIST | 6030 | 频道不存在，请检查频道ID。 |
| PLAYER_CHANNEL_UNSUBSCRIBED | 6031 | 玩家未订阅该频道，请前往[订阅该频道](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-channel-subscribe-harmonyos-0000002304504610#section1014421318306)。 |
| VOICE_CONVERSION_NOT_INTEGRATE | 6032 | 变声插件未集成。 |
| NOT_ENABLE_MIC_WHEN_EARS_BACK | 6033 | 开启耳返时未打开麦克风。 |
| FILE_NOT_EXIST | 6034 | 文件不存在，请确认语音消息文件是否上传成功或已过期。 |
| RTC_INNER_ERR | 7001 | 内部错误，请联系华为技术支持。 |
| AEM_INNER_ERR | 7003 | 内部错误，请联系华为技术支持。 |
| VOICE_CONVERSION_INNER_ERR | 7004 | 内部错误，请联系华为技术支持。 |
| NET_ERROR | 9001 | 网络出错，请检查网络。 |
