---
title: "自定义玩家属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-channelplayerproperties-minigame-0000002359547098
fileName: games-gamemme-channelplayerproperties-minigame-0000002359547098
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > JS（小游戏） > 频道消息"
updated: "2026-10-26 08:59:33"
---
# 自定义玩家属性

游戏多媒体实时信令功能支持设置频道内玩家自定义属性，例如状态、位置、心情等。同时，还支持监听频道内其他玩家属性的变更，及时感知频道内其他玩家属性的修改。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例，且初始化参数中isEnableRtm值为true（即RTM为开启状态）。

#### 设置玩家属性

1. 调用GameMediaEngine.setRtmChannelPlayerProperties方法，设置频道内玩家自定义属性。
  ```
  const req: SetRtmChannelPlayerPropertiesReq = {
    channelId: 579457***95, // 频道ID
    playerProperties: {"name": "XXX"} // 玩家自定义属性
  };
  gameMediaEngine.setRtmChannelPlayerProperties(req).catch((error) => {
    // 处理错误信息
  });
  ```
2. 通过在GameMediaEngine.on接口中监听“onSetRtmChannelPlayerProperties”事件，可以获取玩家自定义属性的设置结果，并实现回调处理。
  ```
  GameMediaEngine.on('onSetRtmChannelPlayerProperties', (result: SetRtmChannelPlayerPropertiesResult) =>
      this.onSetRtmChannelPlayerProperty(result)
  );
  onSetRtmChannelPlayerProperty(result: SetRtmChannelPlayerPropertiesResult) {
    // 可根据需求将数据进行处理
  }
  ```

#### 查询玩家属性

1. 调用GameMediaEngine.getRtmChannelPlayerProperties方法，查询频道内玩家自定义属性。
  ```
  const req: GetRtmChannelPlayerPropertiesReq = {
    channelId: 579457***95,
    openIds: ["579457***95", "579457***96"]
  };
  gameMediaEngine.getRtmChannelPlayerProperties(req).catch((error) => {
    // 处理错误信息});
  ```
2. 通过在GameMediaEngine.on接口中监听“onGetRtmChannelPlayerProperties”事件，可以获取玩家自定义属性的查询结果，并实现回调处理。
  ```
  GameMediaEngine.on('onGetRtmChannelPlayerProperties', (result: GetRtmChannelPlayerPropertiesResult) =>
      this.onGetRtmChannelPlayerProperty(result)
  );
  onGetRtmChannelPlayerProperty(result: GetRtmChannelPlayerPropertiesResult) {
       // 可根据需求将数据进行处理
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
2. 通过在GameMediaEngine.on接口中监听“onDeleteRtmChannelPlayerProperties”事件，可以获取玩家自定义属性的删除结果，并实现回调处理。
  ```
  GameMediaEngine.on('onDeleteRtmChannelPlayerProperties', (result: DeleteRtmChannelPlayerPropertiesResult) =>
      this.onDeleteRtmChannelPlayerProperty(result)
  );
  onDeleteRtmChannelPlayerProperty(result: DeleteRtmChannelPlayerPropertiesResult) {
      // 可根据需求将数据进行处理
  }
  ```

#### 监听频道内玩家属性变更

通过在

GameMediaEngine.on

接口中监听“

onRtmChannelPlayerPropertiesChanged

”事件，可以接收到频道内其他玩家自定义属性的变更通知，并实现回调处理。

```
GameMediaEngine.on('onRtmChannelPlayerPropertiesChanged', (notify: RtmChannelPlayerPropertiesNotify) =>
    this.onRtmChannelPlayerPropertiesChange(notify)
);
onRtmChannelPlayerPropertiesChange(notify: RtmChannelPlayerPropertiesNotify) {
  // 可根据需求将数据进行处理
}
```
