---
title: "点对点消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-peermessage-publish-minigame-0000002359547090
fileName: games-gamemme-peermessage-publish-minigame-0000002359547090
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > JS（小游戏）"
updated: "2026-10-26 08:59:28"
---
# 点对点消息

游戏多媒体RTM功能允许向指定接收者发送点对点消息，以实现不同客户端之间的消息传递。RTM点对点消息可以用于多人游戏中的实时通信，例如在线合作游戏、多人对战游戏或社交游戏，从而增强玩家之间的互动和沟通。当前支持发送文本和二进制两种类型的消息。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例，且初始化参数中isEnableRtm值为true（即RTM为开启状态）。

#### 发送点对点消息

1. 调用GameMediaEngine.publishRtmPeerMessage方法，向指定的接收者发送点对点消息。
  ```
  const req: PublishRtmPeerMessageReq = {
    peerId: 123***556,
    messageType: 1,  // 消息类型：1表示文本,2表示二进制
    message: xxxxx,
  };
  gameMediaEngine.publishRtmPeerMessage(req).then((clientMsgId) => {
      // 返回clientMsgId和点对点消息绑定
    }).catch((error) => {
      // 处理错误信息
    });
  ```
2. 通过在GameMediaEngine.on接口中监听“onPublishRtmPeerMessage”事件，可以收到点对点消息的发送结果，并实现回调处理。
  ```
  GameMediaEngine.on('onPublishRtmPeerMessage', (result: PublishRtmPeerMessageResult) =>
    this.onPublishRtmPeerMessage(result)
  );
  onPublishRtmPeerMessage(result: PublishRtmPeerMessageResult) {
      // 可根据需求将数据进行处理
  }
  ```

#### 接收点对点消息

其他玩家可在

GameMediaEngine.on

接口中监听“

onReceiveRtmPeerMessage

”事件，可以接收点对点消息通知，并实现回调处理。

```
GameMediaEngine.on('onReceiveRtmPeerMessage', (notify: ReceiveRtmPeerMessageNotify) =>
  this.onReceiveRtmPeerMessage(notify)
);
onReceiveRtmPeerMessage(notify: ReceiveRtmPeerMessageNotify) {
       // 可根据需求将数据进行处理
}
```
