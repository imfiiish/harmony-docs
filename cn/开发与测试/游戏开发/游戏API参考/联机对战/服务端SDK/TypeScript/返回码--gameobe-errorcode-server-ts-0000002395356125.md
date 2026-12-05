---
title: "返回码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-server-ts-0000002395356125
fileName: gameobe-errorcode-server-ts-0000002395356125
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > 服务端SDK > TypeScript"
updated: "2026-10-26 08:59:38"
---
# 返回码

| 返回码 | 值 | 说明 |
| --- | --- | --- |
| **通用** |  |  |
| COMMON_OK | 0 | 处理成功。 |
| COMMON_ERR | -1 | 联机对战服务器处理失败，请联系华为技术支持。 |
| CLIENT_COMMON_ERR | -2 | 联机对战SDK处理失败，请联系华为技术支持。 |
| COMMON_REQUEST_PARAM_ERR | 1001 | 请求参数错误，请检查接口请求参数。 |
| TOKEN_INVALID | 100105 | Token过期，需重新初始化SDK。 |
| PLAYER_NOT_IN_ROOM | 102005 | 玩家不在房间中，请先加入房间。 |
| ROOM_NOT_EXIST | 102008 | 房间不存在，请先创建房间。 |
| **LocalServerMethodRoute.init** |  |  |
| AUTHENTICATION_FAILED | 2 | 初始化请求鉴权失败，请检查Client对象中设置的相关参数是否准确。 appId和clientId的对应关系是否准确。accessToken的有效性。检查联机对战服务是否开通。如果开启了安全加固特性，检查签名信息有效性。 |
| GET_ACCESS_TOKEN_ERR | 95001 | 初始化请求获取Token失败，请检查Client对象中设置的clientId和clientSecret是否正确。 |
| **LocalServerMethodRoute.joinRoom** |  |  |
| JOIN_OR_CREATE_ROOM_FAILED | 91001 | 网络异常，请稍后重试。 |
| PLAYER_ALREADY_IN_ANOTHER_ROOM | 101106 | 玩家已在其他房间中。 |
| PLAYERS_EXCEED_ROOM_MAX | 101107 | 房间中玩家数超上限。 |
| INVALID_JOIN_ROOM | 101117 | 加入的房间无效，房间不存在，请检查房间ID是否准确。 |
| INVALID_ROOM_STATUS | 101120 | 房间在游戏状态，不允许加入，请稍后重试。 |
| ROOM_IS_LOCK | 101142 | 房间已被锁定。 |
| **GameServer.****onRoomPropertiesChangeFailed** |  |  |
| ROOM_INFO_NOT_EXIST | 101103 | 房间信息不存在，建议重新初始化。 |
| ROOM_OWNER_AND_PLAYER_MISMATCH | 101109 | 当前玩家不是房主，无权限更新房间信息。 |
| TARGET_OWNER_NOT_IN_ROOM | 101132 | 被转移的新房主不在当前房间。 |
| **GameServer.****onInstantMessageFailed** |  |  |
| PARSE_MSG_FAILED | 102009 | 解析消息失败。 |
| INVALID_MESSAGE | 102016 | 不合法的即时消息。 |
| NO_VALID_TARGET_PLAYER | 102017 | 没有已连接的目的玩家（玩家均已掉线）。 |
| INVALID_MESSAGE_LENGTH | 102018 | 消息长度不合法，请校验消息长度。 |
