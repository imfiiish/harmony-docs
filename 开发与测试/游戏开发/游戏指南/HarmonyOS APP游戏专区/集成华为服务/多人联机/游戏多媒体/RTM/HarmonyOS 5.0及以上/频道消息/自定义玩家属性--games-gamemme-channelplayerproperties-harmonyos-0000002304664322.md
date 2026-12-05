---
title: "自定义玩家属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-channelplayerproperties-harmonyos-0000002304664322
fileName: games-gamemme-channelplayerproperties-harmonyos-0000002304664322
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > HarmonyOS 5.0及以上 > 频道消息"
updated: "2026-10-26 08:59:33"
---
# 自定义玩家属性

游戏多媒体实时信令功能支持设置频道内玩家自定义属性，例如状态、位置、心情等。同时，还支持监听频道内其他玩家属性的变更，及时感知频道内其他玩家属性的修改。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。

#### 设置玩家属性

1. 调用GameMediaEngine.setRtmChannelPlayerProperties方法，设置频道内玩家自定义属性。
  ```
  const req: SetRtmChannelPlayerPropertiesReq = {
    channelId: 579457***95, // 频道ID
    playerProperties: {"name": "XXX"} // 玩家自定义属性
  };
  gameMediaEngine.setRtmChannelPlayerProperties(req).catch((error: BusinessError) => {
    // 处理错误信息
  });
  ```
2. 在EventHandler接口的onSetRtmChannelPlayerProperties回调方法中，可以获取玩家自定义属性的设置结果。
  ```
  onSetRtmChannelPlayerProperties(result: SetRtmChannelPlayerPropertiesResult): void {
    console.log(`onSetRtmChannelPlayerProperties: channelId = ${result.channelId}`);
  }
  ```

#### 查询玩家属性

1. 调用GameMediaEngine.getRtmChannelPlayerProperties方法，查询频道内玩家自定义属性。
  ```
  const req: GetRtmChannelPlayerPropertiesReq = {
    channelId: 579457***95,
    openIds: ["579457***95", "579457***96"]
  };
  gameMediaEngine.getRtmChannelPlayerProperties(req).catch((error: BusinessError) => {
    // 处理错误信息});
  ```
2. 在EventHandler接口的onGetRtmChannelPlayerProperties回调方法中，可以获取玩家自定义属性的查询结果。
  ```
  onGetRtmChannelPlayerProperties(result: GetRtmChannelPlayerPropertiesResult): void {
    console.log(`onGetRtmChannelPlayerProperties: channelId = ${result.channelId}`);
  }
  ```

#### 删除玩家属性

1. 调用GameMediaEngine.deleteRtmChannelPlayerProperties方法，删除频道内玩家自定义属性。
  ```
  const req: DeleteRtmChannelPlayerPropertiesReq = {
    channelId: 579457***95,
    keys: ["579457***95"],
  }
  gameMediaEngine.deleteRtmChannelPlayerProperties(req).catch((error) => {
      // 处理错误信息
  });
  ```
2. 在EventHandler接口的onDeleteRtmChannelPlayerProperties回调方法中，可以获取玩家自定义属性的删除结果。
  ```
  onDeleteRtmChannelPlayerProperties(result: DeleteRtmChannelPlayerPropertiesResult): void {
    console.log(`onDeleteRtmChannelPlayerProperties: channelId = ${result.channelId}`);
  }
  ```

#### 监听频道内玩家属性变更

在EventHandler接口的

onRtmChannelPlayerPropertiesChanged

回调方法中，可以接收到频道内其他玩家自定义属性的变更通知。

```
onRtmChannelPlayerPropertiesChanged(result: RtmChannelPlayerPropertiesNotify): void {
  console.log(`onRtmChannelPlayerPropertiesChanged: channelId = ${result.channelId}`);
}
```
