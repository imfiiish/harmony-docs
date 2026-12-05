---
title: "近场联机"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-game-nearby-playing-0000002351933705
fileName: games-quickgame-runtime-game-nearby-playing-0000002351933705
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 游戏联机"
updated: "2026-10-26 08:58:51"
---
# 近场联机

近场联机服务为无网专区小游戏提供了在无网环境（如飞机、高铁）通过蓝牙实现联机对战的功能。您的游戏只需要接入近场联机服务即可快速实现无网联机对战，提升玩家游戏体验，并降低游戏开发成本。

#### 使用场景

当前近场联机服务主要适用于回合制（棋牌类）游戏。

#### 开发指导

#### 手动加入房间

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/EfuMubQHQka711q9SVUHmA/zh-cn_image_0000002366004292.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4FF9F82FD293485446FFF5B1E00B4C5B5CA58109596CABD7558A5D51C6D4AFD)

1. 通过调用qg.canIUse('MiniGame.NearbyPlaying')判断当前客户端是否支持近场联机能力。
2. 通过let gameNearbyPlayingManager = qg.createGameNearbyPlayingManager()创建近场联机对象。
3. 调用GameNearbyPlayingManager.init初始化近场联机环境。
  成功执行[GameNearbyPlayingManager.onInit](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-game-nearby-playing-0000002399676821#section18152172114274)回调。
  ```
  this.gameNearbyPlayingManager.onInit((res) => {
    that.showLog("nearby: onInit, res = " + JSON.stringify(res));
  });
  ```
  失败执行[GameNearbyPlayingManager.onError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-game-nearby-playing-0000002399676821#section114881535164515)回调。
  ```
  this.gameNearbyPlayingManager.onError((res) => {
    that.showLog("nearby test: onError, res = " + JSON.stringify(res));
  });
  ```
4. 房主调用GameNearbyPlayingManager.createRoom创建房间，其他玩家调用GameNearbyPlayingManager.joinRoom加入已有房间。
5. 调用GameNearbyPlayingManager.getRoom查询房间信息，房间信息更新时调用GameNearbyPlayingManager.updateRoom。
6. 玩家信息更新时调用GameNearbyPlayingManager.updatePlayer。
7. 通过调用GameNearbyPlayingManager.sendToMaster玩家可以发送消息给房主，通过调用GameNearbyPlayingManager.sendToPlayer房主可以同步消息给房间内其他玩家。
8. 通过GameNearbyPlayingManager.onDismissRoomNotify监听到房间解散后，可以调用GameNearbyPlayingManager.destroy销毁近场联机环境。

#### 碰一碰/隔空传送加入房间

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/OF_veFD1SQKnUxPWHnMoFA/zh-cn_image_0000002399684089.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=0954BF1AD6ED3FA79B97C3677652686510E932A879C32DADDC808A2E5827ABD7)

1. 通过调用qg.canIUse('MiniGame.NearbyPlaying')判断当前客户端是否支持近场联机能力，再调用qg.canIUse('MiniGame.KnockSharing')/qg.canIUse('MiniGame.GesturesShare')判断当前客户端是否支持碰一碰分享/隔空传送，最后调用qg.canIUse('MiniGame.OnShare')判断当前客户端是否支持OnShare特性。
2. 通过let gameNearbyPlayingManager = qg.createGameNearbyPlayingManager()创建近场联机对象。
3. 调用GameNearbyPlayingManager.init初始化近场联机环境。
  成功执行[GameNearbyPlayingManager.onInit](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-game-nearby-playing-0000002399676821#section18152172114274)回调。
  ```
  this.gameNearbyPlayingManager.onInit((res) => {
    that.showLog("nearby: onInit, res = " + JSON.stringify(res));
  });
  ```
  失败执行[GameNearbyPlayingManager.onError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-game-nearby-playing-0000002399676821#section114881535164515)回调。
  ```
  this.gameNearbyPlayingManager.onError((res) => {
    that.showLog("nearby test: onError, res = " + JSON.stringify(res));
  });
  ```
4. 房主调用GameNearbyPlayingManager.createRoom创建房间。
5. 房主和其他玩家使用手机碰一碰分享/隔空传送，房主在qg.onShare中返回房间信息。
  ```
  qg.onShare((shareType)=>{  
     if ("knock" === shareType) {  
  	return extraData: "{roomId: 176567}"
     } else if ("gesturesShare" === shareType) {
          return extraData: "{roomId: 176568}"
     }
  })
  ```
6. 其他玩家作为接收方，在qg.onReceiveShare接口设置用于监听碰一碰分享/隔空传送参数的回调函数。解析监听得到的分享参数，获取对应的房间信息，调用GameNearbyPlayingManager.joinRoom加入房间。
  ```
  const listener = function (shareType, params) {
    if ("knock" === shareType) {
      var extraData = params && params.extraData;
      if (extraData) {
        // 1、解析extraData，获取roomId
        // 2、调用joinRoom加入房间
      }
    } else if ("gesturesShare" === shareType) {
      var extraData = params && params.extraData;
      if (extraData) {
        // 1、解析extraData，获取roomId
        // 2、调用joinRoom加入房间
      }
    }
  }
  qg.onReceiveShare(listener);
  ```
7. 调用GameNearbyPlayingManager.getRoom查询房间信息，房间信息更新时调用GameNearbyPlayingManager.updateRoom。
8. 玩家信息更新时调用GameNearbyPlayingManager.updatePlayer。
9. 通过调用GameNearbyPlayingManager.sendToMaster玩家可以发送消息给房主，通过调用GameNearbyPlayingManager.sendToPlayer房主可以同步消息给房间内其他玩家。
10. 通过GameNearbyPlayingManager.onDismissRoomNotify监听到房间解散后，可以调用GameNearbyPlayingManager.destroy销毁近场联机环境。

#### 组队邀请加入房间

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/1NhXQHbuQ4GyqYY--fgiZw/zh-cn_image_0000002515348818.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBAAB986FDCE24A4E18D14A4BDF8BAED95CD73238E690B126D8464E75F264707)

1. 通过调用qg.canIUse('MiniGame.NearbyPlaying')判断当前客户端是否支持近场联机能力，再调用qg.canIUse('MiniGame.SystemShare.ShareSelf')判断当前客户端是否支持分享当前小游戏，最后调用qg.canIUse('MiniGame.OnShare')判断当前客户端是否支持OnShare特性。
2. 通过let gameNearbyPlayingManager = qg.createGameNearbyPlayingManager()创建近场联机对象。
3. 调用GameNearbyPlayingManager.init初始化近场联机环境。
  成功执行[GameNearbyPlayingManager.onInit](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-game-nearby-playing-0000002399676821#section18152172114274)回调。
  ```
  this.gameNearbyPlayingManager.onInit((res) => {
    that.showLog("nearby: onInit, res = " + JSON.stringify(res));
  });
  ```
  失败执行[GameNearbyPlayingManager.onError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-game-nearby-playing-0000002399676821#section114881535164515)回调。
  ```
  this.gameNearbyPlayingManager.onError((res) => {
    that.showLog("nearby test: onError, res = " + JSON.stringify(res));
  });
  ```
4. 房主调用GameNearbyPlayingManager.createRoom创建房间。
5. 房主点击游戏内组队邀请按钮，调用type为“application/vnd.huawei.minigame”、data为“myself”的qg.systemShare拉起华为分享界面。
  ```
  qg.systemShare({
    type: 'application/vnd.huawei.minigame',
    data: 'myself',
    success: function () { console.log('share success') },
    fail: function (errMsg, errCode) { console.log('share fail --- ' + errCode + ':' + errMsg) },
    cancel: function (data) { console.log("share cancel:" + data) },
    complete: function () { console.log('share complete') }
  });
  ```
6. 房主在qg.onShare中返回房间信息。
  ```
  qg.onShare((shareType)=>{  
     if ("systemShare" === shareType) {  
  	return extraData: "{roomId: 176567}"
     } 
  })
  ```
7. 其他玩家作为接收方，在qg.onReceiveShare接口设置用于监听组队邀请的回调函数。解析监听得到的分享参数，获取对应的房间信息，调用GameNearbyPlayingManager.joinRoom加入房间。
  ```
  const listener = function (shareType, params) {
    if ("systemShare" === shareType) {
      var extraData = params && params.extraData;
      if (extraData) {
        // 1、解析extraData，获取roomId
        // 2、调用joinRoom加入房间
      }
    }
  }
  qg.onReceiveShare(listener);
  ```
8. 调用GameNearbyPlayingManager.getRoom查询房间信息，房间信息更新时调用GameNearbyPlayingManager.updateRoom。
9. 玩家信息更新时调用GameNearbyPlayingManager.updatePlayer。
10. 通过调用GameNearbyPlayingManager.sendToMaster玩家可以发送消息给房主，通过调用GameNearbyPlayingManager.sendToPlayer房主可以同步消息给房间内其他玩家。
11. 通过GameNearbyPlayingManager.onDismissRoomNotify监听到房间解散后，可以调用GameNearbyPlayingManager.destroy销毁近场联机环境。
