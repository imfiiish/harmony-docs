---
title: "GameMediaEngine"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-minigame-0000002392643589
fileName: gamemme-gamemediaengine-minigame-0000002392643589
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏）"
updated: "2026-10-26 08:59:35"
---
# GameMediaEngine

| Class Info |
| --- |
| export class GameMediaEngine implements IGameMediaEngine 游戏多媒体对象。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| Promise<GameMediaEngine> | [create](#section366172114616)(options: [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-minigame-0000002359123496)) 创建游戏多媒体对象。 |
| Promise<void> | [destroy](#section36632216465)() 销毁游戏多媒体对象。 |
| Promise<void> | [startRecordAudioMsg](#section415117411091)() 开始录制语音消息。 |
| Promise<void> | [stopRecordAudioMsg](#section17819104310917)() 停止录制语音消息。 |
| Promise<void> | [uploadAudioMsgFile](#section66813455911)(filePath: string, msTimeout: number) 上传语音消息文件。 |
| Promise<void> | [playAudioMsg](#section1972154910919)(filePath: string) 播放语音消息。 |
| Promise<void> | [stopPlayAudioMsg](#section1223514518912)() 停止播放语音消息。 |
| Promise<void> | [startDetectAudioFile](#section10269141985816)(fileId: string) 风控送检语音消息文件。 |
| Promise<void> | [startAudioMessageToText](#section17522142117169)(fileId: string, languageCode: string) 语音消息转文本。 |
| string | [getVersion](#section115905243591)() 获取游戏多媒体服务SDK版本。 |
| void | [on](#section1487511413163)(event: [EventName](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventname-minigame-0000002392723465), handler: typeof CallbackFunction) 注册事件回调接口。 |
| Promise<void> | [subscribeRtmChannel](#section5231817151019)(req: [SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelreq-minigame-0000002359123504)) 订阅频道。 |
| Promise<void> | [unSubscribeRtmChannel](#section33663615175)(req: [UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelreq-minigame-0000002358963608)) 取消订阅RTM频道。 |
| Promise<string> | [publishRtmPeerMessage](#section626619454195)(req: [PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessagereq-minigame-0000002392723477)) 发送RTM点对点消息。 |
| Promise<string> | [publishRtmChannelMessage](#section19181114121418)(req: [PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessagereq-minigame-0000002392643613)) 发布RTM频道消息。 |
| Promise<void> | [setRtmChannelPlayerProperties](#section172701632195318)(req: [SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-minigame-0000002359123516)) 设置RTM频道内玩家自定义属性。 |
| Promise<void> | [getRtmChannelPlayerProperties](#section687712538537)(req: [GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-minigame-0000002358963620)) 查询RTM频道内玩家自定义属性。 |
| Promise<void> | [deleteRtmChannelPlayerProperties](#section381417715410)(req: [DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-minigame-0000002359123520)) 删除RTM频道内玩家自定义属性。 |
| Promise<void> | [setRtmChannelProperties](#section168610195543)(req: [SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-minigame-0000002359123524)) 设置RTM频道自定义属性。 |
| Promise<void> | [getRtmChannelProperties](#section198061235105412)(req: [GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-minigame-0000002358963628)) 查询RTM频道自定义属性。 |
| Promise<void> | [deleteRtmChannelProperties](#section1727044935412)(req: [DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-minigame-0000002359123528)) 删除RTM频道自定义属性。 |
| Promise<[GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-minigame-0000002392643649)> | [getRtmSubscribedChannelInfo](#section78665154216)() 查询已订阅RTM频道信息。 |
| Promise<void> | [getRtmChannelInfo](#section18268174772317)(req: [GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-minigame-0000002359123536)) 查询RTM频道信息。 |
| Promise<void> | [getRtmChannelHistoryMessages](#section159991595542)(req: [GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-minigame-0000002392723509)) 查询RTM频道历史消息。 |

#### Methods

#### create

| Method |
| --- |
| create(options: [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-minigame-0000002359123496)): Promise<GameMediaEngine> 创建游戏多媒体对象。 |

**Parameters**

| Name | Description |
| --- | --- |
| options | 多媒体对象创建参数。 |

Return

| Type | Description |
| --- | --- |
| Promise<GameMediaEngine> | 创建的游戏多媒体对象。 |

**Sample Code**

```
const options: EngineCreateParams = {
  openId: '123',
  audioId: 'demo'，
  appId: '1230987',
  clientId: '1a2b3c**4d5e6f',
  clientSecret: 'a0b9c8***d7e6f5',
  cpAccessToken: '1qa2ws***3zx3dc',
  apiKey: 'DAE***wnKd'
};
const gameMediaEngine = await GameMediaEngine.create(options);
```

#### destroy

| Method |
| --- |
| destroy(): Promise<void> 销毁游戏多媒体对象。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
gameMediaEngine.destroy().then(() => {
  // 对象销毁成功
})
```

#### startRecordAudioMsg

| Method |
| --- |
| startRecordAudioMsg(): Promise<void> 开始录制语音消息。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
gameMediaEngine.startRecordAudioMsg();
```

#### stopRecordAudioMsg

| Method |
| --- |
| stopRecordAudioMsg(): Promise<void> 停止录制语音消息。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
gameMediaEngine.stopRecordAudioMsg();
```

#### uploadAudioMsgFile

| Method |
| --- |
| uploadAudioMsgFile(filePath: string, msTimeout: number): Promise<void> 上传语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 录音文件地址。 |
| msTimeout | 上传超时时间，单位：毫秒，取值范围[3000, 7000]。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
gameMediaEngine.uploadAudioMsgFile('xxxxx', 5000);
```

#### playAudioMsg

| Method |
| --- |
| playAudioMsg(filePath: string): Promise<void> 播放语音消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 文件地址。 如选择本地播放，则使用语音消息文件的本地路径（filePath）。如选择远程播放，则使用语音消息文件上传后生成的文件ID（fileId）。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
gameMediaEngine.playAudioMsg('xxxx');
```

#### stopPlayAudioMsg

| Method |
| --- |
| stopPlayAudioMsg(): Promise<void> 停止播放语音消息。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
gameMediaEngine.stopPlayAudioMsg();
```

#### startDetectAudioFile

| Method |
| --- |
| startDetectAudioFile(fileId: string): Promise<void> 开始风控送检语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 语音消息音频文件ID。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
gameMediaEngine.startDetectAudioFile(fileId); // fileId: 文件ID
```

#### startAudioMessageToText

| Method |
| --- |
| startAudioMessageToText(fileId: string, languageCode: string): Promise<void> 语音消息转文本。 |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 语音消息音频文件ID，[uploadAudioMsgFile](#section66813455911)上传接口返回的文件ID。 |
| languageCode | 音频语言编码，支持zh和en-US两种。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
gameMediaEngine.startAudioMessageToText(fileId, languageCode); // fileId: 文件ID
```

#### getVersion

| Method |
| --- |
| public static getVersion(): string 获取游戏多媒体服务SDK版本号。 |

**Return**

| Type | Description |
| --- | --- |
| string | 游戏多媒体服务SDK版本号。 |

**Sample Code**

```
const version = GameMediaEngine.getVersion()
```

#### on

| Method |
| --- |
| public static on(event: [EventName](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventname-minigame-0000002392723465), handler: typeof CallbackFunction): void 注册事件回调接口。 |

**Parameters**

| Name | Description |
| --- | --- |
| event | 回调事件名称，取值具体请参见[EventName](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventname-minigame-0000002392723465)。 |
| handler | 回调函数，取值具体请参见各EventName下**Callback Parameters**。 |

**Sample Code**

```
GameMediaEngine.on('destroyEngine', () => {
  // 注册事件的回调处理
});
```

#### subscribeRtmChannel

| Method |
| --- |
| subscribeRtmChannel(req: SubscribeRtmChannelReq): Promise<void> 订阅频道。 |

**Parameters**

| Name | Description |
| --- | --- |
| [SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelreq-minigame-0000002359123504) | 订阅频道请求对象。 |

**Sample Code**

```
const req: SubscribeRtmChannelReq = {
  channelId: 579457***95,
  playerProperties: {"name": "xxxx", "age": "22"},
};
gameMediaEngine.subscribeRtmChannel(req).catch((error) => {
    // 处理错误信息
});
```

#### unSubscribeRtmChannel

| Method |
| --- |
| unSubscribeRtmChannel(req: UnSubscribeRtmChannelReq): Promise<void> 取消订阅频道。 |

**Parameters**

| Name | Description |
| --- | --- |
| [UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelreq-minigame-0000002358963608) | 取消订阅频道请求对象。 |

**Sample Code**

```
const req: UnSubscribeRtmChannelReq = {
  channelId: xxxxx,
};
gameMediaEngine.unSubscribeRtmChannel(req).catch((error) => {
    // 处理错误信息
});
```

#### publishRtmPeerMessage

| Method |
| --- |
| publishRtmPeerMessage(req: PublishRtmPeerMessageReq): Promise<string> 发送RTM点对点消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| [PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessagereq-minigame-0000002392723477) | 发送RTM点对点消息请求对象。 |

Return

| Type | Description |
| --- | --- |
| string | 客户端消息的唯一标识。 |

**Sample Code**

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

#### publishRtmChannelMessage

| Method |
| --- |
| publishRtmChannelMessage(req: PublishRtmChannelMessageReq): Promise<string> 发布RTM频道消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| [PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessagereq-minigame-0000002392643613) | 发布RTM频道消息请求对象。 |

Return

| Type | Description |
| --- | --- |
| string | 客户端消息的唯一标识。 |

**Sample Code**

```
const req: PublishRtmChannelMessageReq = {
  channelId: 125323*556,
  messageType: 1,  // 消息类型：1表示文本,2表示二进制
  message: xxxxx,
  receivers: [xxxx, xxxx],
};
gameMediaEngine.publishRtmChannelMessage(req).then((clientMsgId) => {
   // 返回clientMsgId和频道消息绑定
}).catch((error) => {
   // 处理错误信息
});
```

#### setRtmChannelPlayerProperties

| Method |
| --- |
| setRtmChannelPlayerProperties(req: SetRtmChannelPlayerPropertiesReq): Promise<void> 设置RTM频道内玩家自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| [SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-minigame-0000002359123516) | 设置RTM频道内玩家自定义属性请求对象。 |

**Sample Code**

```
const req: SetRtmChannelPlayerPropertiesReq = {
  channelId: 579457***95,
  playerProperties: {"name": "XXX"}
};
gameMediaEngine.setRtmChannelPlayerProperties(req).catch((error) => {
  // 处理错误信息
});
```

#### getRtmChannelPlayerProperties

| Method |
| --- |
| getRtmChannelPlayerProperties(req: GetRtmChannelPlayerPropertiesReq): Promise<void> 查询RTM频道内玩家自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| [GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-minigame-0000002358963620) | 查询RTM频道内玩家自定义属性请求对象。 |

**Sample Code**

```
const req: GetRtmChannelPlayerPropertiesReq = {
  channelId: 579457***95,
  openIds: ["579457***95", "579457***96"]
};
gameMediaEngine.getRtmChannelPlayerProperties(req).catch((error) => {
  // 处理错误信息
});
```

#### deleteRtmChannelPlayerProperties

| Method |
| --- |
| deleteRtmChannelPlayerProperties(req: DeleteRtmChannelPlayerPropertiesReq): Promise<void> 删除RTM频道内玩家自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| [DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-minigame-0000002359123520) | 删除RTM频道内玩家自定义属性请求对象。 |

**Sample Code**

```
const req: DeleteRtmChannelPlayerPropertiesReq = {
  channelId: 579457***95,
  keys: ["579457***95"],
}
gameMediaEngine.deleteRtmChannelPlayerProperties(req).catch((error) => {
    // 处理错误信息
});
```

#### setRtmChannelProperties

| Method |
| --- |
| setRtmChannelProperties(req: SetRtmChannelPropertiesReq): Promise<void> 设置RTM频道自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| [SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-minigame-0000002359123524) | 设置RTM频道自定义属性请求对象。 |

**Sample Code**

```
const req: SetRtmChannelPropertiesReq = {
  channelId: 579457***95,
  channelProperties: {"name": "XXX"}
};
gameMediaEngine.setRtmChannelProperties(req).catch((error) => {
  // 处理错误信息
});
```

#### getRtmChannelProperties

| Method |
| --- |
| getRtmChannelProperties(req: GetRtmChannelPropertiesReq): Promise<void> 查询RTM频道自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| [GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-minigame-0000002358963628) | 查询RTM频道自定义属性请求对象。 |

**Sample Code**

```
const req: GetRtmChannelPropertiesReq = {
  channelId: 579457***95,
};
gameMediaEngine.getRtmChannelProperties(req).catch((error) => {
  // 处理错误信息
});
```

#### deleteRtmChannelProperties

| Method |
| --- |
| deleteRtmChannelProperties(req: DeleteRtmChannelPropertiesReq): Promise<void> 删除RTM频道自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| [DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-minigame-0000002359123528) | 删除RTM频道自定义属性请求对象。 |

**Sample Code**

```
const req: DeleteRtmChannelPropertiesReq = {
  channelId: 579457***95,
  keys: ["579457***95"],
}
gameMediaEngine.deleteRtmChannelProperties(req).catch((error) => {
    // 处理错误信息
});
```

#### getRtmSubscribedChannelInfo

| Method |
| --- |
| getRtmSubscribedChannelInfo(): Promise<GetRtmSubscribedChannelInfoResult> 查询已订阅的RTM频道信息。 |

Return

| Type | Description |
| --- | --- |
| Promise<[GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-minigame-0000002392643649)> | 已订阅的RTM频道信息。 |

**Sample Code**

```
gameMediaEngine.getRtmSubscribedChannelInfo().then((result) => {
         // 可根据需求将数据进行处理
});
```

#### getRtmChannelInfo

| Method |
| --- |
| getRtmChannelInfo(req: GetRtmChannelInfoReq): Promise<void> 查询RTM频道信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| GetRtmChannelInfoReq | 查询RTM频道信息请求对象。 |

**Sample Code**

```
const req: GetRtmChannelInfoReq = {
  channelId: xxxxx,
  isReturnMembers: true,
};
gameMediaEngine.getRtmChannelInfo(req).catch((error) => {
    // 处理错误信息
});
```

#### getRtmChannelHistoryMessages

| Method |
| --- |
| getRtmChannelHistoryMessages(req: GetRtmChannelHistoryMessagesReq): Promise<void> 查询RTM频道历史消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| [GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-minigame-0000002392723509) | 查询RTM频道历史消息请求对象。 |

**Sample Code**

```
const req: GetRtmChannelHistoryMessagesReq = {
  channelId: 579457***95,
  startTime: 1698996223000,
  count: 10
};
gameMediaEngine.getRtmChannelHistoryMessages(req).catch((error) => {
  // 处理错误信息
});
```
