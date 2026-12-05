---
title: "发送客户端消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoclient-csharp-0000002361670556
fileName: gameobe-sendtoclient-csharp-0000002361670556
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 消息通信"
updated: "2026-10-26 08:59:29"
---
# 发送客户端消息

如需和房间内其他玩家进行通信，玩家可通过发送自定义消息的方式实现。

#### 前提条件

玩家已进入房间。

#### 开发步骤

1. 消息发送者可通过调用Room.SendToClient方法给指定玩家发送自定义消息。如消息发送异常，消息发送者可通过实现Room.OnSendToClientFailed委托收到事件通知。
  ```
  // 发送消息内容
  SendToClientInfo sendToClientInfo = new SendToClientInfo{    
    Type = 2, // 发送类型 2：发送给recvPlayerList的玩家   
    Msg = "{Msg}", // 具体的自定义消息内容
    RecvPlayerIdList = {} // 接收消息的玩家ID集合
   }; 
  Global.Room.SendToClient(sendToClientInfo,response => {});
  Global.room.OnSendToClientFailed = response => this.onSendMsgFailed(response);
  private void onSendMsgFailed(BaseResponse response){
     // 发送消息异常，处理游戏逻辑
  }
  ```
2. 消息接收者将通过实现Room.OnRecvFromClient委托收到发送的消息。
  ```
  Global.room.OnRecvFromClient = recvFrameInfo => this.onRecvMsg(recvFrameInfo);
  private void onRecvMsg(RecvFromClientInfo recvFrameInfo){
     // 接收消息成功，处理游戏逻辑
  }
  ```
