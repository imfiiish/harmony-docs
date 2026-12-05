---
title: "移除房间内玩家"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-kickplayer-csharp-0000002395190593
fileName: gameobe-kickplayer-csharp-0000002395190593
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 管理房间"
updated: "2026-10-26 08:59:32"
---
# 移除房间内玩家

在房间中，如果房主不希望某个玩家参与到联机游戏中，可以将指定玩家踢出房间。

#### 前提条件

玩家为房主身份。

#### 开发步骤

1. 调用Client.RemovePlayer方法，根据playerId踢出房间内指定玩家。
  ```
  RemovePlayerConfig kickPlayerParam = new RemovePlayerConfig()
  {
  	PlayerId = "{PlayerId}"
  };
  
  Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
  client.RemovePlayer(kickPlayerParam, res =>
  {
  	if (res.RtnCode == 0)
  	{
  		// 踢人成功
  	}
  	else
  	{
  		// 踢人失败
  	}
  });
  ```
2. 当玩家被移除房间时，被移除的玩家和房间内的其他玩家将通过实现Room.OnLeave委托收到事件通知。
  ```
  Global.Room.OnLeave = (res) => // 通过Global类的Room属性获取Room对象，绑定监听事件
  {
  // 有玩家离开房间，做相关游戏逻辑处理
        if(res.PlayerId == Global.PlayerId)
        {
          // 当前玩家被移出房间
        } else {
          // 其他玩家离开房间
        }
  };
  ```
