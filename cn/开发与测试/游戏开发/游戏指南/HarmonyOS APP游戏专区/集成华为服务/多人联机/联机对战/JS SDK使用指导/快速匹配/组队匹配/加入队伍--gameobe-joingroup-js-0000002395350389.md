---
title: "加入队伍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-joingroup-js-0000002395350389
fileName: gameobe-joingroup-js-0000002395350389
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:33"
---
# 加入队伍

当队伍[成功创建](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroup-js-0000002361670448)后，其他玩家可以从队长那里获得队伍ID，然后加入到该队伍中并参与游戏。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家已获取队伍ID。

#### 开发步骤

1. 调用Client.joinGroup方法加入一个队伍。
  ```
  // 队伍ID
  const groupId = '{groupId}';
  // 玩家自定义参数
  const playerConfig = {
    customPlayerStatus: 0,
    customPlayerProperties: '{customPlayerProperties}',
  }
  global.client.joinGroup(groupId, playerConfig)
  .then((groupInfo) => {
    // 加入队伍中，并更新队伍信息
    global.group = groupInfo;
  }).catch((e) => {
    // 加入队伍失败
  });
  ```
2. 当新玩家加入队伍时，可通过调用Group.onJoin方法监听该事件。
  当监听到加入队伍事件后，玩家即成功加入队伍。
  ```
  global.group.onJoin((res) => {
      // 判断是否为当前玩家加入队伍
    if(group.playerId === res.playerId){
      // 加入队伍成功，做相关游戏逻辑处理
    }
  });
  ```
