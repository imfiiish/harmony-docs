---
title: "概览"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-overview-js-0000002361675924
fileName: gameobe-overview-js-0000002361675924
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK"
updated: "2026-10-26 08:59:34"
---
# 概览

#### 核心类

| Class | Description |
| --- | --- |
| [Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044) | 联机对战客户端构造类。 |
| [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985) | 联机对战房间管理类。 |
| [Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-js-0000002361675928) | 联机对战队伍管理类。 |
| [Player](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-player-js-0000002395355889) | 联机对战玩家构造类。 |
| [RandomUtils](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-randomutils-js-0000002361516048) | 伪随机数生成器。 |
| [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 自定义错误类。 |

#### 对象定义

| Interface | Description |
| --- | --- |
| **客户端对象** |  |
| [ClientConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-clientconfig-js-0000002395195997) | 客户端参数配置类。 |
| [Signature](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-signature-js-0000002361675940) | 初始化签名参数。 |
| [CreateRoomConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-createroomconfig-js-0000002395196001) | 创建房间参数配置类。 |
| [GetAvailableRoomsConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-getavailableroomsconfig-js-0000002361675944) | 获取可加入房间列表参数。 |
| [AvailableRoomsInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-availableroomsinfo-js-0000002395355901) | 可匹配房间列表信息。 |
| [CreateGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupconfig-js-0000002395196005) | 创建队伍方法参数。 |
| [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905) | 玩家信息配置。 |
| [MatchRoomConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchroomconfig-js-0000002395196009) | 房间匹配参数配置类。 |
| [MatchGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchgroupconfig-js-0000002361675952) | 组队匹配参数。 |
| [MatchPlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayerconfig-js-0000002395355909) | 在线匹配参数。 |
| [MatchPlayerInfoParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayerinfoparam-js-0000002361516072) | 包含匹配规则的玩家信息。 |
| [MatchTeamInfoParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchteaminfoparam-js-0000002395196013) | 包含匹配规则的队伍信息。 |
| [PlatformType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-platformtype-js-0000002395355897) | 平台类型。 |
| **房间对象** |  |
| [RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-js-0000002395355913) | 房间信息。 |
| [RouterInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-routerinfo-js-0000002361516076) | 路由信息。 |
| [UpdateRoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroominfo-js-0000002395196017) | 可更新的房间信息。 |
| [SendToClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoclientinfo-js-0000002361675960) | 发送房间内消息参数。 |
| [RecvFromClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromclientinfo-js-0000002395355917) | 房间消息广播回调参数。 |
| **队伍对象** |  |
| [GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-js-0000002395196021) | 队伍信息。 |
| [UpdateGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updategroupconfig-js-0000002361675964) | 更新队伍信息参数。 |
| **玩家对象** |  |
| [PlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerinfo-js-0000002361516084) | 玩家信息。 |
| **帧数据对象** |  |
| [ServerEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverevent-0000002361675976) | 服务端事件。 |
| [RecvFrameMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverframemessage-0000002395355933) | 服务端推送消息。 |
| [FrameInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameinfo-0000002361516096) | 帧数据信息。 |
| [FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-0000002395196037) | 帧数据玩家信息。 |
| [FrameExtInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameextinfo-0000002361675988) | 附加信息。 |
| [UpdateCustomStatusResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updatecustomstatusresponse-0000002395355925) | 更新玩家状态响应信息。 |
| [UpdateCustomPropertiesResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updatecustompropertiesresponse-0000002361516088) | 更新玩家属性响应信息。 |

#### 返回码

| Enum | Description |
| --- | --- |
| [ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108) | 返回码。 |
