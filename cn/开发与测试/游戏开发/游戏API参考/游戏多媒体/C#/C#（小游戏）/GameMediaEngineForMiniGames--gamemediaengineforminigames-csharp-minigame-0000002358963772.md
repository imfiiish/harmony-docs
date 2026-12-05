---
title: "GameMediaEngineForMiniGames"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemediaengineforminigames-csharp-minigame-0000002358963772
fileName: gamemediaengineforminigames-csharp-minigame-0000002358963772
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏）"
updated: "2026-10-26 08:59:36"
---
# GameMediaEngineForMiniGames

| Class Info |
| --- |
| public abstract class GameMediaEngineForMiniGames 游戏多媒体实例。 说明： GameMediaEngineForMiniGames类的命名空间为GMME.MiniGames。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [GetInstance](#section1515222884713)() 游戏多媒体实例构造方法。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| public void | [Create](#section8688204817219)([EngineCreateParamsForMiniGames](https://developer.huawei.com/consumer/cn/doc/doccenter-games/enginecreateparamsforminigames-csharp-minigame-0000002358963776) engineParams, [IGameMMEEventHandlerForMiniGames](https://developer.huawei.com/consumer/cn/doc/doccenter-games/igamemmeeventhandlerforminigames-csharp-minigame-0000002392643789) callBackHandler) 创建游戏多媒体实例。 |
| public void | [Destroy](#section133755208521)() 销毁游戏多媒体实例。 |
| public void | [StartRecordAudioMsg](#section18293153123)() 开始录制语音消息。 |
| public void | [StopRecordAudioMsg](#section35015551314)() 停止录制语音消息。 |
| public void | [UploadAudioMsgFile](#section1666356111311)(string filePath, int msTimeOut) 上传语音消息文件。 |
| public void | [PlayAudioMsg](#section9331558101320)(string filePath) 播放语音消息。 |
| public void | [StopPlayAudioMsg](#section11212659141311)() 停止播放语音消息。 |
| public void | [StartDetectAudioFile](#section914238412)(string fileId) 风控送检语音消息文件。 |
| public void | [StartAudioMessageToText](#section17566759124817)(string fileId, string languageCode) 语音消息转文本。 |
| public void | [SubscribeRtmChannel](#section9138144810551)([SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/subscribertmchannelreq-csharp-minigame-0000002392643805) req) 订阅RTM频道。 |
| public void | [UnSubscribeRtmChannel](#section531111615562)([UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/unsubscribertmchannelreq-csharp-minigame-0000002392723657) req) 取消订阅RTM频道。 |
| public void | [PublishRtmPeerMessage](#section288918481583)([PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessagereq-csharp-minigame-0000002359123684) req) 发布RTM点对点消息。 |
| public void | [PublishRtmChannelMessage](#section19903171145818)([PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessagereq-csharp-minigame-0000002358963792) req) 发布RTM频道消息。 |
| public void | [SetRtmChannelPlayerProperties](#section1248173165919)([SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-csharp-minigame-0000002392643829) req) 设置RTM频道内玩家自定义属性。 |
| public void | [GetRtmChannelPlayerProperties](#section1985625020593)([GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-csharp-minigame-0000002392723677) req) 查询RTM频道内玩家自定义属性。 |
| public void | [DeleteRtmChannelPlayerProperties](#section588113271107)([DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-csh-mini-0000002392643833) req) 删除RTM频道内玩家自定义属性。 |
| public void | [SetRtmChannelProperties](#section17441854005)([SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-csharp-minigame-0000002392643837) req) 设置RTM频道自定义属性。 |
| public void | [GetRtmChannelProperties](#section239317269112)([GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-csharp-minigame-0000002392723689) req) 查询RTM频道自定义属性。 |
| public void | [DeleteRtmChannelProperties](#section16880155412115)([DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-csharp-minigame-0000002392643841) req) 删除RTM频道自定义属性。 |
| public void | [GetRtmSubscribedChannelInfo](#section74162538569)() 查询已订阅的RTM频道列表信息。 |
| public void | [GetRtmChannelInfo](#section7319193618574)([GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-csharp-minigame-0000002392643845) req) 查询RTM频道信息。 |
| public void | [GetRtmChannelHistoryMessages](#section1555312229214)([GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-csharp-minigame-0000002359123716) req) 查询RTM频道历史消息。 |

#### Constructors

#### GetInstance

| Constructor Name And Description |
| --- |
| public static GMMEEngine GetInstance() 游戏多媒体实例构造方法。 |

#### Methods

#### Create

| Method |
| --- |
| public void Create([EngineCreateParamsForMiniGames](https://developer.huawei.com/consumer/cn/doc/doccenter-games/enginecreateparamsforminigames-csharp-minigame-0000002358963776) engineParams, [IGameMMEEventHandlerForMiniGames](https://developer.huawei.com/consumer/cn/doc/doccenter-games/igamemmeeventhandlerforminigames-csharp-minigame-0000002392643789) callBackHandler) 创建游戏多媒体实例。 |

**paramter**

| Name | Description |
| --- | --- |
| engineParams | 用户创建实例参数。 |
| callBackHandler | 事件回调。 |

**Sample Code**

```
EngineCreateParamsForMiniGames engineParams = new EngineCreateParamsForMiniGames();
engineParams.OpenId = openId;
engineParams.ClientId = clientId;
engineParams.ClientSecret = clientSecret;
engineParams.AppId = appId;
engineParams.ApiKey = apiKey;
engineParams.CpAccessToken = cpAccessToken;
GameMediaEngineForMiniGames.GetInstance().Create(engineParams, new GMMECallbackHandler());
GameMediaEngineForMiniGames engine = GameMediaEngineForMiniGames.GetInstance();
```

#### Destroy

| Method |
| --- |
| public void Destroy() 销毁游戏多媒体实例。 |

**Sample Code**

```
engine.Destroy();
```

#### StartRecordAudioMsg

| Method |
| --- |
| public abstract void StartRecordAudioMsg() 开始录制语音消息。 |

**Sample Code**

```
engine.StartRecordAudioMsg();
```

#### StopRecordAudioMsg

| Method |
| --- |
| public void StopRecordAudioMsg() 停止录制语音消息。 |

**Sample Code**

```
engine.StopRecordAudioMsg();
```

#### UploadAudioMsgFile

| Method |
| --- |
| public void UploadAudioMsgFile(string filePath, int msTimeOut) 上传语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 语音文件的待上传路径。 |
| msTimeOut | 超时时间，单位：毫秒，取值范围[3000, 7000]。 |

**Sample Code**

```
engine.UploadAudioMsgFile("xxx/xxx/20231130XXXXX.m4a", 5000);
```

#### PlayAudioMsg

| Method |
| --- |
| public void PlayAudioMsg(string filePath) 播放语音消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 播放语音的文件路径。 |

**Sample Code**

```
engine.PlayAudioMsg("xxx/xxx/20231130XXXXX.m4a");
```

#### StopPlayAudioMsg

| Method |
| --- |
| public void StopPlayAudioMsg() 停止播放语音消息。 |

**Sample Code**

```
engine.StopPlayAudioMsg();
```

#### StartDetectAudioFile

| Method |
| --- |
| public void StartDetectAudioFile(string fileId) 风控送检语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 语音消息音频文件ID。 |

**Sample Code**

```
engine.StartDetectAudioFile("123123xxx3254321454");
```

#### StartAudioMessageToText

| Method |
| --- |
| public void StartAudioMessageToText(string fileId, string languageCode) 语音消息转文本。 |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 语音消息音频文件ID，[UploadAudioMsgFile](#section1666356111311)上传接口返回的文件ID。 |
| languageCode | 音频语言编码，支持zh和en-US两种。 |

**Sample Code**

```
engine.StartDetectAudioFile("123123xxx3254321454", "zh");
```

#### SubscribeRtmChannel

| Method |
| --- |
| public void SubscribeRtmChannel([SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/subscribertmchannelreq-csharp-minigame-0000002392643805) req) 订阅RTM频道。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 订阅RTM频道请求。 |

**Sample Code**

```
SubscribeRtmChannelReq req = new SubscribeRtmChannelReq();
req.ChannelId = "2134***23453";
engine.SubscribeRtmChannel(req);
```

#### UnSubscribeRtmChannel

| Method |
| --- |
| public void UnSubscribeRtmChannel([UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/unsubscribertmchannelreq-csharp-minigame-0000002392723657) req) 取消订阅RTM频道。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 取消订阅RTM频道请求。 |

**Sample Code**

```
UnSubscribeRtmChannelReq req = new UnSubscribeRtmChannelReq();
req.ChannelId = curChannelId;
engine.UnSubscribeRtmChannel(req);
```

#### PublishRtmPeerMessage

| Method |
| --- |
| public string PublishRtmPeerMessage([PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessagereq-csharp-minigame-0000002359123684) req) 发送RTM点对点消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 发送RTM点对点消息请求。 |

**Return**

| Type | Description |
| --- | --- |
| string | 客户端发送RTM点对点消息生成的唯一标识。 |

**Sample Code**

```
PublishRtmPeerMessageReq req = new PublishRtmPeerMessageReq();
req.PeerId = "1234***21345";
req.MessageType = 1;
req.MessageString = "点对点内容";
req.MessageBytes = Encoding.Unicode.GetBytes("xxxxx");
string clientMsgId = engine.PublishRtmPeerMessage(req);
```

#### PublishRtmChannelMessage

| Method |
| --- |
| public void PublishRtmChannelMessage([PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessagereq-csharp-minigame-0000002358963792) req) 发布RTM频道消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 发布RTM频道消息请求。 |

**Sample Code**

```
PublishRtmChannelMessageReq req = new PublishRtmChannelMessageReq();
req.ChannelId = "1234***1234123";
string receivers = "23412***345，124213***4214，21341***234";
req.Receivers = Arrays.asList(receivers.split(","));
req.AllowCacheMsg = true;
req.MessageType = 1;
req.MessageString = "频道消息内容";
req.MessageBytes = Encoding.Unicode.GetBytes("xxxx");;
req.ContentIdentify = true;
req.AdsIdentify = true;
engine.PublishRtmChannelMessage(req);
```

#### SetRtmChannelPlayerProperties

| Method |
| --- |
| public void SetRtmChannelPlayerProperties([SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-csharp-minigame-0000002392643829) req) 设置RTM频道内玩家自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 设置RTM频道内玩家自定义属性请求。 |

**Sample Code**

```
SetRtmChannelPlayerPropertiesReq req = new SetRtmChannelPlayerPropertiesReq();
req.ChannelId = "21341234***435324";
Dictionary<string, string> propertyDict = new();
propertyDict.Add("name", "23142***23453");
req.PlayerProperties(propertyDict);
engine.SetRtmChannelPlayerProperties(req);
```

#### GetRtmChannelPlayerProperties

| Method |
| --- |
| public void GetRtmChannelPlayerProperties([GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-csharp-minigame-0000002392723677) req) 查询RTM频道内玩家自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 查询RTM频道内玩家自定义属性请求。 |

**Sample Code**

```
GetRtmChannelPlayerPropertiesReq req = new GetRtmChannelPlayerPropertiesReq();
req.ChannelId = "21341234***435324";
List<string> openIds = new ArrayList<>();
openIds.Add("2134***23455");
req.OpenIds = openIds;
engine.GetRtmChannelPlayerProperties(req);
```

#### DeleteRtmChannelPlayerProperties

| Method |
| --- |
| public abstract void DeleteRtmChannelPlayerProperties([DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-csh-mini-0000002392643833) req) 删除RTM频道内玩家自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 删除RTM频道内玩家自定义属性请求。 |

**Sample Code**

```
DeleteRtmChannelPlayerPropertiesReq req = new DeleteRtmChannelPlayerPropertiesReq();
req.ChannelId("21341234***435324");
List<string> keys = new ArrayList<>();
keys.Add = "name";
req.Keys = keys;
engine.DeleteRtmChannelPlayerProperties(req);
```

#### SetRtmChannelProperties

| Method |
| --- |
| public void SetRtmChannelProperties([SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-csharp-minigame-0000002392643837) req) 设置RTM频道自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 设置RTM频道自定义属性请求。 |

**Sample Code**

```
SetRtmChannelPropertiesReq req = new SetRtmChannelPropertiesReq();
req.ChannelId = "1243***2345345";
Dictionary<string, string> propertyDict = new();
propertyDict.Add("name", "23142***23453");
req.ChannelProperties(propertyDict);
engine.SetRtmChannelProperties(req);
```

#### GetRtmChannelProperties

| Method |
| --- |
| public void GetRtmChannelProperties([GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-csharp-minigame-0000002392723689) req) 查询RTM频道自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 查询RTM频道自定义属性请求。 |

**Sample Code**

```
GetRtmChannelPropertiesReq req = new GetRtmChannelPropertiesReq();
req.ChannelId = "1243***2345345";
engine.GetRtmChannelProperties(req);
```

#### DeleteRtmChannelProperties

| Method |
| --- |
| public void DeleteRtmChannelProperties([DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-csharp-minigame-0000002392643841) req) 删除RTM频道自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 删除RTM频道自定义属性请求。 |

**Sample Code**

```
DeleteRtmChannelPropertiesReq req = new DeleteRtmChannelPropertiesReq();
req.ChannelId = "1243***2345345";
List<String> keys = new ArrayList<>();
keys.Add("name");
req.Keys = keys;
engine.DeleteRtmChannelProperties(req);
```

#### GetRtmSubscribedChannelInfo

| Method |
| --- |
| public void GetRtmSubscribedChannelInfo() 查询已订阅的RTM频道列表信息。 |

**Sample Code**

```
engine.GetRtmSubscribedChannelInfo();
```

#### GetRtmChannelInfo

| Method |
| --- |
| public void GetRtmChannelInfo([GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-csharp-minigame-0000002392643845) req) 查询RTM频道信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 查询RTM频道信息请求。 |

**Sample Code**

```
GetRtmChannelInfoReq req = new GetRtmChannelInfoReq();
req.ChannelId = "1243***2345345";
req.ReturnMembers = true;
engine.GetRtmChannelInfo(req);
```

#### GetRtmChannelHistoryMessages

| Method |
| --- |
| public void GetRtmChannelHistoryMessages([GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-csharp-minigame-0000002359123716) req) 查询RTM频道历史消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 查询RTM频道历史消息请求。 |

**Sample Code**

```
GetRtmChannelHistoryMessagesReq req = new GetRtmChannelHistoryMessagesReq();
req.ChannelId = "1243***2345345";
req.StartTime = "20231130";
req.Count = 1;
engine.GetRtmChannelHistoryMessages(req);
```
