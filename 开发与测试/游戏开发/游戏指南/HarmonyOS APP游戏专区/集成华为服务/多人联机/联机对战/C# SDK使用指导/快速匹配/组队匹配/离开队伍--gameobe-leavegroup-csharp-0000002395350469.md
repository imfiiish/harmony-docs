---
title: "离开队伍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-leavegroup-csharp-0000002395350469
fileName: gameobe-leavegroup-csharp-0000002395350469
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:33"
---
# 离开队伍

当游戏未开始时，进入队伍的玩家均可选择离开当前队伍。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家已进入队伍，且未开始游戏。

#### 开发步骤

1. 调用Client.LeaveGroup方法离开当前队伍。
  ```
  LeaveGroupConfig leaveGroupConfig = new LeaveGroupConfig
  {
  	GroupId = "{GroupId}"
  };
  Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
  client.LeaveGroup(leaveGroupConfig, response => {
  	if (response.RtnCode == 0) {
  		// 离开小队成功
  	} else {
  		// 离开小队失败
  	}
  });
  ```
2. 当队员离开队伍时，队伍内其他玩家可通过实现Group.OnLeave委托监听该事件。
  ```
  Global.Group.OnLeave = OnLeave; // 通过Global类的Group属性获取Group对象，绑定监听事件
  void OnLeave(FramePlayerInfo playerInfo) {
      // 其他队员离开队伍
  }
  ```
