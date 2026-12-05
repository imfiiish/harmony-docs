---
title: "点对点消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-peermessage-publish-harmonyos-0000002304664314
fileName: games-gamemme-peermessage-publish-harmonyos-0000002304664314
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > HarmonyOS 5.0及以上"
updated: "2026-10-26 08:59:28"
---
# 点对点消息

游戏多媒体RTM功能允许向指定接收者发送点对点消息，以实现不同客户端之间的消息传递。RTM点对点消息可以用于多人游戏中的实时通信，例如在线合作游戏、多人对战游戏或社交游戏，从而增强玩家之间的互动和沟通。当前支持发送文本和二进制两种类型的消息。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。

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
2. 在EventHandler接口的onPublishRtmPeerMessage回调方法中，可以收到点对点消息的发送结果。
  ```
  onPublishRtmPeerMessage(result: ReceiveRtmPeerMessageNotify): void {
    console.log(`onReceiveRtmPeerMessage: senderId = ${result.senderId}`);
  }
  ```

#### 接收点对点消息

在EventHandler接口的

onReceiveRtmPeerMessage

回调方法中，可以接收点对点消息通知。

```
onReceiveRtmPeerMessage(result: ReceiveRtmPeerMessageNotify): void {
  console.log(`onReceiveRtmPeerMessage: senderId = ${result.senderId}`);
}
```
