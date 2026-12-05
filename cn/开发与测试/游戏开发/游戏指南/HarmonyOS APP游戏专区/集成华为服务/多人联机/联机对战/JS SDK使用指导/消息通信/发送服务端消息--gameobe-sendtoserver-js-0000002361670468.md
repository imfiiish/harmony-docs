---
title: "发送服务端消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoserver-js-0000002361670468
fileName: gameobe-sendtoserver-js-0000002361670468
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 消息通信"
updated: "2026-10-26 08:59:30"
---
# 发送服务端消息

如需实现与实时服务器的交互，可通过发送消息给实时服务器的方式来实现。

#### 前提条件

- 玩家已进入房间。
- 您已开通实时服务器托管服务并上传代码。

#### 开发步骤

1. 进入房间后，可通过调用Room.sendToServer方法发送消息给实时服务器，并通过Room.onSendToServerFailed方法监听发送消息失败的结果。
  ```
  // 发送消息
  global.room.sendToServer(JSON.stringify({
    key1: value1,
    key2: value2
  }));
  
  // 监听发送消息失败的结果
  global.room.onSendToServerFailed((err: GOBEError) => {
    // 发送消息失败，处理相应游戏逻辑
  });
  ```
2. 通过Room.onRecvFromServer方法监听实时服务器返回的消息。
  ```
  // 接收实时服务器消息
  global.room.onRecvFromServer((data: RecvFromServerInfo) => {
    // 处理消息
    let serverInfo = JSON.parse(data.msg);
  });
  ```
