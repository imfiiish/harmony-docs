---
title: "自定义频道属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-channelproperties-harmonyos-0000002338543829
fileName: games-gamemme-channelproperties-harmonyos-0000002338543829
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > HarmonyOS 5.0及以上 > 频道消息"
updated: "2026-10-26 08:59:33"
---
# 自定义频道属性

游戏多媒体实时信令功能支持设置频道自定义属性，例如频道标签、状态等。同时，还支持监听频道自定义属性的变更，及时感知频道属性的修改。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。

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
2. 在EventHandler接口的onSetRtmChannelProperties回调方法中，可以获取频道自定义属性的设置结果。
  ```
  onSetRtmChannelProperties(result: SetRtmChannelPropertiesResult): void {
    console.log(`onSetRtmChannelProperties: channelId = ${result.channelId}`);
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
2. 在EventHandler接口的onGetRtmChannelProperties回调方法中，可以获取频道自定义属性的查询结果。
  ```
  onGetRtmChannelProperties(result: GetRtmChannelPropertiesResult): void {
    console.log(`onGetRtmChannelProperties: channelId = ${result.channelId}`);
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
2. 在EventHandler接口的onDeleteRtmChannelProperties回调方法中，可以获取频道自定义属性的删除结果。
  ```
  onDeleteRtmChannelProperties(result: DeleteRtmChannelPropertiesResult): void {
    console.log(`onDeleteRtmChannelProperties: channelId = ${result.channelId}`);
  }
  ```

#### 监听频道属性变更

在EventHandler接口的

onRtmChannelPropertiesChanged

回调方法中，可以监听频道自定义属性的变更。

```
onRtmChannelPropertiesChanged(result: RtmChannelPropertiesNotify): void {
  console.log(`onRtmChannelPropertiesChanged: channelId = ${result.channelId}`);
}
```
