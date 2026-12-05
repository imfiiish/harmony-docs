---
title: "自定义频道属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-channelproperties-minigame-0000002393227117
fileName: games-gamemme-channelproperties-minigame-0000002393227117
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > JS（小游戏） > 频道消息"
updated: "2026-10-26 08:59:33"
---
# 自定义频道属性

游戏多媒体实时信令功能支持设置频道自定义属性，例如频道标签、状态等。同时，还支持监听频道自定义属性的变更，及时感知频道属性的修改。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例，且初始化参数中isEnableRtm值为true（即RTM为开启状态）。

#### 设置频道属性

1. 调用GameMediaEngine.setRtmChannelProperties方法，设置频道自定义属性。
  ```
  const req: SetRtmChannelPropertiesReq = {
    channelId: 579457***95,
    channelProperties: {"name": "XXX"}
  };
  gameMediaEngine.setRtmChannelProperties(req).catch((error) => {
    // 处理错误信息
  });
  ```
2. 通过在GameMediaEngine.on接口中监听“onSetRtmChannelProperties”事件，可以获取频道自定义属性的设置结果，并实现回调处理。
  ```
  GameMediaEngine.on('onSetRtmChannelProperties', (result: SetRtmChannelPropertiesResult) =>
      this.onSetRtmChannelProperty(result)
  );
  onSetRtmChannelProperty(result: SetRtmChannelPropertiesResult) {
    // 可根据需求将数据进行处理
  }
  ```

#### 查询频道属性

1. 调用GameMediaEngine.getRtmChannelProperties方法，查询频道自定义属性。
  ```
  const req: GetRtmChannelPropertiesReq = {
    channelId: 579457***95,
  };
  gameMediaEngine.getRtmChannelProperties(req).catch((error) => {
    // 处理错误信息
  });
  ```
2. 通过在GameMediaEngine.on接口中监听“onGetRtmChannelProperties”事件，可以获取频道自定义属性的查询结果，并实现回调处理。
  ```
  GameMediaEngine.on('onGetRtmChannelProperties', (result: GetRtmChannelPropertiesResult) =>
      this.onGetRtmChannelProperty(result)
  );
  onGetRtmChannelProperty(result: GetRtmChannelPropertiesResult) {
    // 可根据需求将数据进行处理
  }
  ```

#### 删除频道属性

1. 调用GameMediaEngine.deleteRtmChannelProperties方法，删除频道自定义属性。
  ```
  const req: DeleteRtmChannelPropertiesReq = {
    channelId: 579457***95,
    keys: ["579457***95"],
  }
  gameMediaEngine.deleteRtmChannelProperties(req).catch((error) => {
      // 处理错误信息
  });
  ```
2. 通过在GameMediaEngine.on接口中监听“onDeleteRtmChannelProperties”事件，可以获取频道自定义属性的删除结果，并实现回调处理。
  ```
  GameMediaEngine.on('onDeleteRtmChannelProperties', (result: DeleteRtmChannelPropertiesResult) =>
      this.onDeleteRtmChannelProperty(result)
  );
  onDeleteRtmChannelProperty(result: DeleteRtmChannelPropertiesResult) {
      // 可根据需求将数据进行处理
  }
  ```

#### 监听频道属性变更

通过在

GameMediaEngine.on

接口中监听“

onRtmChannelPropertiesChanged

”事件，可以监听频道自定义属性的变更，并实现回调处理。

```
GameMediaEngine.on('onRtmChannelPropertiesChanged', (notify: RtmChannelPropertiesNotify) =>
    this.onRtmChannelPropertiesChange(notify)
);
onRtmChannelPropertiesChange(notify: RtmChannelPropertiesNotify) {
  // 可根据需求将数据进行处理
}
```
