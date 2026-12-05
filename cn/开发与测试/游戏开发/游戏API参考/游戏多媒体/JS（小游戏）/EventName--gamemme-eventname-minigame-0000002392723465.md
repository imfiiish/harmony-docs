---
title: "EventName"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventname-minigame-0000002392723465
fileName: gamemme-eventname-minigame-0000002392723465
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏）"
updated: "2026-10-26 08:59:35"
---
# EventName

| Enum Info |
| --- |
| export type EventName 回调事件名。 |

#### Enum Summary

| Enum | Description |
| --- | --- |
| [destroyEngine](#section62851139650) | 引擎销毁回调事件。 |
| [onRecordAudioMsg](#section1153116161013) | 语音消息录制回调事件。 |
| [onUploadAudioMsgFile](#section7757652199) | 语音消息上传结果回调事件。 |
| [onPlayAudioMsg](#section175371138491) | 语音消息播放回调事件。 |
| [onStartDetectAudioFile](#section5506102220487) | 语音消息风控送检回调事件。 |
| [onAudioMessageToText](#section821715399511) | 语音消息转文本回调事件。 |
| [onRtmConnectionChanged](#section879010390325) | RTM连接状态变化回调事件。 |
| [onSubscribeRtmChannel](#section1771011335346) | 订阅RTM频道回调事件。 |
| [onUnSubscribeRtmChannel](#section19299059123511) | 取消订阅RTM频道回调事件。 |
| [onPublishRtmPeerMessage](#section497625317417) | 发送RTM点对点消息回调事件。 |
| [onReceiveRtmPeerMessage](#section5337113718429) | 接收RTM点对点消息回调事件。 |
| [onPublishRtmChannelMessage](#section754881415376) | 发布RTM频道消息回调事件。 |
| [onReceiveRtmChannelMessage](#section99101214124013) | 接收RTM频道消息回调事件。 |
| [onGetRtmChannelInfo](#section16842833164314) | 查询RTM频道信息回调事件。 |
| [onSetRtmChannelPlayerProperties](#section3866193444319) | 设置RTM频道内玩家自定义属性回调事件。 |
| [onGetRtmChannelPlayerProperties](#section186431593436) | 查询RTM频道内玩家自定义属性回调事件。 |
| [onDeleteRtmChannelPlayerProperties](#section20524112254413) | 删除RTM频道内玩家自定义属性回调事件。 |
| [onSetRtmChannelProperties](#section168445124413) | 设置RTM频道自定义属性回调事件。 |
| [onGetRtmChannelProperties](#section19228258114419) | 查询RTM频道自定义属性回调事件。 |
| [onDeleteRtmChannelProperties](#section4292114114517) | 删除RTM频道自定义属性回调事件。 |
| [onRtmChannelPlayerPropertiesChanged](#section3980184910454) | RTM频道内玩家属性变更通知。 |
| [onRtmChannelPropertiesChanged](#section025213474619) | RTM频道属性变更通知。 |
| [onGetRtmChannelHistoryMessages](#section248618324451) | 查询RTM频道历史消息回调事件。 |

#### Enum

#### destroyEngine

| Event |
| --- |
| GameMediaEngine.on("destroyEngine", handler) 引擎销毁回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| code | number | [返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652#section7001115218)。 |
| msg | string | 返回信息。 |

Sample Code

```
GameMediaEngine.on("destroyEngine", (code: number, msg: string) => this.destroyEngine());
private destroyEngine(code: number, msg: string) {
    // 资源清理
}
```

#### onRecordAudioMsg

| Event |
| --- |
| GameMediaEngine.on("onRecordAudioMsg", handler) 语音消息录制回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| filePath | string | 音频文件路径。 |
| code | number | [返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652#section7001115218)。 |
| msg | string | 返回信息。 |
| duration | number | 音频文件时长，单位：毫秒。 |
| size | number | 音频文件大小，单位：字节。 |

Sample Code

```
GameMediaEngine.on("onRecordAudioMsg", (filePath: string, code: number, msg: string, duration: number, size: number) =>   this.onRecordAudioMsg(filePath, code, msg, duration, size));
onRecordAudioMsg(filePath: string, code: number, msg: string, duration: number, size: number) {
   // 可根据需求将数据进行处理
}
```

#### onUploadAudioMsgFile

| Event |
| --- |
| GameMediaEngine.on("onUploadAudioMsgFile", handler) 语音消息上传结果回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| filePath | string | 音频文件路径。 |
| fileId | string | 音频文件ID。 |
| code | number | [返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652#section7001115218)。 |
| msg | string | 返回信息。 |

Sample Code

```
GameMediaEngine.on("onUploadAudioMsgFile", (filePath: string, fileId: string, code: number, msg: string) => this.onUploadAudioMsgFile(filePath, fileId, code, msg));
onUploadAudioMsgFile(filePath: string, fileId: string, code: number, msg: string) {
    if (code === 0) {
        // 上传成功
    }
}
```

#### onPlayAudioMsg

| Event |
| --- |
| GameMediaEngine.on("onPlayAudioMsg", handler) 语音消息播放回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| filePath | string | 音频文件路径。 |
| fileId | string | 音频文件ID。 |
| code | number | [返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652#section7001115218)。 |
| msg | string | 返回信息。 |

Sample Code

```
GameMediaEngine.on("onPlayAudioMsg", (filePath: string, code: number, msg: string) =>
    this.onPlayAudioMsg(filePath, code, msg));
onPlayAudioMsg(filePath: string, code: number, msg: string) {
    // 可根据需求将数据进行处理
}
```

#### onStartDetectAudioFile

| Event |
| --- |
| GameMediaEngine.on("onStartDetectAudioFile", handler) 语音消息风控送检回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| fileId | string | 音频文件ID。 |
| code | number | [返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652#section7001115218)。 |
| msg | string | 返回信息。 |

Sample Code

```
GameMediaEngine.on("onStartDetectAudioFile", (fileId: string, code: number, msg: string) =>   {
   console.log('onStartDetectAudioFile : code=' + code + ', msg=' + msg);
})
```

#### onAudioMessageToText

| Event |
| --- |
| GameMediaEngine.on("onAudioMessageToText", handler) 语音消息转文本回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| code | number | [返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652#section7001115218)。 |
| msg | string | 返回信息。 |
| text | string | 语音消息转化的文本内容。 |
| fileId | string | 语音消息音频文件ID。 |

Sample Code

```
GameMediaEngine.on("onAudioMessageToText", (code: number, msg: string, text: string, fileId: string) =>   {
   console.log('onAudioMessageToText: code=' + code + ', msg=' + msg + ', text=' + text);
})
```

#### onRtmConnectionChanged

| Event |
| --- |
| GameMediaEngine.on("onRtmConnectionChanged", handler) RTM连接状态变化回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| notify | [RtmConnectionChangedNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-rtmconnectionchangednotify-minigame-0000002358963604) | RTM连接状态变化回调通知。 |

Sample Code

```
GameMediaEngine.on('onRtmConnectionChanged', (notify: RtmConnectionChangedNotify) =>
  this.onRtmConnectionChanged(notify);
);
onRtmConnectionChanged(notify: RtmConnectionChangedNotify) {
         // 可根据需求将数据进行处理
}
```

#### onSubscribeRtmChannel

| Event |
| --- |
| GameMediaEngine.on("onSubscribeRtmChannel", handler) 订阅RTM频道回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [SubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelresult-minigame-0000002392723473) | 订阅RTM频道回调结果。 |

Sample Code

```
GameMediaEngine.on('onSubscribeRtmChannel', (result: SubscribeRtmChannelResult) =>
  this.onSubscribeRtmChannel(result);
);
onSubscribeRtmChannel(result: SubscribeRtmChannelResult) {
       // 可根据需求将数据进行处理
}
```

#### onUnSubscribeRtmChannel

| Event |
| --- |
| GameMediaEngine.on("onUnSubscribeRtmChannel", handler) 取消订阅RTM频道回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [UnSubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelresult-minigame-0000002392643609) | 取消订阅RTM频道回调结果。 |

Sample Code

```
GameMediaEngine.on('onUnSubscribeRtmChannel', (result: UnSubscribeRtmChannelResult) =>
  this.onUnSubscribeRtmChannel(result);
);
onUnSubscribeRtmChannel(result: UnSubscribeRtmChannelResult) {
       // 可根据需求将数据进行处理
}
```

#### onPublishRtmPeerMessage

| Event |
| --- |
| GameMediaEngine.on("onPublishRtmPeerMessage", handler) 发送RTM点对点消息回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [PublishRtmPeerMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessageresult-minigame-0000002358963612) | 发送RTM点对点消息回调结果。 |

Sample Code

```
GameMediaEngine.on('onPublishRtmPeerMessage', (result: PublishRtmPeerMessageResult) =>
  this.onPublishRtmPeerMessage(result),
);
onPublishRtmPeerMessage(result: PublishRtmPeerMessageResult) {
    // 可根据需求将数据进行处理
}
```

#### onReceiveRtmPeerMessage

| Event |
| --- |
| GameMediaEngine.on("onReceiveRtmPeerMessage", handler) 接收RTM点对点消息回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [ReceiveRtmPeerMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmpeermessagenotify-minigame-0000002392723481) | 接收RTM点对点消息回调结果。 |

Sample Code

```
GameMediaEngine.on('onReceiveRtmPeerMessage', (notify: ReceiveRtmPeerMessageNotify) =>
  this.onReceiveRtmPeerMessage(notify),
);
onReceiveRtmPeerMessage(notify: ReceiveRtmPeerMessageNotify) {
       // 可根据需求将数据进行处理
}
```

#### onPublishRtmChannelMessage

| Event |
| --- |
| GameMediaEngine.on("onPublishRtmChannelMessage", handler) 发布RTM频道消息回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [PublishRtmChannelMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessageresult-minigame-0000002359123512) | 发布RTM频道消息回调结果。 |

Sample Code

```
GameMediaEngine.on('onPublishRtmChannelMessage', (result: PublishRtmChannelMessageResult) =>
  this.onPublishRtmChannelMessage(result);
);
onPublishRtmChannelMessage(result: PublishRtmChannelMessageResult) {
         // 可根据需求将数据进行处理
}
```

#### onReceiveRtmChannelMessage

| Event |
| --- |
| GameMediaEngine.on("onReceiveRtmChannelMessage", handler) 接收RTM频道消息回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| notify | [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmchannelmessagenotify-minigame-0000002358963616) | 接收RTM频道消息回调通知。 |

Sample Code

```
GameMediaEngine.on('onReceiveRtmChannelMessage', (notify: ReceiveRtmChannelMessageNotify) =>
  this.onReceiveRtmChannelMessage(notify);
);
onReceiveRtmChannelMessage(notify: ReceiveRtmChannelMessageNotify) {
         // 可根据需求将数据进行处理
}
```

#### onGetRtmChannelInfo

| Event |
| --- |
| GameMediaEngine.on("onGetRtmChannelInfo", handler) 查询RTM频道信息回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [GetRtmChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-minigame-0000002392723505) | 查询RTM频道信息回调结果。 |

Sample Code

```
GameMediaEngine.on('onGetRtmChannelInfo', (result: GetRtmChannelInfoResult) => 
  this.onGetRtmChannelInfo(result);
);
onGetRtmChannelInfo(result: GetRtmChannelInfoResult) {
     // 可根据需求将数据进行处理
}
```

#### onSetRtmChannelPlayerProperties

| Event |
| --- |
| GameMediaEngine.on("onSetRtmChannelPlayerProperties", handler) 设置RTM频道内玩家自定义属性回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [SetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesresult-minigame-0000002392723489) | 设置RTM频道内玩家自定义属性回调结果。 |

**Sample Code**

```
GameMediaEngine.on('onSetRtmChannelPlayerProperties', (result: SetRtmChannelPlayerPropertiesResult) =>
    this.onSetRtmChannelPlayerProperty(result)
);
onSetRtmChannelPlayerProperty(result: SetRtmChannelPlayerPropertiesResult) {
  // 可根据需求将数据进行处理
}
```

#### onGetRtmChannelPlayerProperties

| Event |
| --- |
| GameMediaEngine.on("onGetRtmChannelPlayerProperties", handler) 查询RTM频道内玩家自定义属性回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [GetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-minigame-0000002392643621) | 查询RTM频道内玩家自定义属性回调结果。 |

**Sample Code**

```
GameMediaEngine.on('onGetRtmChannelPlayerProperties', (result: GetRtmChannelPlayerPropertiesResult) =>
    this.onGetRtmChannelPlayerProperty(result)
);
onGetRtmChannelPlayerProperty(result: GetRtmChannelPlayerPropertiesResult) {
     // 可根据需求将数据进行处理
}
```

#### onDeleteRtmChannelPlayerProperties

| Event |
| --- |
| GameMediaEngine.on("onDeleteRtmChannelPlayerProperties", handler) 删除RTM频道内玩家自定义属性回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [DeleteRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesresult-minigame-0000002392723493) | 删除RTM频道内玩家自定义属性回调结果。 |

**Sample Code**

```
GameMediaEngine.on('onDeleteRtmChannelPlayerProperties', (result: DeleteRtmChannelPlayerPropertiesResult) =>
    this.onDeleteRtmChannelPlayerProperty(result)
);
onDeleteRtmChannelPlayerProperty(result: DeleteRtmChannelPlayerPropertiesResult) {
    // 可根据需求将数据进行处理
}
```

#### onSetRtmChannelProperties

| Event |
| --- |
| GameMediaEngine.on("onSetRtmChannelProperties", handler) 设置RTM频道自定义属性回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [SetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesresult-minigame-0000002392723497) | 设置RTM频道自定义属性回调结果。 |

**Sample Code**

```
GameMediaEngine.on('onSetRtmChannelProperties', (result: SetRtmChannelPropertiesResult) =>
    this.onSetRtmChannelProperty(result)
);
onSetRtmChannelProperty(result: SetRtmChannelPropertiesResult) {
  // 可根据需求将数据进行处理
}
```

#### onGetRtmChannelProperties

| Event |
| --- |
| GameMediaEngine.on("onGetRtmChannelProperties", handler) 查询RTM频道自定义属性回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [GetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-minigame-0000002392643633) | 查询RTM频道自定义属性回调结果。 |

**Sample Code**

```
GameMediaEngine.on('onGetRtmChannelProperties', (result: GetRtmChannelPropertiesResult) =>
    this.onGetRtmChannelProperty(result)
);
onGetRtmChannelProperty(result: GetRtmChannelPropertiesResult) {
  // 可根据需求将数据进行处理
}
```

#### onDeleteRtmChannelProperties

| Event |
| --- |
| GameMediaEngine.on("onDeleteRtmChannelProperties", handler) 删除RTM频道自定义属性回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [DeleteRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesresult-minigame-0000002392723501) | 删除RTM频道自定义属性回调结果。 |

**Sample Code**

```
GameMediaEngine.on('onDeleteRtmChannelProperties', (result: DeleteRtmChannelPropertiesResult) =>
    this.onDeleteRtmChannelProperty(result)
);
onDeleteRtmChannelProperty(result: DeleteRtmChannelPropertiesResult) {
    // 可根据需求将数据进行处理
}
```

#### onRtmChannelPlayerPropertiesChanged

| Event |
| --- |
| GameMediaEngine.on("onRtmChannelPlayerPropertiesChanged", handler) RTM频道内玩家自定义属性变更通知。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| notify | [RtmChannelPlayerPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelplayerpropertiesnotify-minigame-0000002358963624) | RTM频道内玩家自定义属性变更通知。 |

Sample Code

```
GameMediaEngine.on('onRtmChannelPlayerPropertiesChanged', (notify: RtmChannelPlayerPropertiesNotify) =>
    this.onRtmChannelPlayerPropertiesChange(notify)
);
onRtmChannelPlayerPropertiesChange(notify: RtmChannelPlayerPropertiesNotify) {
     // 可根据需求将数据进行处理
}
```

#### onRtmChannelPropertiesChanged

| Event |
| --- |
| GameMediaEngine.on("onRtmChannelPropertiesChanged", handler) RTM频道自定义属性变更通知。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| notify | [RtmChannelPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelpropertiesnotify-minigame-0000002358963632) | RTM频道自定义属性变更通知。 |

**Sample Code**

```
GameMediaEngine.on('onRtmChannelPropertiesChanged', (notify: RtmChannelPropertiesNotify) =>
    this.onRtmChannelPropertiesChange(notify)
);
onRtmChannelPropertiesChange(notify: RtmChannelPropertiesNotify) {
  // 可根据需求将数据进行处理
}
```

#### onGetRtmChannelHistoryMessages

| Event |
| --- |
| GameMediaEngine.on("onGetRtmChannelHistoryMessages", handler) 查询RTM频道历史消息回调事件。 |

**Callback Parameters**

| Name | Type | Description |
| --- | --- | --- |
| result | [GetRtmChannelHistoryMessagesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-minigame-0000002358963640) | 查询RTM频道历史消息回调结果。 |

Sample Code

```
GameMediaEngine.on('onGetRtmChannelHistoryMessages', (result: GetRtmChannelHistoryMessagesResult) =>
  this.onGetRtmChannelHistoryMessage(result)
);
onGetRtmChannelHistoryMessage(result: GetRtmChannelHistoryMessagesResult) {
     // 可根据需求将数据进行处理
}
```
