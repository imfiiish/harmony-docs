---
title: "发送服务端消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoserver-csharp-0000002395350497
fileName: gameobe-sendtoserver-csharp-0000002395350497
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 消息通信"
updated: "2026-10-26 08:59:30"
---
# 发送服务端消息

如需实现客户端与实时服务器的交互，可通过发送消息给实时服务器的方式来实现。

#### 前提条件

- 玩家已进入房间。
- 您已开通实时服务器托管服务。

#### 开发步骤

1. 进入房间后，玩家可通过调用Room.SendToServer方法发送消息给实时服务器，并通过OnSendToServerFailed方法监听发送消息失败的结果。
  ```
  // 发送消息
  SendToServerInfo info= new SendToServerInfo{
    Msg = "{Msg}", // 具体的自定义消息内容
   }; 
  Global.Room.SendToServer(info, response => {});
  
  // 监听发送消息失败的结果
  Global.room.OnSendToServerFailed = response => 
  {
     // 发送消息异常，处理游戏逻辑
  };
  ```
2. 通过Room.OnRecvFromServer方法监听实时服务器返回的消息。
  ```
  // 接收实时服务器消息
  Global.Room.OnRecvFromServer = (RecvFromServerInfo data) => {
    // 处理消息
  };
  ```
