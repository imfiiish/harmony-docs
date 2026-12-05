---
title: "转让房主身份"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-transferowner-harmonyos-0000002393621537
fileName: games-gamemme-transferowner-harmonyos-0000002393621537
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > HarmonyOS 5.0及以上 > 房间功能"
updated: "2026-10-26 08:59:33"
---
# 转让房主身份

如果房主想让出房主权限，可将房主身份转让给房间中的其他玩家。

#### 前提条件

- 您已加入小队语音或国战语音房间。
- 您为房主身份，且房间中已有其他玩家。

#### 开发步骤

1. 调用GameMediaEngine.transferOwner方法可直接转让房主身份给房间中的其他玩家。
  ```
  // 原房主无需离开房间，转让房主给其他玩家
  gameMediaEngine.transferOwner(roomId, ownerId);
  ```
2. 当玩家转让房主身份时，可在EventHandler接口的onTransferOwner方法中实现相关回调处理。
  ```
  onTransferOwner(roomId: string, code: number, msg: string) {
    console.log('onTransferOwner : code=' + code + ', msg =' + msg + ', roomId=' + roomId);
  }
  ```
