---
title: "近场联机"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-game-nearby-playing-0000002399676821
fileName: games-api-quickgame-runtime-game-nearby-playing-0000002399676821
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏 > 开放能力"
updated: "2026-10-26 08:59:40"
---
# 近场联机

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [qg.createGameNearbyPlayingManager()](#section20934131615911) | 获取近场联机对象，最多同时创建一个对象。 |
| [GameNearbyPlayingManager.init(Object object)](#section19206171192917) | 初始化近场联机环境。 |
| [GameNearbyPlayingManager.destroy()](#section5388105112614) | 销毁近场联机环境。 |
| [GameNearbyPlayingManager.createRoom(Object object)](#section842225710263) | 创建房间。 |
| [GameNearbyPlayingManager.joinRoom(Object object)](#section1914845912614) | 加入房间。 |
| [GameNearbyPlayingManager.leaveRoom(Object object)](#section1734101272711) | 离开房间。 |
| [GameNearbyPlayingManager.getRoom(Object object)](#section9565113102719) | 获取房间信息。 |
| [GameNearbyPlayingManager.updateRoom(Object object)](#section656741532716) | 更新房间信息。 |
| [GameNearbyPlayingManager.updatePlayer(Object object)](#section128310165279) | 更新玩家信息。 |
| [GameNearbyPlayingManager.sendToMaster(Object object)](#section13951917152713) | 玩家发送消息给房主。 |
| [GameNearbyPlayingManager.sendToPlayer(Object object)](#section652010191272) | 房主发送消息给房间内其他玩家。 |
| [GameNearbyPlayingManager.onInit(function callback)](#section18152172114274) | 监听初始化近场联机实例事件。 |
| [GameNearbyPlayingManager.offInit()](#section0384722132714) | 移除监听初始化近场联机实例事件。 |
| [GameNearbyPlayingManager.onDestroy(function callback)](#section1937323172711) | 监听销毁近场联机实例事件。 |
| [GameNearbyPlayingManager.offDestroy()](#section12341925172718) | 移除销毁近场联机实例事件。 |
| [GameNearbyPlayingManager.onCreateRoom(function callback)](#section151139225458) | 监听创建房间事件。 |
| [GameNearbyPlayingManager.offCreateRoom()](#section71151022134518) | 移除监听创建房间事件。 |
| [GameNearbyPlayingManager.onGetRoom(function callback)](#section08116245452) | 监听查询房间详情结果事件。 |
| [GameNearbyPlayingManager.offGetRoom()](#section188212417453) | 移除监听查询房间详情事件。 |
| [GameNearbyPlayingManager.onJoinRoom(function callback)](#section01072027194520) | 监听加入房间事件。 |
| [GameNearbyPlayingManager.offJoinRoom()](#section5108142754512) | 移除监听加入房间事件。 |
| [GameNearbyPlayingManager.onLeaveRoom(function callback)](#section610915296459) | 监听离开房间事件。 |
| [GameNearbyPlayingManager.offLeaveRoom()](#section81113292457) | 移除监听离开房间事件。 |
| [GameNearbyPlayingManager.onSendToMaster(function callback)](#section1638093015459) | 监听玩家发送消息给房主事件（sendToMaster自身收到回调）。 |
| [GameNearbyPlayingManager.offSendToMaster()](#section9382430204517) | 移除监听玩家发送消息给房主事件。 |
| [GameNearbyPlayingManager.onSendToPlayer(function callback)](#section1459311314455) | 监听房主发送消息给其他玩家事件（sendToPlayer自身收到回调）。 |
| [GameNearbyPlayingManager.offSendToPlayer()](#section1459513312452) | 移除监听房主发送消息给其他玩家事件。 |
| [GameNearbyPlayingManager.onUpdatePlayer(function callback)](#section482613264513) | 监听玩家状态更新事件（自身状态更新时收到）。 |
| [GameNearbyPlayingManager.offUpdatePlayer()](#section13828203224515) | 移除监听玩家状态更新事件。 |
| [GameNearbyPlayingManager.onUpdateRoom(function callback)](#section11051134194515) | 监听更新房间状态结果回调。 |
| [GameNearbyPlayingManager.offUpdateRoom()](#section14107834144517) | 移除更新房间状态结果回调。 |
| [GameNearbyPlayingManager.onError(function callback)](#section114881535164515) | 监听异常事件。 |
| [GameNearbyPlayingManager.offError()](#section134901735164510) | 移除监听异常事件。 |
| [GameNearbyPlayingManager.onNearbyRoomNotify(function callback)](#section1999783617455) | 监听可加入的房间列表通知事件。 |
| [GameNearbyPlayingManager.offNearbyRoomNotify()](#section10153714458) | 移除监听可加入的房间列表通知事件。 |
| [GameNearbyPlayingManager.onJoinRoomNotify(function callback)](#section1197611416911) | 监听加入房间通知。 |
| [GameNearbyPlayingManager.offJoinRoomNotify()](#section159798414917) | 移除监听加入房间通知。 |
| [GameNearbyPlayingManager.onLeaveRoomNotify(function callback)](#section1947119610913) | 监听离开房间通知。 |
| [GameNearbyPlayingManager.offLeaveRoomNotify()](#section44731563919) | 移除监听离开房间通知。 |
| [GameNearbyPlayingManager.onDismissRoomNotify(function callback)](#section19132986916) | 监听房间解散通知。 |
| [GameNearbyPlayingManager.offDismissRoomNotify()](#section61341384912) | 移除监听房间解散通知。 |
| [GameNearbyPlayingManager.onUpdatePlayerNotify(function callback)](#section940539397) | 监听房间内玩家状态更新通知。 |
| [GameNearbyPlayingManager.offUpdatePlayerNotify()](#section54084911917) | 移除监听房间内玩家状态更新事件。 |
| [GameNearbyPlayingManager.onUpdateRoomNotify(function callback)](#section19508102093) | 监听更新房间状态通知。 |
| [GameNearbyPlayingManager.offUpdateRoomNotify()](#section13953131012912) | 移除监听更新房间状态通知。 |
| [GameNearbyPlayingManager.onReceiveFromPlayer(function callback)](#section965013202017) | 监听接收其他玩家消息事件（房主调用此接口，接收其他玩家消息）。 |
| [GameNearbyPlayingManager.offReceiveFromPlayer()](#section665453142014) | 移除房主接收消息事件监听。 |
| [GameNearbyPlayingManager.onReceiveFromMaster(function callback)](#section1121026152015) | 监听玩家收到房主发送信息事件。 |
| [GameNearbyPlayingManager.offReceiveFromMaster()](#section121386192010) | 移除监听玩家收到房主发送信息事件。 |
| [GameNearbyPlayingManager.onConnectionChanged(function callback)](#section167403732019) | 监听连接状态变化事件。 |
| [GameNearbyPlayingManager.offConnectionChanged()](#section57447722017) | 移除监听连接状态变化事件。 |

#### qg.createGameNearbyPlayingManager()

- 描述
  获取近场联机对象，最多同时创建一个对象。
- 返回值
  近场联机对象。
- 示例代码
  ```
  this.gameNearbyPlayingManager = qg.createGameNearbyPlayingManager({
    success: function (res) {},
    fail: function (res) {
      that.showLog("nearby: create nearby failed, res = " + JSON.stringify(res));
    },
    complete: function (res) {
      that.showLog("nearby: create nearby complete, res = " + res);
    },
  });
  ```

#### GameNearbyPlayingManager.init(Object object)

- 描述
  初始化近场联机环境。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | openId | string | M | 玩家身份标识。 |

- 示例代码
  ```
  let openId = this.generateUUID();
  try {
    this.gameNearbyPlayingManager.init({
      openId: openId,
    });
  } catch (error) {
    this.showLog("init 异常" + JSON.stringify(error));
  }
  ```

#### GameNearbyPlayingManager.destroy()

- 描述
  销毁近场联机环境。

- 示例代码
  ```
  this.gameNearbyPlayingManager.destroy();
  ```

#### GameNearbyPlayingManager.createRoom(Object object)

- 描述
  创建房间。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | roomName | string | M | 房间名称，最大长度为12个字符，只允许数字、字母、下划线和中文字符。 |
  | minPlayerNum | number | M | 最小支持人数，取值[1,6]。 |
  | maxPlayerNum | number | M | 最大支持人数，取值[1,6]。 |
  | roomType | number | O | 房间类型，取值说明如下： 1：公开。2：私有。 默认值为“1”。 |
  | customProperties | string | O | 房间自定义属性，最大长度300个字符。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.createRoom({
    roomName: roomName,
    minPlayerNum: 1,
    maxPlayerNum: 4,
    roomType: 1,
    customProperties: "custom room properties",
  });
  ```

#### GameNearbyPlayingManager.joinRoom(Object object)

- 描述
  加入房间。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | roomId | string | M | 房间ID，只允许数字、字母、下划线。最小长度为1，最大长度为5。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.joinRoom({
    roomId: this.roomId.string,
  });
  ```

#### GameNearbyPlayingManager.leaveRoom(Object object)

- 描述
  离开房间。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | roomId | string | M | 房间ID，只允许数字、字母、下划线。最小长度为1，最大长度为5。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.leaveRoom({
    roomId: this.roomId.string,
  });
  ```

#### GameNearbyPlayingManager.getRoom(Object object)

- 描述
  查询房间信息。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | roomId | string | M | 房间ID，只允许数字、字母、下划线。最小长度为1，最大长度为5。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.getRoom({
    roomId: this.roomId.string,
  });
  ```

#### GameNearbyPlayingManager.updateRoom(Object object)

- 描述
  更新房间信息。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | action | number | M | 房间操作，取值说明如下： 1：开始游戏。2：结束游戏。 |

- 示例代码
  ```
  if (this.action == 1) {
    this.action = 2;
  } else {
    this.action = 1;
  }
  this.gameNearbyPlayingManager.updateRoom({
    action: this.action,
  });
  ```

#### GameNearbyPlayingManager.updatePlayer(Object object)

- 描述
  更新玩家信息。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | action | number | M | 玩家操作，取值说明如下： 1：准备。2：取消准备。 |

- 示例代码
  ```
  if (this.action == 1) {
    this.action = 2;
  } else {
    this.action = 1;
  }
  this.gameNearbyPlayingManager.updatePlayer({
    action: this.action,
  });
  ```

#### GameNearbyPlayingManager.sendToMaster(Object object)

- 描述
  玩家发送消息给房主。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | message | string | M | 消息内容，最大长度为3000个字符。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.sendToMaster({
    message: "text",
  });
  ```

#### GameNearbyPlayingManager.sendToPlayer(Object object)

- 描述
  房主发送消息给房间内其他玩家。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | message | string | M | 消息内容，最大长度为3000个字符。 |
  | openIds | array[string] | O | 接收消息的玩家ID集合，最大为6个，不填则广播给房间内所有玩家。 |

- 示例代码
  ```
  let openIds = ["1"];
  this.gameNearbyPlayingManager.sendToPlayer({
    message: this.sendText.string,
    openIds: openIds,
  });
  ```

#### GameNearbyPlayingManager.onInit(function callback)

- 描述
  监听近场联机实例初始化完成事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 近场联机实例初始化完成事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onInit((res) => {
    that.showLog("nearby: onInit, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offInit()

- 描述
  移除监听初始化近场联机实例事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offInit();
  ```

#### GameNearbyPlayingManager.onDestroy(function callback)

- 描述
  监听销毁近场联机实例结果事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 近场联机实例销毁事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onDestroy((res) => {
    that.showLog("nearby: onDestroy, res = " + JSON.stringify(res));
    that.nearbyEngine = null;
  });
  ```

#### GameNearbyPlayingManager.offDestroy()

- 描述
  移除销毁近场联机实例事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offDestroy();
  ```

#### GameNearbyPlayingManager.onCreateRoom(function callback)

- 描述
  监听创建房间事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 创建房间事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间唯一标识。 |
    | roomName | string | 房间名称。 |
    | minPlayerNum | int | 最小支持人数。 |
    | maxPlayerNum | int | 最大支持人数。 |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onCreateRoom((res) => {
    that.showLog("nearby: onCreateRoom, res = " + JSON.stringify(res));
    that.roomId.string = res.roomId;
  });
  ```

#### GameNearbyPlayingManager.offCreateRoom()

- 描述
  移除监听创建房间事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offCreateRoom();
  ```

#### GameNearbyPlayingManager.onGetRoom(function callback)

- 描述
  监听查询房间详情结果事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 查询房间详情结果事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | room | Object | 房间信息。 |
    - room参数
      | 参数 | 类型 | 说明 |
      | --- | --- | --- |
      | roomId | string | 房间ID。 |
      | roomName | string | 房间名称。 |
      | minPlayerNum | number | 最小支持人数，取值[1,6]。 |
      | maxPlayerNum | number | 最大支持人数，取值[1,6]。 |
      | roomType | number | 房间类型，取值说明如下： 1：公开。2：私有。 |
      | ownerId | string | 房主ID。 |
      | status | number | 房间状态，取值说明如下： 1：空闲。2：游戏中。 |
      | customProperties | string | 自定义房间属性（JSON）。 |
      | players | array | 房间内玩家。 |
      - player参数
        | 参数 | 类型 | 说明 |
        | --- | --- | --- |
        | openId | string | 玩家唯一标识。 |
        | roomId | string | 房间ID。 |
        | status | number | 玩家状态，取值说明如下： 1：未准备。2：准备中。3：游戏中。 |
        | customProperties | string | 自定义玩家属性（JSON）。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onGetRoom((res) => {
    that.showLog("nearby: onGetRoom, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offGetRoom()

- 描述
  移除监听查询房间详情事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offGetRoom();
  ```

#### GameNearbyPlayingManager.onJoinRoom(function callback)

- 描述
  监听加入房间结果事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 加入房间结果事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onJoinRoom((res) => {
    that.showLog("nearby: onJoinRoom, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offJoinRoom()

- 描述
  移除监听加入房间结果事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offJoinRoom();
  ```

#### GameNearbyPlayingManager.onLeaveRoom(function callback)

- 描述
  监听离开房间结果事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 离开房间事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onLeaveRoom((res) => {
    that.showLog("nearby: onLeaveRoom, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offLeaveRoom()

- 描述
  移除监听离开房间结果事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offLeaveRoom();
  ```

#### GameNearbyPlayingManager.onSendToMaster(function callback)

- 描述
  监听玩家发送消息给房主事件（sendToMaster自身收到回调）。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 发送消息给房主事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onSendToMaster((res) => {
    that.showLog("nearby: onSendToMaster, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offSendToMaster()

- 描述
  移除监听玩家发送消息给房主事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offSendToMaster();
  ```

#### GameNearbyPlayingManager.onSendToPlayer(function callback)

- 描述
  监听房主发送消息给其他玩家事件（sendToPlayer自身收到回调）。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 房主发送消息给其他玩家事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onSendToPlayer((res) => {
    that.showLog("nearby: onSendToPlayer, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offSendToPlayer()

- 描述
  移除监听房主发送消息给其他玩家事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offSendToPlayer();
  ```

#### GameNearbyPlayingManager.onUpdatePlayer(function callback)

- 描述
  监听更新玩家状态结果（自身状态更新时收到）事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 更新玩家信息结果回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onUpdatePlayer((res) => {
    that.showLog("nearby: onUpdatePlayer, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offUpdatePlayer()

- 描述
  移除监听玩家状态更新事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offUpdatePlayer();
  ```

#### GameNearbyPlayingManager.onUpdateRoom(function callback)

- 描述
  监听更新房间状态结果事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 更新房间状态结果回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onUpdateRoom((res) => {
    that.showLog("nearby test: onUpdateRoom, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offUpdateRoom()

- 描述
  移除监听更新房间状态结果事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offUpdateRoom();
  ```

#### GameNearbyPlayingManager.onError(function callback)

- 描述
  监听异常事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 异常事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | code | number | [结果码](#section17901418280)。 |
    | reason | string | 结果原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onError((res) => {
    that.showLog("nearby test: onError, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offError()

- 描述
  移除异常事件监听。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offError();
  ```

#### GameNearbyPlayingManager.onNearbyRoomNotify(function callback)

- 描述
  监听可加入的房间列表通知。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 可加入的房间列表通知回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | nearbyRooms | array | 可加入的房间列表。 |
    - NearbyRoom参数
      | 参数 | 类型 | 说明 |
      | --- | --- | --- |
      | roomId | string | 房间唯一标识。 |
      | roomName | string | 房间名称。 |
      | minPlayerNum | number | 最小支持人数，取值[1,6]。 |
      | maxPlayerNum | number | 最大支持人数，取值[1,6]。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onNearbyRoomNotify((res) => {
    that.showLog("nearby test: onNearbyRoomNotify, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offNearbyRoomNotify()

- 描述
  移除监听可加入的房间列表通知。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offNearbyRoomNotify();
  ```

#### GameNearbyPlayingManager.onJoinRoomNotify(function callback)

- 描述
  监听加入房间通知。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 加入房间通知回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | openId | string | 玩家身份标识。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onJoinRoomNotify((res) => {
    that.showLog("nearby test: onJoinRoomNotify, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offJoinRoomNotify()

- 描述
  移除监听加入房间通知。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offJoinRoomNotify();
  ```

#### GameNearbyPlayingManager.onLeaveRoomNotify(function callback)

- 描述
  监听离开房间通知。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 离开房间通知回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | leaveType | number | 离开类型，取值说明如下： 1：主动离开。2：掉线离开。 |
    | roomId | string | 房间ID。 |
    | openId | string | 玩家身份标识。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onLeaveRoomNotify((res) => {
    that.showLog("nearby test: onLeaveRoomNotify, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offLeaveRoomNotify()

- 描述
  移除监听离开房间通知。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offLeaveRoomNotify();
  ```

#### GameNearbyPlayingManager.onDismissRoomNotify(function callback)

- 描述
  监听房间解散通知。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 房间解散通知回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | openId | string | 玩家身份标识。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onDismissRoomNotify((res) => {
    that.showLog("nearby: onDismissRoomNotify, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offDismissRoomNotify()

- 描述
  移除监听房间解散通知。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offDismissRoomNotify();
  ```

#### GameNearbyPlayingManager.onUpdatePlayerNotify(function callback)

- 描述
  监听房间内玩家状态更新通知。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 房间内玩家状态更新通知回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | openId | string | 玩家身份标识。 |
    | status | number | 玩家状态，取值说明如下： 1：未准备。2：准备中。3：游戏中。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onUpdatePlayerNotify((res) => {
    that.showLog("nearby: onUpdatePlayerNotify, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offUpdatePlayerNotify()

- 描述
  移除监听房间内玩家状态更新通知。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offUpdatePlayerNotify();
  ```

#### GameNearbyPlayingManager.onUpdateRoomNotify(function callback)

- 描述
  监听更新房间状态通知。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 房间信息更新通知回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | openId | string | 玩家身份标识。 |
    | status | number | 房间状态，取值说明如下： 1：空闲中。2：游戏中。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onUpdateRoomNotify((res) => {
    that.showLog("nearby: onUpdateRoomNotify, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offUpdateRoomNotify()

- 描述
  移除监听更新房间状态通知。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offUpdateRoomNotify();
  ```

#### GameNearbyPlayingManager.onReceiveFromPlayer(function callback)

- 描述
  监听接受其他玩家消息事件（房主调用此接口，接收其他玩家消息）。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 房主收到其他玩家发送的消息事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | openId | string | 玩家身份标识。 |
    | message | string | 自定义消息内容。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onReceiveFromPlayer((res) => {
    that.showLog("nearby: onReceiveFromPlayer, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offReceiveFromPlayer()

- 描述
  移除房主接收消息事件监听。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offReceiveFromPlayer();
  ```

#### GameNearbyPlayingManager.onReceiveFromMaster(function callback)

- 描述
  监听玩家收到房主发送消息事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 玩家收到房主发送消息事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | roomId | string | 房间ID。 |
    | openId | string | 玩家身份标识。 |
    | message | string | 自定义消息内容。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onReceiveFromMaster((res) => {
    that.showLog("nearby: onReceiveFromMaster, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offReceiveFromMaster()

- 描述
  移除监听玩家收到房主发送消息事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offReceiveFromMaster();
  ```

#### GameNearbyPlayingManager.onConnectionChanged(function callback)

- 描述
  监听连接状态变化事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 连接状态变化事件回调。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | status | number | 连接状态，取值说明如下： 0：未连接。1：已连接。 |
    | reason | string | 连接状态变化原因。 |

- 示例代码
  ```
  this.gameNearbyPlayingManager.onConnectionChanged((res) => {
    that.showLog("nearby: onReceiveFromMaster, res = " + JSON.stringify(res));
  });
  ```

#### GameNearbyPlayingManager.offConnectionChanged()

- 描述
  移除监听连接状态变化事件。

- 示例代码
  ```
  this.gameNearbyPlayingManager.offConnectionChanged();
  ```

#### 返回码

| 错误码 | 说明 |
| --- | --- |
| 0 | 成功。 |
| -1 | 未知系统错误。 |
| 200 | 通用错误。 |
| 201 | 用户拒绝权限。 |
| 1001 | 位置开关未开启，会影响BLE蓝牙扫描功能。 |
| 1002 | 参数错误。 |
| 1003 | 无BLUETOOTH_CONNECT权限。 |
| 1004 | 连接未建立。 |
| 1005 | 请求发送超时。 |
| 1006 | 房间广播失败。 |
| 1007 | 搜索房间失败。 |
| 1008 | BLE Gatt Server启动失败。 |
| 1009 | BLE 蓝牙未开启或者不支持。 |
| 2001 | 创建房间数量超出限制。 |
| 2002 | 房间不存在。 |
| 2003 | 房间已加入。 |
| 2004 | 加入房间数量超出限制。 |
| 2005 | 玩家不在房间内。 |
| 2006 | 房间人数已满。 |
| 2007 | 房间正在游戏中。 |
| 2008 | 玩家向房主发送消息失败。 |
| 2009 | 房主向其他玩家同步消息失败。 |
| 2010 | 房间人数未满。 |
| 2011 | 房间还有人未准备好。 |
| 2012 | 房间已经开始游戏。 |
| 2013 | 房间还未开始游戏。 |
| 2014 | 请求太频繁。 |
