---
title: "队伍匹配"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchgroup-js-0000002361510588
fileName: gameobe-matchgroup-js-0000002361510588
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:34"
---
# 队伍匹配

玩家还可以先组建队伍，然后通过发起组队匹配的方式，并根据自定义规则中设置的等级、胜率等属性进行择优匹配。此种方式主要适用于好友组队开黑等玩法。

#### 前提条件

- 您已在HarmonyOS 开发者中心配置匹配规则。
- 玩家已创建队伍。

#### 开发步骤

1. 调用Client.matchGroup方法进行组队匹配，并注册Client.onMatch监听回调用于监听匹配结果。
  - 由于组队匹配方式需要和HarmonyOS 开发者中心中配置的匹配规则配合使用，因此组队匹配参数中的属性需要与matchCode所属规则中配置的玩家属性一一对应。
  - Client.onMatch监听接口同时监听在线匹配和组队匹配的匹配结果，若您的游戏中同时存在在线匹配和组队匹配的场景，只需注册一次即可。
  ```
  // 组队匹配参数
  const matchGroupConfig = {
    playerInfos: [
      {
        playerId: "{playerId}",
        matchParams: {
          param1: '{param1}', // 匹配参数的属性需要与matchCode所属规则中配置的玩家属性一一对应
          param2: '{param2}', // 例如 'level': 10
        },
      },
    ],
    teamInfo: { // 仅非对称匹配时需要设置teamInfo，用于存放队伍编号值
      matchParams: {
        teamNumber: '{teamNumber}', // 即matchCode所属规则中配置的队伍编号值
      },
    },
    matchCode: "{matchCode}", //匹配规则编号。可前往HarmonyOS 开发者中心获取匹配规则列表中对应的规则code
  };
  // 玩家自定义参数
  const playerConfig = {
    customPlayerStatus: 0,
    customPlayerProperties: "{customPlayerProperties}",
  };
  
  // 注册匹配查询监听
  global.client.onMatch((onMatchResponse) => this.onMatch(onMatchResponse));
  
  onMatch(res){
      if (res.rtnCode == 0){
          // 匹配成功
          global.room = res.room;
          global.player = room.player;
      } else {
          // 匹配失败
      }
  }
  
  global.client.matchGroup(matchGroupConfig, playerConfig).then(res => {
      // 组队匹配开始成功
  }).catch(err => {
      // 组队匹配开始失败
  })
  ```
2. 当队长发起组队匹配时，队伍中的其他成员可通过调用Group.onMatchStart方法监听该事件，并调用Client.matchQuery方法发起组队匹配查询，同时通过Client.onMatch监听自己的匹配结果。
  ```
  // 匹配开始监听
  global.group.onMatchStart(() => {
    // 匹配开始，队伍成员发起组队匹配
    if (global.group.ownerId != global.group.player.playerId) {
       global.client.matchQuery();
    }
  });
  ```
