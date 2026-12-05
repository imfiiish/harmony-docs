---
title: "IGameMMEEventHandlerForMiniGames"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/igamemmeeventhandlerforminigames-csharp-minigame-0000002392643789
fileName: igamemmeeventhandlerforminigames-csharp-minigame-0000002392643789
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏）"
updated: "2026-10-26 08:59:37"
---
# IGameMMEEventHandlerForMiniGames

| Class Info |
| --- |
| public class IGameMMEEventHandlerForMiniGames: CallbackHandlerForWebGL 游戏多媒体事件回调。 说明： IGameMMEEventHandlerForMiniGames类的命名空间为GMME.MiniGames。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [IGameMMEEventHandlerForMiniGames](#section115936418437)() 创建回调函数实例。 |

#### Callback Function Summary

| Function name | Description |
| --- | --- |
| [OnCreate](#section151452274152) | 创建游戏多媒体实例回调。 |
| [OnDestroyEngine](#section131942010470) | 销毁游戏多媒体实例回调。 |
| [OnRecordAudioMsg](#section117424200518) | 录制语音消息回调。 |
| [OnUploadAudioMsgFile](#section17164622185117) | 上传语音消息文件回调。 |
| [OnPlayAudioMsg](#section12566624125110) | 播放语音消息回调。 |
| [OnStartDetectAudioFile](#section10120185817411) | 语音消息文件风控送检回调。 |
| [OnAudioMessageToText](#section28756523587) | 语音消息转文本回调。 |
| [OnRtmConnectionChanged](#section849534113402) | RTM连接状态变化回调。 |
| [OnGetRtmChannelInfo](#section077413479404) | 获取RTM频道信息回调。 |
| [OnSubscribeRtmChannel](#section544225013401) | 订阅RTM频道回调。 |
| [OnUnSubscribeRtmChannel](#section1482719513406) | 取消订阅RTM频道回调。 |
| [OnPublishRtmPeerMessage](#section20547175215406) | 发布RTM点对点消息回调。 |
| [OnPublishRtmChannelMessage](#section14274195316409) | 发布RTM频道消息回调。 |
| [OnReceiveRtmPeerMessage](#section135185414017) | 接收RTM点对点消息回调。 |
| [OnReceiveRtmChannelMessage](#section10815195494017) | 接收RTM频道消息回调。 |
| [OnSetRtmChannelPlayerProperties](#section46641355134017) | 设置RTM频道内玩家自定义属性结果回调。 |
| [OnGetRtmChannelPlayerProperties](#section1954656104011) | 查询RTM频道内玩家自定义属性结果回调。 |
| [OnDeleteRtmChannelPlayerProperties](#section13452195617409) | 删除RTM频道内玩家自定义属性结果回调。 |
| [OnSetRtmChannelProperties](#section34195712402) | 设置RTM频道自定义属性结果回调。 |
| [OnGetRtmChannelProperties](#section31161736105311) | 查询RTM频道自定义属性结果回调。 |
| [OnDeleteRtmChannelProperties](#section28041345520) | 删除RTM频道自定义属性结果回调。 |
| [OnGetRtmSubscribedChannelInfo](#section74204517320) | 查询RTM已订阅频道信息回调。 |
| [OnGetRtmChannelHistoryMessages](#section210693212533) | 查询RTM频道历史消息回调。 |
| [OnRtmChannelPlayerPropertiesChanged](#section946143315318) | RTM频道内玩家属性变更回调。 |
| [OnRtmChannelPropertiesChanged](#section127441335185313) | RTM频道属性变更回调。 |

#### Constructors

#### IGameMMEEventHandlerForMiniGames

| Constructor Name And Description |
| --- |
| public IGameMMEEventHandlerForMiniGames() 创建回调函数实例。 |

#### Callback Function

#### OnCreate

创建游戏多媒体实例回调。

| 回调原型 |
| --- |
| public void OnCreate(string callback) { Debug.LogFormat("Call onCreate. The callback is {0}", callback); var result = JsonUtil.FromJson<ErrorResult>(callback); _instance?.OnEngineCreateCompleteEvent?.Invoke(result.Code, result.Msg); } |

| 函数原型 |
| --- |
| // 委托函数 public delegate void EngineCreateCompleteCallback(int code, string msg); // 事件函数 public event EngineCreateCompleteCallback OnEngineCreateCompleteEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gmmeerror-csharp-minigame-0000002358963832#section1619765135818)则表示失败。 |
| msg | 结果码描述信息。 |

#### OnDestroyEngine

销毁游戏多媒体实例回调。

| 回调原型 |
| --- |
| public void OnDestroyEngine(string callback) { Debug.LogFormat("Call onDestroyEngine. The callback is {0}", callback); var result = JsonUtil.FromJson<ErrorResult>(callback); _instance?.OnDestroyEngineCompleteEvent?.Invoke(result.Code, result.Msg); } |

| 函数原型 |
| --- |
| // 委托函数 public delegate void DestroyEngineCompleteCallback(int code, string msg); // 事件函数 public event DestroyEngineCompleteCallback OnDestroyEngineCompleteEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gmmeerror-csharp-minigame-0000002358963832#section1619765135818)则表示失败。 |
| msg | 结果码描述信息。 |

#### OnRecordAudioMsg

录制语音消息回调。

| 回调原型 |
| --- |
| private static void OnRecordAudioMsg(string callback) { Debug.LogFormat("Call OnRecordAudioMsg. The callback is {0}", callback); var result = JsonUtil.FromJson<RecordAudioMsgResult>(callback); _instance?.OnRecordAudioMsgCompleteEvent?.Invoke(result.FilePath, result.Code, result.Msg, result.Duration, result.Size); } |

| 函数原型 |
| --- |
| // 委托函数 public delegate void RecordAudioMsgCompleteCallback(string filePath, int code, string msg, int duration, int size); // 事件函数 public event RecordAudioMsgCompleteCallback OnRecordAudioMsgCompleteEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 录制的音频文件本地保存地址。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gmmeerror-csharp-minigame-0000002358963832#section1619765135818)则表示失败。 |
| msg | 结果码描述信息。 |
| duration | 持续时间。 |
| size | 文件大小。 |

#### OnUploadAudioMsgFile

上传语音消息文件回调。

| 回调原型 |
| --- |
| private static void OnUploadAudioMsgFile(string callback) { Debug.LogFormat("Call OnUploadAudioMsgFile. The callback is {0}", callback); var result = JsonUtil.FromJson<UploadAudioMsgFileResult>(callback); _instance?.OnUploadAudioMsgFileCompleteEvent?.Invoke(result.FilePath, result.FileId, result.Code, result.Msg); } |

| 函数原型 |
| --- |
| // 委托函数 public delegate void UploadAudioMsgFileCompleteCallback(String filePath, String fileId, int code, String msg); // 事件函数 public event UploadAudioMsgFileCompleteCallback OnUploadAudioMsgFileCompleteEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 语音消息文件的待上传路径。 |
| fileId | 待上传文件的唯一标识，即文件ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gmmeerror-csharp-minigame-0000002358963832#section1619765135818)则表示失败。 |
| msg | 结果码描述信息。 |

#### OnPlayAudioMsg

播放语音消息回调。

| 回调原型 |
| --- |
| private static void OnPlayAudioMsg(string callback) { Debug.LogFormat("Call OnPlayAudioMsg. The callback is {0}", callback); var result = JsonUtil.FromJson<PlayAudioMsgResult>(callback); _instance?.OnPlayAudioMsgCompleteEvent?.Invoke(result.FilePath, result.Code, result.Msg); } |

| 函数原型 |
| --- |
| // 委托函数 public delegate void PlayAudioMsgCompleteCallback(String filePath, int code, String msg); // 事件函数 public event PlayAudioMsgCompleteCallback OnPlayAudioMsgCompleteEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 待播放语音消息文件的本地地址。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gmmeerror-csharp-minigame-0000002358963832#section1619765135818)则表示失败。 |
| msg | 结果码描述信息。 |

#### OnStartDetectAudioFile

语音消息文件风控送检回调。

| 回调原型 |
| --- |
| private static void OnStartDetectAudioFile(string callback) { Debug.LogFormat("Call OnStartDetectAudioFile. The callback is {0}", callback); var result = JsonUtil.FromJson<StartDetectAudioFileResult>(callback); _instance?.OnStartDetectAudioFileCompleteEvent?.Invoke(result.FileId, result.Code, result.Msg); } |

| Method |
| --- |
| // 委托函数 public delegate void OnStartDetectAudioFileCallback(string fileId, int code, string msg); // 事件函数 public event OnRtmChannelPropertiesChangedCallback OnRtmChannelPropertiesChangedEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 语音消息音频文件ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gmmeerror-csharp-minigame-0000002358963832#section1619765135818)则表示失败。 |
| msg | 结果码描述信息。 |

#### OnAudioMessageToText

语音消息转文本回调。

| 回调原型 |
| --- |
| private static void OnAudioMessageToText(string callback) { Debug.LogFormat("Call OnAudioMessageToText. The callback is {0}", callback); var result = JsonUtil.FromJson<StartAudioMessageToTextResult>(callback); _instance?.OnAudioMessageToTextCompleteEvent?.Invoke(result.Code, result.Msg, result.Text, result.FileId); } |

| Method |
| --- |
| // 委托函数 public delegate void OnAudioMessageToTextCallback(int code, string msg, string text, string fileId); // 事件函数 public event OnAudioMessageToTextCallback OnAudioMessageToTextCompleteEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gmmeerror-csharp-minigame-0000002358963832#section1619765135818)则表示失败。 |
| msg | 结果码描述信息。 |
| text | 语音消息转化的文本内容。 |
| fileId | 语音消息音频文件ID。 |

#### OnRtmConnectionChanged

RTM连接状态变更回调。

| 回调原型 |
| --- |
| private static void OnRtmConnectionChanged(string notify) { Debug.LogFormat("Call OnRtmConnectionChanged."); var obj = JsonUtil.FromJson<RtmConnectionStatusNotify>(notify); _instance?.OnRtmConnectionChangedEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnRtmConnectionChangedCallback([RtmConnectionStatusNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmconnectionstatusnotify-csharp-minigame-0000002392723649) notify); // 事件函数 public event OnRtmConnectionChangedCallback OnRtmConnectionChangedEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| notify | RTM连接状态通知。 |

#### OnGetRtmChannelInfo

获取RTM频道信息回调。

| 回调原型 |
| --- |
| private static void OnGetRtmChannelInfo(string result) { Debug.LogFormat("Call OnGetRtmChannelInfo."); var obj = JsonUtil.FromJson<GetRtmChannelInfoResult>(result); _instance?.OnGetRtmChannelInfoEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnGetRtmChannelInfoCallback([GetRtmChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-csharp-minigame-0000002359123712) result); // 事件函数 public event OnGetRtmChannelInfoCallback OnGetRtmChannelInfoEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 获取RTM频道信息结果。 |

#### OnSubscribeRtmChannel

订阅RTM频道回调。

| 回调原型 |
| --- |
| private static void OnSubscribeRtmChannel(string callback) { Debug.LogFormat("Call OnSubscribeRtmChannel. The callback is {0}", callback); var result = JsonUtil.FromJson<SubscribeRtmChannelResult>(callback); _instance?.OnSubscribeRtmChannelEvent?.Invoke(result); } |

| Method |
| --- |
| // 委托函数 public delegate void OnSubscribeRtmChannelCallback([SubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/subscribertmchannelresult-csharp-minigame-0000002359123680) result); // 事件函数 public event OnSubscribeRtmChannelCallback OnSubscribeRtmChannelEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 订阅RTM频道结果。 |

#### OnUnSubscribeRtmChannel

取消订阅RTM频道回调。

| 回调原型 |
| --- |
| private static void OnUnSubscribeRtmChannel(string callback) { Debug.LogFormat("Call OnUnSubscribeRtmChannel. The callback is {0}", callback); var result = JsonUtil.FromJson<UnSubscribeRtmChannelResult>(callback); _instance?.OnUnSubscribeRtmChannelEvent?.Invoke(result); } |

| Method |
| --- |
| // 委托函数 public delegate void OnUnSubscribeRtmChannelCallback([UnSubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/unsubscribertmchannelresult-csharp-minigame-0000002358963788) result); // 事件函数 public event OnUnSubscribeRtmChannelCallback OnUnSubscribeRtmChannelEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 取消订阅RTM频道结果。 |

#### OnPublishRtmPeerMessage

发布RTM点对点消息回调。

| 回调原型 |
| --- |
| private static void OnPublishRtmPeerMessage(string callback) { Debug.LogFormat("Call OnPublishRtmPeerMessage."); var obj = JsonUtil.FromJson<PublishRtmPeerMessageResult>(callback); _instance?.OnPublishRtmPeerMessageEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnPublishRtmPeerMessageCallback([PublishRtmPeerMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessageresult-csharp-minigame-0000002392723669) result); // 事件函数 public event OnPublishRtmPeerMessageCallback OnPublishRtmPeerMessageEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 发布RTM点对点消息结果。 |

#### OnPublishRtmChannelMessage

发布RTM频道消息回调。

| 回调原型 |
| --- |
| private static void OnPublishRtmChannelMessage(string result) { Debug.LogFormat("Call OnPublishRtmChannelMessage."); var resultObj = JsonUtil.FromJson<PublishRtmChannelMessageResult>(result); _instance?.OnPublishRtmChannelMessageEvent?.Invoke(resultObj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnPublishRtmChannelMessageCallback([PublishRtmChannelMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessageresult-csharp-minigame-0000002392643825) result); // 事件函数 public event OnPublishRtmChannelMessageCallback OnPublishRtmChannelMessageEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 发布RTM频道消息结果。 |

#### OnReceiveRtmPeerMessage

接收RTM点对点消息回调。

| 回调原型 |
| --- |
| private static void OnReceiveRtmPeerMessage(string callback) { var obj = JsonUtil.FromJson<ReceiveRtmPeerMessageNotify>(callback); Debug.LogFormat("Call OnReceiveRtmPeerMessage. The senderId is {0}", obj.SenderId); _instance?.OnReceiveRtmPeerMessageEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnReceiveRtmPeerMessageCallback([ReceiveRtmPeerMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/receivertmpeermessagenotify-csharp-minigame-0000002359123688) notify); // 事件函数 public event OnReceiveRtmPeerMessageCallback OnReceiveRtmPeerMessageEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| notify | 接收RTM点对点消息回调通知。 |

#### OnReceiveRtmChannelMessage

接收RTM频道消息回调。

| 回调原型 |
| --- |
| private static void OnReceiveRtmChannelMessage(string notify) { Debug.LogFormat("Call OnReceiveRtmChannelMessage"); var obj = JsonUtil.FromJson<ReceiveRtmChannelMessageNotify>(notify); _instance?.OnReceiveRtmChannelMessageEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnReceiveRtmChannelMessageCallback([ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/receivertmchannelmessagenotify-csharp-minigame-0000002392723673) notify); // 事件函数 public event OnReceiveRtmChannelMessageCallback OnReceiveRtmChannelMessageEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| notify | 接收RTM频道消息回调通知。 |

#### OnSetRtmChannelPlayerProperties

设置RTM频道内玩家自定义属性回调。

| 回调原型 |
| --- |
| private static void OnSetRtmChannelPlayerProperties(string result) { Debug.LogFormat("Call OnSetRtmChannelPlayerProperties. "); var obj = JsonUtil.FromJson<SetRtmChannelPlayerPropertiesResult>(result); _instance?.OnSetRtmChannelPlayerPropertiesEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnSetRtmChannelPlayerPropertiesCallback([SetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesresult-csh-mini-0000002359123692) result); // 事件函数 public event OnSetRtmChannelPlayerPropertiesCallback OnSetRtmChannelPlayerPropertiesEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 设置频道内玩家属性结果。 |

#### OnGetRtmChannelPlayerProperties

查询RTM频道内玩家自定义属性回调。

| 回调原型 |
| --- |
| private static void OnGetRtmChannelPlayerProperties(string result) { Debug.LogFormat("Call OnGetRtmChannelPlayerProperties. "); var obj = JsonUtil.FromJson<GetRtmChannelPlayerPropertiesResult>(result); obj.SetPlayerProperties(); _instance?.OnGetRtmChannelPlayerPropertiesEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnGetRtmChannelPlayerPropertiesCallback([GetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-csh-mini-0000002358963804) result); // 事件函数 public event OnGetRtmChannelPlayerPropertiesCallback OnGetRtmChannelPlayerPropertiesEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 查询频道内玩家属性结果。 |

#### OnDeleteRtmChannelPlayerProperties

删除RTM频道内玩家自定义属性回调。

| 回调原型 |
| --- |
| private static void OnDeleteRtmChannelPlayerProperties(string result) { Debug.LogFormat("Call OnDeleteRtmChannelPlayerProperties. "); var obj = JsonUtil.FromJson<DeleteRtmChannelPlayerPropertiesResult>(result); _instance?.OnDeleteRtmChannelPlayerPropertiesEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnDeleteRtmChannelPlayerPropertiesCallback([DeleteRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesresult-csh-mini-0000002359123696) result); // 事件函数 public event OnDeleteRtmChannelPlayerPropertiesCallback OnDeleteRtmChannelPlayerPropertiesEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 删除频道内玩家属性结果。 |

#### OnSetRtmChannelProperties

设置RTM频道自定义属性回调。

| 回调原型 |
| --- |
| private static void OnSetRtmChannelProperties(string result) { Debug.LogFormat("Call OnSetRtmChannelProperties."); var obj = JsonUtil.FromJson<SetRtmChannelPropertiesResult>(result); _instance?.OnSetRtmChannelPropertiesEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnSetRtmChannelPropertiesCallback([SetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesresult-csharp-minigame-0000002359123700) result); // 事件函数 public event OnSetRtmChannelPropertiesCallback OnSetRtmChannelPropertiesEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 设置频道属性结果。 |

#### OnGetRtmChannelProperties

查询RTM频道自定义属性回调。

| 回调原型 |
| --- |
| private static void OnGetRtmChannelProperties(string result) { Debug.LogFormat("Call OnGetRtmChannelProperties."); var obj = JsonUtil.FromJson<GetRtmChannelPropertiesResult>(result); obj.ConvertPropertiesToDict(); _instance?.OnGetRtmChannelPropertiesEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnGetRtmChannelPropertiesCallback([GetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-csharp-minigame-0000002358963812) result); // 事件函数 public event OnGetRtmChannelPropertiesCallback OnGetRtmChannelPropertiesEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 查询频道属性结果。 |

#### OnDeleteRtmChannelProperties

删除RTM频道自定义属性回调。

| 回调原型 |
| --- |
| private static void OnDeleteRtmChannelProperties(string result) { Debug.LogFormat("Call OnDeleteRtmChannelProperties."); var obj = JsonUtil.FromJson<DeleteRtmChannelPropertiesResult>(result); _instance?.OnDeleteRtmChannelPropertiesEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnDeleteRtmChannelPropertiesCallback([DeleteRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesresult-csharp-minigame-0000002359123704) result); // 事件函数 public event OnDeleteRtmChannelPropertiesCallback OnDeleteRtmChannelPropertiesEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 删除频道属性结果。 |

#### OnGetRtmSubscribedChannelInfo

查询RTM已订阅频道信息回调。

| 回调原型 |
| --- |
| private static void OnGetRtmSubscribedChannelInfo(string result) { Debug.LogFormat("Call OnGetRtmSubscribedChannelInfo."); var obj = JsonUtil.FromJson<GetRtmSubscribedChannelInfoResult>(result); _instance?.OnGetRtmSubscribedChannelInfoEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnGetRtmSubscribedChannelInfoCallback([GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-csharp-minigame-0000002358963820) result); // 事件函数 public event OnGetRtmSubscribedChannelInfoCallback OnGetRtmSubscribedChannelInfoEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 查询RTM已订阅频道信息结果。 |

#### OnGetRtmChannelHistoryMessages

查询RTM频道历史消息回调。

| 回调原型 |
| --- |
| private static void OnGetRtmChannelHistoryMessages(string result) { Debug.LogFormat("Call OnGetRtmChannelHistoryMessages."); var obj = JsonUtil.FromJson<GetRtmChannelHistoryMessagesResult>(result); _instance?.OnGetRtmChannelHistoryMessagesEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnGetRtmChannelHistoryMessagesCallback([GetRtmChannelHistoryMessagesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-csharp-minigame-0000002392723701) result); // 事件函数 public event OnGetRtmChannelHistoryMessagesCallback OnGetRtmChannelHistoryMessagesEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| result | 查询频道历史消息结果。 |

#### OnRtmChannelPlayerPropertiesChanged

RTM频道内玩家属性变更回调。

| 回调原型 |
| --- |
| private static void OnRtmChannelPlayerPropertiesChanged(string notify) { Debug.LogFormat("Call OnRtmChannelPlayerPropertiesChanged."); var obj = JsonUtil.FromJson<RtmChannelPlayerPropertiesNotify>(notify); obj.SetPlayerProperties(); _instance?.OnRtmChannelPlayerPropertiesChangedEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnRtmChannelPlayerPropertiesChangedCallback([RtmChannelPlayerPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelplayerpropertiesnotify-csharp-minigame-0000002392723681) notify); // 事件函数 public event OnRtmChannelPlayerPropertiesChangedCallback OnRtmChannelPlayerPropertiesChangedEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| notify | 频道内玩家属性变更通知。 |

#### OnRtmChannelPropertiesChanged

RTM频道属性变更回调。

| 回调原型 |
| --- |
| private static void OnRtmChannelPropertiesChanged(string notify) { Debug.LogFormat("Call OnRtmChannelPropertiesChanged."); var obj = JsonUtil.FromJson<RtmChannelPropertiesNotify>(notify); obj.ConvertPropertiesToDict(); _instance?.OnRtmChannelPropertiesChangedEvent?.Invoke(obj); } |

| Method |
| --- |
| // 委托函数 public delegate void OnRtmChannelPropertiesChangedCallback([RtmChannelPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelpropertiesnotify-csharp-minigame-0000002392723693) notify); // 事件函数 private event OnRtmChannelPropertiesChangedCallback OnRtmChannelPropertiesChangedEvent; |

**Parameters**

| Name | Description |
| --- | --- |
| notify | 频道属性变更通知。 |
