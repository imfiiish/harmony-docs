---
title: "加入队伍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-joingroup-csharp-0000002361510660
fileName: gameobe-joingroup-csharp-0000002361510660
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:33"
---
# 加入队伍

当队伍成功创建后，其他玩家可以从队长那里获得队伍ID，然后加入到该队伍中并参与游戏。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家已获取队伍ID。

#### 开发步骤

1. 调用Client.JoinGroup方法加入一个队伍。
  ```
  JoinGroupConfig joinGroupConfig = new JoinGroupConfig()
  {
  	GroupId = "{GroupId }",
  	CustomPlayerStatus = "{CustomPlayerStatus}",
  	CustomPlayerProperties = "{CustomGroupProperties}"
  };
  Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
  client.JoinGroup(joinGroupConfig, response =>
  {
  	if (response.RtnCode == 0)
  	{
  		// 加入小队成功逻辑
                  Global.Group = response.Group; // 将小队对象加入Global类的Group属性中
  	}
  	else
  	{
  		// 加入小队失败逻辑
  	}
  });
  ```
2. 当玩家成功加入队伍后，加入队伍的玩家和队伍内玩家可通过实现Group.OnJoin委托监听该事件。
  当加入队伍的玩家监听到加入队伍事件后，即成功加入该队伍。
  ```
  Global.Group.OnJoin = OnJoin; // 通过Global类的Group属性获取Group对象，绑定监听事件
  void OnJoin(FramePlayerInfo playerInfo)  {
  	// 加入队伍成功
  }
  ```
