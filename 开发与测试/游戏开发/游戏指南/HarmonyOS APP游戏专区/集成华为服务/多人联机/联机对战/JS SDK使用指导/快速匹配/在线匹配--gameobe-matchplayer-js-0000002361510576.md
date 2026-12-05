---
title: "在线匹配"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayer-js-0000002361510576
fileName: gameobe-matchplayer-js-0000002361510576
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 快速匹配"
updated: "2026-10-26 08:59:30"
---
# 在线匹配

玩家个人通过发起在线匹配的方式，根据自定义规则中设置的等级、胜率等属性进行择优匹配。例如，当100个玩家选择了某一类型的游戏模式（比如排位赛等）进行匹配时，服务器根据这100个玩家的等级和胜率等自定义条件，为玩家进行匹配。

#### 前提条件

- 您已初始化联机对战SDK。
- 您已在HarmonyOS 开发者中心配置匹配规则。

#### 开发步骤

1. 调用Client.matchPlayer方法进行在线匹配，并注册Client.onMatch监听回调用于监听匹配结果。
  - 由于在线匹配方式需要和HarmonyOS 开发者中心中配置的匹配规则配合使用，因此在线匹配参数中的属性需要与matchCode所属规则中配置的玩家属性一一对应。
  - Client.onMatch监听接口同时监听在线匹配和组队匹配的匹配结果，若您的游戏中同时存在在线匹配和组队匹配的场景，只需注册一次即可。
  ```
  // client初始化成功后可调用client.onMatch方法注册在线/组队匹配监听事件
  initListener() {
    // 如果注册在线/组队匹配监听接口的方法写在场景生命周期中时，请注意在注册前调用clear方法清除监听，避免多次订阅导致多次触发事件
    global.client.onMatch.clear();
    // 注册在线/组队匹配监听事件
    global.client.onMatch((onMatchResponse) => this.matchResponseHandler(onMatchResponse));
  }
  
  // 在线匹配参数
  const matchPlayerConfig = {
    playerInfo: {
      playerId: '{playerId}', //playerId为初始化后生成的玩家联机对战账号ID
      matchParams: {
        param1: '{param1}', // 匹配参数的属性需要与matchCode所属规则中配置的玩家属性一一对应
        param2: '{param2}', // 例如 'level': 10
      },
    },
    teamInfo: { // 仅非对称匹配时需要设置teamInfo，用于存放队伍编号值
      matchParams: {
         teamNumber: '{teamNumber}', // 即matchCode所属规则中配置的队伍编号值
      }
    },
    matchCode: '{matchCode}', //匹配规则编号。可前往HarmonyOS 开发者中心获取匹配规则列表中对应的规则code
  };
  // 玩家自定义参数
  const playerConfig = {
    customPlayerStatus: 0,
    customPlayerProperties: '{customPlayerProperties}',
  }
  matchResponseHandler(res){
      if (res.rtnCode == 0){
          // 匹配成功
          global.room = res.room;
          global.player = res.room.player;
      } else {
          // 匹配失败
      }
  }
  global.client.matchPlayer(matchPlayerConfig, playerConfig).then((res) => {
    // 在线匹配开始成功
  }).catch((e) => {
    // 在线匹配开始失败
  });
  ```
2. 当新玩家加入房间时，房间内的其他玩家将通过Room.onJoin方法收到事件通知。
  ```
  global.room.onJoin((playerInfo) => {
    // 判断是否为当前玩家加入房间
    if(playerInfo.playerId === global.room.playerId) {
      // 在线匹配成功，做相关游戏逻辑处理
    }
  });
  ```
