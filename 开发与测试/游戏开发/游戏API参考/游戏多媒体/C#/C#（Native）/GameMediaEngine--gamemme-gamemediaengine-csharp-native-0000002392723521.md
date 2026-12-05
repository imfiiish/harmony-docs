---
title: "GameMediaEngine"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-csharp-native-0000002392723521
fileName: gamemme-gamemediaengine-csharp-native-0000002392723521
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native）"
updated: "2026-10-26 08:59:36"
---
# GameMediaEngine

| Class Info |
| --- |
| public abstract class GameMediaEngine 游戏多媒体实例。 说明： GameMediaEngine类的命名空间为GMME。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [GetInstance](#section1515222884713)() 游戏多媒体实例构造方法。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| static GameMediaEngine | [Create](#section8688204817219)([EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-csharp-native-0000002392723529) engineParams, [IGameMMEEventHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-igamemmeeventhandler-csharp-native-0000002358963656) callBackHandler) 创建游戏多媒体实例。 |
| static void | [Destroy](#section133755208521)() 销毁游戏多媒体实例。 |
| abstract void | [JoinTeamRoom](#section9374142516116)(string roomId) 加入小队房间。 |
| abstract void | [JoinNationalRoom](#section16756713191014)(string roomId, int roleType) 加入国战房间 |
| abstract void | [JoinRangeRoom](#section2069317464116)(string roomId) 加入范围房间。 |
| abstract void | [SwitchRoom](#section477684462917)(string roomId) 切换房间。 |
| abstract void | [LeaveRoom](#section1357253014212)(string roomId, string ownerId) 玩家离开房间，或房主离开房间并指定新房主。 |
| abstract [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-room-csharp-native-0000002359123560) | [GetRoom](#section12589344534)(string roomId) 获取指定房间信息。 |
| abstract int | [EnableMic](#section848817371443)(bool isEnabled) 开启玩家自身麦克风。 |
| abstract int | [AdjustPlaybackVolume](#section1452415100413)(int volume) 设置扬声器播放音量。 |
| abstract void | [MutePlayer](#section1585895715514)(string roomId, string openId, bool isMuted) 屏蔽指定玩家语音。 |
| abstract void | [MuteAllPlayers](#section11973201815310)(string roomId, bool isMuted) 屏蔽其他所有玩家语音。 |
| abstract void | [ForbidPlayer](#section0249154610117)(string roomId, string openId, bool isForbidden) 房主禁言指定玩家。 |
| abstract void | [ForbidAllPlayers](#section11626163415496)(string roomId, bool isForbidden) 房主禁言其他所有玩家。 |
| abstract void | [StartRecordAudioToText](#section136231037195510)([VoiceParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voiceparam-csharp-native-0000002359123660) voiceParam) 开始录音转文字。 |
| abstract void | [StopRecordAudioToText](#section1610815395556)() 停止录音转文字。 |
| abstract void | [EnableSpeakersDetection](#section2174114234915)(string roomId, int interval) 开启音量回调，用于获取当前房间发言玩家。 |
| abstract void | [StartRecordAudioMsg](#section18293153123)(string filePath) 开始录制语音消息。 |
| abstract void | [StartRecordAudioMsg](#section2249359185110)(string filePath, int voiceType) 开始录制语音消息。 |
| abstract void | [StopRecordAudioMsg](#section35015551314)() 停止录制语音消息。 |
| abstract void | [UploadAudioMsgFile](#section1666356111311)(string filePath, int msTimeOout) 上传语音消息文件。 |
| abstract void | [DownloadAudioMsgFile](#section11348125741317)(string fileId, string filePath, int msTimeOut) 下载语音消息文件。 |
| abstract void | [PlayAudioMsg](#section9331558101320)(string filePath) 播放语音消息。 |
| abstract void | [StopPlayAudioMsg](#section11212659141311)() 停止播放语音消息。 |
| abstract [AudioMsgFileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-audiomsgfileinfo-csharp-native-0000002358963760) | [GetAudioMsgFileInfo](#section1465081415)(string filePath) 获取语音消息文件时长和大小。 |
| abstract void | [StartDetectAudioFile](#section15934221444)(string fileId) 风控送检语音消息文件。 |
| abstract int | [PlayLocalAudioClip](#section1444210513185)([LocalAudioInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-localaudioinfo-csharp-native-0000002358963764) localAudioInfo) 播放本地音效。 |
| abstract int | [PauseLocalAudioClip](#section1056912562184)(int soundId) 暂停播放指定的本地音效。 |
| abstract int | [PauseAllLocalAudioClips](#section16257558101815)() 暂停播放所有本地音效。 |
| abstract int | [ResumeLocalAudioClip](#section1979175981818)(int soundId) 从暂停中恢复播放指定的本地音效。 |
| abstract int | [ResumeAllLocalAudioClips](#section11764171141915)() 从暂停中恢复播放所有本地音效。 |
| abstract int | [StopLocalAudioClip](#section1386833151913)(int soundId) 停止播放指定的本地音效。 |
| abstract int | [StopAllLocalAudioClips](#section285514511194)() 停止播放所有本地音效。 |
| abstract int | [SetVolumeOfLocalAudioClip](#section106411711916)(int soundId, int volume) 设置指定的本地音效音量系数。 |
| abstract int | [SetLocalAudioClipsVolume](#section11443189151917)(int volume) 设置所有本地音效的音量系数。 |
| abstract int | [GetVolumeOfLocalAudioClip](#section1777791181915)(int soundId) 获取指定的本地音效音量系数。 |
| abstract int | [GetLocalAudioClipsVolume](#section772511441920)() 获取所有本地音效的音量系数。 |
| abstract int | [SetAudioRecvRange](#section790912285492)(int range) 设置范围语音的接收范围。 |
| abstract int | [UpdateSelfPosition](#section148617163535)([SelfPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-selfposition-csharp-native-0000002392723533) selfPosition) 更新自身位置。 |
| abstract int | [UpdateRemotePosition](#section15307152145220)([RemotePlayerPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-remoteplayerposition-csharp-native-0000002358963664)[] positions) 更新其他玩家的位置信息。 |
| abstract void | [ClearAllRemotePositions](#section696372315414)() 清理其他所有玩家的位置坐标。 |
| abstract void | [ClearRemotePlayerPosition](#section176391319105516)(string openId) 清理其他指定玩家的位置坐标。 |
| abstract int | [InitSpatialSound](#section20663122910558)() 初始化3D音效。 |
| abstract int | [EnableSpatialSound](#section17615184414551)(string roomId, bool enable) 开启/关闭3D音效。 |
| abstract bool | [IsEnableSpatialSound](#section162561556205519)(string roomId) 获取3D音效的开启状态。 |
| abstract int | [EnableVoiceConversion](#section16217153710444)(string roomId, int voiceType) 设置房间变声类型。 |
| abstract int | [GetVoiceConversionType](#section1576124734511)(string roomId) 获取房间变声类型。 |
| abstract int | [EnableEarsBack](#section75541233204615)(bool enable) 开启/关闭耳返。 |
| abstract bool | [IsEarsBackEnable](#section19143204514467)() 耳返是否开启状态。 |
| abstract void | [SubscribeRtmChannel](#section9138144810551)([SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/subscribertmchannelreq-csharp-native-0000002392723549) req) 订阅RTM频道。 |
| abstract void | [UnSubscribeRtmChannel](#section531111615562)([UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/unsubscribertmchannelreq-csharp-native-0000002392643693) req) 取消订阅RTM频道。 |
| abstract string | [PublishRtmPeerMessage](#section288918481583)([PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessagereq-csharp-native-0000002358963680) req) 发布RTM点对点消息。 |
| abstract string | [PublishRtmChannelMessage](#section19903171145818)([PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmchannelmessagereq-csharp-native-0000002359123584) req) 发布RTM频道消息。 |
| abstract void | [SetRtmChannelPlayerProperties](#section1248173165919)([SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-csharp-native-0000002392723561) req) 设置RTM频道内玩家自定义属性。 |
| abstract void | [GetRtmChannelPlayerProperties](#section1985625020593)([GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-csharp-native-0000002392643705) req) 查询RTM频道内玩家自定义属性。 |
| abstract void | [DeleteRtmChannelPlayerProperties](#section588113271107)([DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-csharp-native-0000002392723565) req) 删除RTM频道内玩家自定义属性。 |
| abstract void | [SetRtmChannelProperties](#section17441854005)([SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-csharp-native-0000002392723569) req) 设置RTM频道自定义属性。 |
| abstract void | [GetRtmChannelProperties](#section239317269112)([GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-csharp-native-0000002392643713) req) 查询RTM频道自定义属性。 |
| abstract void | [DeleteRtmChannelProperties](#section16880155412115)([DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-csharp-native-0000002392723573) req) 删除RTM频道自定义属性。 |
| abstract [GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-csharp-native-0000002359123608) | [GetRtmSubscribedChannelInfo](#section74162538569)() 查询已订阅的RTM频道列表信息。 |
| abstract void | [GetRtmChannelInfo](#section7319193618574)([GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-csharp-native-0000002392723577) req) 查询RTM频道信息。 |
| abstract void | [GetRtmChannelHistoryMessages](#section1555312229214)([GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-csharp-native-0000002358963728) req) 查询RTM频道历史消息。 |
| abstract void | [GetRoom](#section9517155144110)(string roomId, OpenHarmonyJSCallback callback) 获取指定房间信息。 |
| abstract void | [EnableMic](#section339918297418)(bool isEnabled, OpenHarmonyJSCallback callback) 开启玩家自身麦克风。 |
| abstract void | [AdjustPlaybackVolume](#section92918215494)(int volume, OpenHarmonyJSCallback callback) 设置扬声器播放音量。 |
| abstract void | [GetAudioMsgFileInfo](#section19773145711145)(string filePath, OpenHarmonyJSCallback callback) 获取语音消息文件时长和大小。 |
| abstract void | [PlayLocalAudioClip](#section10826204201816)(LocalAudioInfo localAudioInfo, OpenHarmonyJSCallback callback) 播放本地音效。 |
| abstract void | [PauseLocalAudioClip](#section69242027182211)(int soundId, OpenHarmonyJSCallback callback) 暂停播放指定的本地音效。 |
| abstract void | [PauseAllLocalAudioClips](#section091563472318)(OpenHarmonyJSCallback callback) 暂停播放所有本地音效。 |
| abstract void | [ResumeLocalAudioClip](#section178782410246)(int soundId, OpenHarmonyJSCallback callback) 从暂停中恢复播放指定的本地音效。 |
| abstract void | [ResumeAllLocalAudioClips](#section557111913252)(OpenHarmonyJSCallback callback) 从暂停中恢复播放所有本地音效。 |
| abstract void | [StopLocalAudioClip](#section14885336197)(int soundId, OpenHarmonyJSCallback callback) 停止播放指定的本地音效。 |
| abstract void | [StopAllLocalAudioClips](#section9317188112116)(OpenHarmonyJSCallback callback) 停止播放所有本地音效。 |
| abstract void | [SetVolumeOfLocalAudioClip](#section156271198279)(int soundId, int volume, OpenHarmonyJSCallback callback) 设置指定的本地音效音量系数。 |
| abstract void | [SetLocalAudioClipsVolume](#section14667151262818)(int volume, OpenHarmonyJSCallback callback) 设置所有本地音效的音量系数。 |
| abstract void | [GetVolumeOfLocalAudioClip](#section1396123213297)(int soundId, OpenHarmonyJSCallback callback) 获取指定的本地音效音量系数。 |
| abstract void | [GetLocalAudioClipsVolume](#section19514926103017)(OpenHarmonyJSCallback callback) 获取所有本地音效的音量系数。 |
| abstract void | [SetAudioRecvRange](#section2046905453214)(int range, OpenHarmonyJSCallback callback) 设置范围语音的接收范围。 |
| abstract void | [UpdateSelfPosition](#section9298413183415)(SelfPosition selfPosition, OpenHarmonyJSCallback callback) 更新自身位置。 |
| abstract void | [UpdateRemotePosition](#section3874447173410)(RemotePlayerPosition[] positions, OpenHarmonyJSCallback callback) 更新其他玩家的位置信息。 |
| abstract void | [EnableSpatialSound](#section368384483512)(string roomId, bool enable, OpenHarmonyJSCallback callback) 开启/关闭3D音效。 |
| abstract void | [IsEnableSpatialSound](#section147311173717)(string roomId, OpenHarmonyJSCallback callback) 获取3D音效的开启状态。 |
| abstract void | [EnableVoiceConversion](#section89210581872)(string roomId, int voiceType, OpenHarmonyJSCallback callback) 设置房间变声类型。 |
| abstract void | [GetVoiceConversionType](#section18778641592)(string roomId, OpenHarmonyJSCallback callback) 获取房间变声类型。 |
| abstract void | [EnableEarsBack](#section76434111117)(bool enable, OpenHarmonyJSCallback callback) 开启/关闭耳返。 |
| abstract void | [IsEarsBackEnable](#section62336012136)(OpenHarmonyJSCallback callback) 耳返是否开启状态。 |
| abstract void | [PublishRtmPeerMessage](#section198901532104119)(PublishRtmPeerMessageReq req, OpenHarmonyJSCallback callback) 发布RTM点对点消息。 |
| abstract void | [PublishRtmChannelMessage](#section11503102284010)(PublishRtmChannelMessageReq req, OpenHarmonyJSCallback callback) 发布RTM频道消息。 |
| abstract void | [GetRtmSubscribedChannelInfo](#section754951911386)(OpenHarmonyJSCallback callback) 查询已订阅的RTM频道列表信息。 |

#### Constructors

#### GetInstance

| Constructor Name And Description |
| --- |
| public static GMMEEngine GetInstance() 游戏多媒体实例构造方法。 |

#### Methods

#### Create

| Method |
| --- |
| public static GameMediaEngine Create([EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-csharp-native-0000002392723529) engineParams, [IGameMMEEventHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-igamemmeeventhandler-csharp-native-0000002358963656) callBackHandler) 创建游戏多媒体实例。 |

**paramter**

| Name | Description |
| --- | --- |
| engineParams | 用户创建实例参数。 |
| callBackHandler | 事件回调。 |

**Return**

| Type | Description |
| --- | --- |
| GameMediaEngine | 创建的游戏多媒体实例。 |

**Sample Code**

```
EngineCreateParams engineParams = new EngineCreateParams();
engineParams.OpenId = openId;
engineParams.ClientId = clientId;
engineParams.ClientSecret = clientSecret;
engineParams.AppId = appId;
engineParams.ApiKey = apiKey;
engineParams.LogEnable = true;
engineParams.LogPath = Application.persistentDataPath;
engineParams.LogSize = 10240;
engineParams.CpAccessToken = cpAccessToken;
GameMediaEngine gameMediaEngine = GameMediaEngine.Create(engineParams, new GMMECallbackHandler());
```

#### Destroy

| Method |
| --- |
| public static void Destroy() 销毁游戏多媒体实例。 |

**Sample Code**

```
GameMediaEngine.Destroy();
```

#### JoinTeamRoom

| Method |
| --- |
| public abstract void JoinTeamRoom(string roomId) 加入小队房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 自定义的房间ID。由数字（0~9）、大小写字母（A~Z, a~z）或下划线（_）组成的最大长度为32的字符串。 |

**Sample Code**

```
gameMediaEngine.JoinTeamRoom("123***234");
```

#### JoinNationalRoom

| Method |
| --- |
| public abstract void JoinNationalRoom(string roomId, int roleType) 加入国战房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 自定义的房间ID。由数字（0~9）、大小写字母（A~Z, a~z）或下划线（_）组成的最大长度为32的字符串。 |
| roleType | 玩家角色。 1：指挥官 2：群众 |

**Sample Code**

```
gameMediaEngine.JoinNationalRoom("123***234", 1);
```

#### JoinRangeRoom

| Method |
| --- |
| public abstract void JoinRangeRoom(string roomId) 加入范围房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 自定义的房间ID。由数字（0～9）大小写字母（A~Z,a~z）或下划线（_）组成的最大长度为32的字符串。 |

**Sample Code**

```
gameMediaEngine.JoinRangeRoom("123***234");
```

#### SwitchRoom

| Method |
| --- |
| public abstract void SwitchRoom(string roomId) 切换房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 待切换房间的ID。 |

**Sample Code**

```
gameMediaEngine.SwitchRoom("123***213412");
```

#### LeaveRoom

| Method |
| --- |
| public abstract void LeaveRoom(string roomId, string ownerId) 玩家离开房间，或房主离开房间并指定新房主。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| ownerId | 指定下任房主的玩家ID。 说明： 普通玩家离开房间时，参数ownerId传null或空字符串即可。 房主离开房间时，参数ownerId传null或空字符串，则表示随机指定新房主。 |

**Sample Code**

```
gameMediaEngine.LeaveRoom("1234***1234", null);
```

#### GetRoom

| Method |
| --- |
| public abstract Room GetRoom(string roomId) 获取指定房间信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |

**Return**

| Type | Description |
| --- | --- |
| [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-room-csharp-native-0000002359123560) | 指定房间的房间信息。 |

**Sample Code**

```
Room roomInfo = gameMediaEngine.GetRoom("123***2345345");
```

#### GetRoom

| Method |
| --- |
| public abstract void GetRoom(string roomId, OpenHarmonyJSCallback callback) 获取指定房间信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| callback | 异步回调函数。 |

Sample Code

```
gameMediaEngine.GetRoom("123***2345345", new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string roomInfo = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### EnableMic

| Method |
| --- |
| public abstract int EnableMic(boolean isEnabled) 开启玩家自身麦克风。 |

**Parameters**

| Name | Description |
| --- | --- |
| isEnabled | 是否开启玩家自身麦克风。 true：是 false：否 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gmmeerror-csharp-native-0000002359123668)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.EnableMic(true);
```

#### EnableMic

| Method |
| --- |
| public abstract void EnableMic(boolean isEnabled, OpenHarmonyJSCallback callback) 开启玩家自身麦克风。 |

**Parameters**

| Name | Description |
| --- | --- |
| isEnabled | 是否开启玩家自身麦克风。 true：是 false：否 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.EnableMic(true, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    var result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### AdjustPlaybackVolume

| Method |
| --- |
| public abstract int AdjustPlaybackVolume(int volume) 设置扬声器播放音量，即调整房间扬声器播放音量增益值。 |

**Parameters**

| Name | Description |
| --- | --- |
| volume | 扬声器播放音量值，取值范围[0, 100]，默认音量值为10无增益，10以下表示负增益，10以上表示正增益。 说明： 调用此接口设置音量值不影响系统音量。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gmmeerror-csharp-native-0000002359123668)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.AdjustPlaybackVolume(volume);
```

#### AdjustPlaybackVolume

| Method |
| --- |
| public abstract void AdjustPlaybackVolume(int volume, OpenHarmonyJSCallback callback) 设置扬声器播放音量，即调整房间扬声器播放音量增益值。 |

**Parameters**

| Name | Description |
| --- | --- |
| volume | 扬声器播放音量值，取值范围[0, 100]，默认音量值为10无增益，10以下表示负增益，10以上表示正增益。 说明： 调用此接口设置音量值不影响系统音量。 |
| callback | 异步回调函数。 |

**Sample Code**

```
// volume：扬声器播放音量值，范围[0, 100]
gameMediaEngine.AdjustPlaybackVolume(volume, 
new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    var result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### MutePlayer

| Method |
| --- |
| public abstract void MutePlayer(string roomId, string openId, boolean isMuted) 屏蔽指定玩家语音。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 被屏蔽玩家的ID。 |
| isMuted | 是否屏蔽指定玩家语音。 true：屏蔽语音 false：取消屏蔽 |

**Sample Code**

```
gameMediaEngine.MutePlayer("123***21345", "123***21345", true);
```

#### MuteAllPlayers

| Method |
| --- |
| public abstract void MuteAllPlayers (string roomId, boolean isMuted) 屏蔽其他所有玩家语音。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| isMuted | 是否屏蔽其他所有玩家语音。 true：是 false：否 |

**Sample Code**

```
gameMediaEngine.MuteAllPlayers("123***21345", true);
```

#### ForbidPlayer

| Method |
| --- |
| public abstract void ForbidPlayer(string roomId,string openId, boolean isForbidden)) 房主禁言指定玩家。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 被禁言玩家的ID。 |
| isForbidden | 是否禁言指定玩家。 true：是 false：否 |

**Sample Code**

```
gameMediaEngine.ForbidPlayer("123***21345", "123***21345", true);
```

#### ForbidAllPlayers

| Method |
| --- |
| public abstract void ForbidAllPlayers(string roomId,boolean isForbidden) 房主禁言其他所有玩家。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| isForbidden | 是否禁言所有玩家。 true：是 false：否 |

**Sample Code**

```
gameMediaEngine.ForbidAllPlayers("123***21345", true);
```

#### StartRecordAudioToText

| Method |
| --- |
| public abstract void StartRecordAudioToText([VoiceParam](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-voiceparam-csharp-0000001231850008) voiceParam) 开始录音转文字。 |

**Parameters**

| Name | Description |
| --- | --- |
| voiceParam | 音频参数。 |

**Sample Code**

```
VoiceParam voiceParam = new VoiceParam();
voiceParam.Language = "zh";
gameMediaEngine.StartRecordAudioToText(voiceParam);
```

#### StopRecordAudioToText

| Method |
| --- |
| public abstract void StopRecordAudioToText() 停止录音转文字。 |

**Sample Code**

```
gameMediaEngine.StopRecordAudioToText();
```

#### EnableSpeakersDetection

| Method |
| --- |
| public abstract void EnableSpeakersDetection(string roomId, int interval) 开启音量回调，用于获取当前房间发言玩家，默认为关闭状态。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| interval | 当前发言玩家列表回调的时间间隔，有效值范围为[100, 10000]，单位: 毫秒。 当传入0时，即关闭音量回调。 |

**Sample Code**

```
gameMediaEngine.EnableSpeakersDetection("123***21345", 1000);
```

#### StartRecordAudioMsg

| Method |
| --- |
| public abstract void StartRecordAudioMsg(string filePath) 开始录制语音消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 录制的音频文件本地保存地址。 |

**Sample Code**

```
gameMediaEngine.StartRecordAudioMsg("xxx/xxx/20231130XXXXX.m4a");
```

#### StartRecordAudioMsg

| Method |
| --- |
| public abstract void StartRecordAudioMsg(string filePath, int voiceType) 开始录制语音消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 录音文件存储的地址路径。 |
| voiceType | 变声类型。 0：原声，表示关闭变声 1：机器人 2：怪兽声音 3：萝莉音 4：大叔音 |

**Sample Code**

```
gameMediaEngine.StartRecordAudioMsg("xxx/xxx/20231130XXXXX.m4a", 1)
```

#### StopRecordAudioMsg

| Method |
| --- |
| public abstract void StopRecordAudioMsg() 停止录制语音消息。 |

**Sample Code**

```
gameMediaEngine.StopRecordAudioMsg();
```

#### UploadAudioMsgFile

| Method |
| --- |
| public abstract void UploadAudioMsgFile(string filePath, int msTimeOut) 上传语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 语音文件的待上传路径。 |
| msTimeOut | 超时时间，单位：毫秒，取值范围[3000, 7000]。 |

**Sample Code**

```
gameMediaEngine.UploadAudioMsgFile("xxx/xxx/20231130XXXXX.m4a", 5000);
```

#### DownloadAudioMsgFile

| Method |
| --- |
| public abstract void DownloadAudioMsgFile(string fileId, string filePath, int msTimeOut) 下载语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 待下载文件唯一标识，即文件ID。 |
| filePath | 文件的存储地址。 |
| msTimeOut | 超时时间，单位：毫秒，取值范围[3000, 7000]。 |

**Sample Code**

```
gameMediaEngine.DownloadAudioMsgFile("2134***23542345", "xxx/xxxx/20231130XXXXX.m4a", 5000);
```

#### PlayAudioMsg

| Method |
| --- |
| public abstract void PlayAudioMsg(string filePath) 播放语音消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 播放语音的文件路径。 |

**Sample Code**

```
gameMediaEngine.PlayAudioMsg("xxx/xxx/20231130XXXXX.m4a");
```

#### StopPlayAudioMsg

| Method |
| --- |
| public abstract void StopPlayAudioMsg() 停止播放语音消息。 |

**Sample Code**

```
gameMediaEngine.StopPlayAudioMsg();
```

#### GetAudioMsgFileInfo

| Method |
| --- |
| public abstract AudioMsgFileInfo GetAudioMsgFileInfo(string filePath) 获取语音消息文件时长和大小。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 获取音频文件信息的文件路径。 |

**Return**

| Name | Description |
| --- | --- |
| [AudioMsgFileInfo](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-audiomsgfileinfo-csharp-0000001783640773) | 语音消息文件时长和大小。 |

**Sample Code**

```
AudioMsgFileInfo audioMsgFileInfo = gameMediaEngine.GetAudioMsgFileInfo("xxx/xxx/20231130XXXXX.m4a");
```

#### GetAudioMsgFileInfo

| Method |
| --- |
| public abstract AudioMsgFileInfo GetAudioMsgFileInfo(string filePath, OpenHarmonyJSCallback callback) 获取语音消息文件时长和大小。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 获取音频文件信息的文件路径。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.GetAudioMsgFileInfo("xxx/xxx/20231130XXXXX.m4a", new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string audioMsgFileInfo = data.Get<string>("data"); 
    // 处理业务逻辑
}));
```

#### StartDetectAudioFile

| Method |
| --- |
| public abstract void StartDetectAudioFile(string fileId) 风控送检语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 语音消息音频文件ID。 |

**Sample Code**

```
gameMediaEngine.StartDetectAudioFile(14123xxx32452345435);
```

#### PlayLocalAudioClip

| Method |
| --- |
| public abstract int PlayLocalAudioClip([LocalAudioInfo](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-localaudioinfo-csharp-0000001678929513) localAudioInfo) 播放本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| localAudioInfo | 播放本地音效文件参数对象。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
LocalAudioInfo localAudioInfo = new LocalAudioInfo();
localAudioInfo.SoundId = 1;
localAudioInfo.Volume = 100;
String filePath = "xxx/xxx/20231130XXXXX.m4a";
localAudioInfo.FilePath = filePath;
localAudioInfo.Loop = 1;
int result = gameMediaEngine.PlayLocalAudioClip(localAudioInfo);
```

#### PlayLocalAudioClip

| Method |
| --- |
| public abstract void PlayLocalAudioClip([LocalAudioInfo](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-localaudioinfo-csharp-0000001678929513) localAudioInfo, OpenHarmonyJSCallback callback) 播放本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| localAudioInfo | 播放本地音效文件参数对象。 |
| callback | 异步回调函数。 |

**Sample Code**

```
LocalAudioInfo localAudioInfo = new LocalAudioInfo();
localAudioInfo.SoundId = 1;
localAudioInfo.Volume = 100;
String filePath = "xxx/xxx/20231130XXXXX.m4a";
localAudioInfo.FilePath = filePath;
localAudioInfo.Loop = 1;
gameMediaEngine.PlayLocalAudioClip(localAudioInfo, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    int result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### PauseLocalAudioClip

| Method |
| --- |
| public abstract int PauseLocalAudioClip(int soundId) 暂停播放指定的本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.PauseLocalAudioClip(1);
```

#### PauseLocalAudioClip

| Method |
| --- |
| public abstract int PauseLocalAudioClip(int soundId, OpenHarmonyJSCallback callback) 暂停播放指定的本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.PauseLocalAudioClip(1, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    int result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### PauseAllLocalAudioClips

| Method |
| --- |
| public abstract int PauseAllLocalAudioClips() 暂停播放所有本地音效。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.PauseAllLocalAudioClips();
```

#### PauseAllLocalAudioClips

| Method |
| --- |
| public abstract int PauseAllLocalAudioClips(OpenHarmonyJSCallback callback) 暂停播放所有本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.PauseAllLocalAudioClips(new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### ResumeLocalAudioClip

| Method |
| --- |
| public abstract int ResumeLocalAudioClip(int soundId) 从暂停中恢复播放本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.ResumeLocalAudioClip(1);
```

#### ResumeLocalAudioClip

| Method |
| --- |
| public abstract int ResumeLocalAudioClip(int soundId, OpenHarmonyJSCallback callback) 从暂停中恢复播放本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.ResumeLocalAudioClip(1, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    int result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### ResumeAllLocalAudioClips

| Method |
| --- |
| public abstract int ResumeAllLocalAudioClips() 从暂停中恢复播放所有本地音效。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.ResumeAllLocalAudioClips();
```

#### ResumeAllLocalAudioClips

| Method |
| --- |
| public abstract int ResumeAllLocalAudioClips(OpenHarmonyJSCallback callback) 从暂停中恢复播放所有本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 异步回调函数。 |

Sample Code

```
gameMediaEngine.ResumeAllLocalAudioClips(new OpenHarmonyJSCallback(args => { 
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### StopLocalAudioClip

| Method |
| --- |
| public abstract int StopLocalAudioClip(int soundId) 停止播放指定的本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.StopLocalAudioClip(1);
```

#### StopLocalAudioClip

| Method |
| --- |
| public abstract int StopLocalAudioClip(int soundId, OpenHarmonyJSCallback callback) 停止播放指定的本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.StopLocalAudioClip(1, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    int result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### StopAllLocalAudioClips

| Method |
| --- |
| public abstract int StopAllLocalAudioClips() 停止播放所有本地音效。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.StopAllLocalAudioClips();
```

#### StopAllLocalAudioClips

| Method |
| --- |
| public abstract int StopAllLocalAudioClips(OpenHarmonyJSCallback callback) 停止播放所有本地音效。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.StopAllLocalAudioClips(new OpenHarmonyJSCallback(args => { 
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### SetVolumeOfLocalAudioClip

| Method |
| --- |
| public abstract int SetVolumeOfLocalAudioClip(int soundId, int volume) 设置指定的本地音效音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |
| volume | 指定的本地音效音量系数，取值范围[0, 100]，默认值100。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.SetVolumeOfLocalAudioClip(1, 100);
```

#### SetVolumeOfLocalAudioClip

| Method |
| --- |
| public abstract int SetVolumeOfLocalAudioClip(int soundId, int volume, OpenHarmonyJSCallback callback) 设置指定的本地音效音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |
| volume | 指定的本地音效音量系数，取值范围[0, 100]，默认值100。 |
| callback | 异步回调函数。 |

Sample Code

```
gameMediaEngine.SetVolumeOfLocalAudioClip(1, 100, new OpenHarmonyJSCallback(args => { 
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### SetLocalAudioClipsVolume

| Method |
| --- |
| public abstract int SetLocalAudioClipsVolume(int volume) 设置所有本地音效的音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| volume | 所有本地音效的音量系数，取值范围[0, 100]，默认值100。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.SetLocalAudioClipsVolume(100);
```

#### SetLocalAudioClipsVolume

| Method |
| --- |
| public abstract int SetLocalAudioClipsVolume(int volume, OpenHarmonyJSCallback callback) 设置所有本地音效的音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| volume | 所有本地音效的音量系数，取值范围[0, 100]，默认值100。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.SetLocalAudioClipsVolume(100, new OpenHarmonyJSCallback(args => { 
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### GetVolumeOfLocalAudioClip

| Method |
| --- |
| public abstract int GetVolumeOfLocalAudioClip(int soundId) 获取指定的本地音效音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |

**Return**

| Type | Description |
| --- | --- |
| int | 指定的本地音效音量系数，如返回-1则为接口调用失败。 |

**Sample Code**

```
int result = gameMediaEngine.GetVolumeOfLocalAudioClip(1);
```

#### GetVolumeOfLocalAudioClip

| Method |
| --- |
| public abstract int GetVolumeOfLocalAudioClip(int soundId, OpenHarmonyJSCallback callback) 获取指定的本地音效音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.GetVolumeOfLocalAudioClip(1, new OpenHarmonyJSCallback(args => { 
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### GetLocalAudioClipsVolume

| Method |
| --- |
| public abstract int GetLocalAudioClipsVolume() 获取所有本地音效的音量系数。 |

**Return**

| Type | Description |
| --- | --- |
| int | 所有本地音效的音量系数，如返回-1则为接口调用失败。 |

**Sample Code**

```
int result = gameMediaEngine.GetLocalAudioClipsVolume();
```

#### GetLocalAudioClipsVolume

| Method |
| --- |
| public abstract int GetLocalAudioClipsVolume(OpenHarmonyJSCallback callback) 获取所有本地音效的音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.GetLocalAudioClipsVolume(new OpenHarmonyJSCallback(args => { 
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### SetAudioRecvRange

| Method |
| --- |
| public abstract int SetAudioRecvRange(int range) 设置范围语音的接收范围。 |

**Parameters**

| Name | Description |
| --- | --- |
| range | 范围语音的接收范围，大于等于0。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.SetAudioRecvRange(100);
```

#### SetAudioRecvRange

| Method |
| --- |
| public abstract int SetAudioRecvRange(int range, OpenHarmonyJSCallback callback) 设置范围语音的接收范围。 |

**Parameters**

| Name | Description |
| --- | --- |
| range | 范围语音的接收范围，大于等于0。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.SetAudioRecvRange(100, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    int result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### UpdateSelfPosition

| Method |
| --- |
| public abstract int UpdateSelfPosition([SelfPosition](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-selfposition-csharp-0000001673521240) selfPosition) 更新自身位置。 |

**Parameters**

| Name | Description |
| --- | --- |
| selfPosition | 自身在世界坐标系中的坐标和朝向。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
SelfPosition selfPosition = new SelfPosition();
selfPosition.Position = new PlayerPosition(0, 0, 0);
selfPosition.Forward = 0;
selfPosition.Up = 0;
selfPosition.Right = 0;
int result = gameMediaEngine.UpdateSelfPosition(selfPosition);
```

#### UpdateSelfPosition

| Method |
| --- |
| public abstract int UpdateSelfPosition([SelfPosition](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-selfposition-csharp-0000001673521240) selfPosition, OpenHarmonyJSCallback callback) 更新自身位置。 |

**Parameters**

| Name | Description |
| --- | --- |
| selfPosition | 自身在世界坐标系中的坐标和朝向。 |
| callback | 异步回调函数。 |

**Sample Code**

```
SelfPosition selfPosition = new SelfPosition();
selfPosition.Position = new PlayerPosition(0, 0, 0);
selfPosition.Forward = 0;
selfPosition.Up = 0;
selfPosition.Right = 0;
gameMediaEngine.UpdateSelfPosition(selfPosition, new OpenHarmonyJSCallback(args => { 
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### UpdateRemotePosition

| Method |
| --- |
| public abstract int UpdateRemotePosition([RemotePlayerPosition](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-remoteplayerposition-csharp-0000001721440693)[] positions) 更新其他玩家的位置坐标。 |

**Parameters**

| Name | Description |
| --- | --- |
| positions | 其他玩家在世界坐标系中的坐标。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
RemotePlayerPosition remotePlayerPosition = new RemotePlayerPosition();
remotePlayerPosition.OpenId = "14123***2134";
remotePlayerPosition.Position = new PlayerPosition(0, 0, 0);
mPlayerList.Add(remotePlayerPosition);
int result = gameMediaEngine.UpdateRemotePosition(mPlayerList);
```

#### UpdateRemotePosition

| Method |
| --- |
| public abstract int UpdateRemotePosition([RemotePlayerPosition](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-remoteplayerposition-csharp-0000001721440693)[] positions, OpenHarmonyJSCallback callback) 更新其他玩家的位置坐标。 |

**Parameters**

| Name | Description |
| --- | --- |
| positions | 其他玩家在世界坐标系中的坐标。 |
| callback | 异步回调函数。 |

**Sample Code**

```
RemotePlayerPosition remotePlayerPosition = new RemotePlayerPosition();
remotePlayerPosition.OpenId = "14123***2134";
remotePlayerPosition.Position = new PlayerPosition(0, 0, 0);
mPlayerList.Add(remotePlayerPosition);
gameMediaEngine.UpdateRemotePosition(targetPositions, new OpenHarmonyJSCallback(args => { 
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### ClearAllRemotePositions

| Method |
| --- |
| public abstract void ClearAllRemotePositions() 清理其他所有玩家的位置坐标。 |

**Sample Code**

```
int result = gameMediaEngine.ClearAllRemotePositions();
```

#### ClearRemotePlayerPosition

| Method |
| --- |
| public abstract void ClearRemotePlayerPosition(string openId) 清理其他指定玩家的位置坐标。 |

**Parameters**

| Name | Description |
| --- | --- |
| openId | 被清理玩家的ID。 |

**Sample Code**

```
int result = gameMediaEngine.ClearRemotePlayerPosition("123***1324123");
```

#### InitSpatialSound

| Method |
| --- |
| public abstract int InitSpatialSound() 初始化3D音效。 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.InitSpatialSound();
```

#### EnableSpatialSound

| Method |
| --- |
| public abstract int EnableSpatialSound(string roomId, bool enable) 开启/关闭3D音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| enable | 是否开启3D音效。 true：开启 false：关闭 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.EnableSpatialSound("2134***1234", true);
```

#### EnableSpatialSound

| Method |
| --- |
| public abstract int EnableSpatialSound(string roomId, bool enable, OpenHarmonyJSCallback callback) 开启/关闭3D音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| enable | 是否开启3D音效。 true：开启 false：关闭 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.EnableSpatialSound("2134***1234", true, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    int result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### IsEnableSpatialSound

| Method |
| --- |
| public abstract bool IsEnableSpatialSound(string roomId) 获取3D音效的开启状态。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |

**Return**

| Type | Description |
| --- | --- |
| bool | 3D音效的开启状态。 true：开启 false：关闭 |

**Sample Code**

```
boolean isEnableSpatialSound = gameMediaEngine.IsEnableSpatialSound("213***2134");
```

#### IsEnableSpatialSound

| Method |
| --- |
| public abstract bool IsEnableSpatialSound(string roomId, OpenHarmonyJSCallback callback) 获取3D音效的开启状态。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.IsEnableSpatialSound("213***2134", new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### EnableVoiceConversion

| Method |
| --- |
| public abstract int EnableVoiceConversion(string roomId, int voiceType) 设置房间变声类型。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| voiceType | 变声类型。 0：原声，表示关闭变声 1：机器人音 2：怪兽音 3：萝莉音 4：大叔音 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
gameMediaEngine.EnableVoiceConversion(roomId, voiceType)
```

#### EnableVoiceConversion

| Method |
| --- |
| public abstract void EnableVoiceConversion(string roomId, int voiceType, OpenHarmonyJSCallback callback) 设置房间变声类型。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| voiceType | 变声类型。 0：原声，表示关闭变声 1：机器人音 2：怪兽音 3：萝莉音 4：大叔音 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.EnableVoiceConversion("12345***789", 0, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    int result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### GetVoiceConversionType

| Method |
| --- |
| public abstract int GetVoiceConversionType(string roomId) 获取房间变声类型。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |

**Return**

| Type | Description |
| --- | --- |
| int | 变声类型。 0：原声 1：机器人音 2：怪兽音 3：萝莉音 4：大叔音 |

**Sample Code**

```
gameMediaEngine. GetVoiceConversionType(roomId)
```

#### GetVoiceConversionType

| Method |
| --- |
| public abstract void GetVoiceConversionType(string roomId, OpenHarmonyJSCallback callback) 获取房间变声类型。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.GetVoiceConversionType("12345***789”, new OpenHarmonyJSCallback(args =>{
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### EnableEarsBack

| Method |
| --- |
| public abstract int EnableEarsBack(bool enable) 开启/关闭耳返。 |

**Parameters**

| Name | Description |
| --- | --- |
| enable | 是否开启耳返。 true：开启 false：不开启 |

**Return**

| Type | Description |
| --- | --- |
| int | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gamemme-gmmeerror-csharp-0000001276063981#section1619765135818)则表示失败。 |

**Sample Code**

```
gameMediaEngine.EnableEarsBack(enable)
```

#### EnableEarsBack

| Method |
| --- |
| public abstract int EnableEarsBack(bool enable, OpenHarmonyJSCallback callback) 开启/关闭耳返。 |

**Parameters**

| Name | Description |
| --- | --- |
| enable | 是否开启耳返。 true：开启 false：不开启 |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.EnableEarsBack(true, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    int result = data.Get<int>("data");
    // 处理业务逻辑
}));
```

#### IsEarsBackEnable

| Method |
| --- |
| public abstract bool IsEarsBackEnable() 耳返是否已开启。 |

**Return**

| Type | Description |
| --- | --- |
| bool | 耳返是否已开启。 true：已开启 false：未开启 |

**Sample Code**

```
gameMediaEngine.IsEarsBackEnable()
```

#### IsEarsBackEnable

| Method |
| --- |
| public abstract bool IsEarsBackEnable(OpenHarmonyJSCallback callback) 耳返是否已开启。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.IsEarsBackEnable(new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string result = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### SubscribeRtmChannel

| Method |
| --- |
| public abstract void SubscribeRtmChannel([SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/subscribertmchannelreq-csharp-0000001721868062) req) 订阅RTM频道。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 订阅RTM频道请求。 |

**Sample Code**

```
SubscribeRtmChannelReq req = new SubscribeRtmChannelReq();
req.ChannelId = "2134***23453";
gameMediaEngine.SubscribeRtmChannel(req);
```

#### UnSubscribeRtmChannel

| Method |
| --- |
| public abstract void UnSubscribeRtmChannel([UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/unsubscribertmchannelreq-csharp-0000001769587265) req) 取消订阅RTM频道。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 取消订阅RTM频道请求。 |

**Sample Code**

```
UnSubscribeRtmChannelReq req = new UnSubscribeRtmChannelReq();
req.ChannelId = curChannelId;
gameMediaEngine.UnSubscribeRtmChannel(req);
```

#### PublishRtmPeerMessage

| Method |
| --- |
| public abstract string PublishRtmPeerMessage([PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/publishrtmpeermessagereq-csharp-0000001769667977) req) 发送RTM点对点消息。 |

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
string clientMsgId = gameMediaEngine.PublishRtmPeerMessage(req);
```

#### PublishRtmPeerMessage

| Method |
| --- |
| public abstract string PublishRtmPeerMessage([PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/publishrtmpeermessagereq-csharp-0000001769667977) req, OpenHarmonyJSCallback callback) 发送RTM点对点消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 发送RTM点对点消息请求。 |
| callback | 异步回调函数。 |

**Sample Code**

```
PublishRtmPeerMessageReq req = new PublishRtmPeerMessageReq();
req.PeerId = "1234***21345";
req.MessageType = 1;
req.MessageString = "点对点内容";
req.MessageBytes = Encoding.Unicode.GetBytes("xxxxx");
gameMediaEngine.PublishRtmPeerMessage(req, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string clientMsgId = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### PublishRtmChannelMessage

| Method |
| --- |
| public abstract string PublishRtmChannelMessage([PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/publishrtmchannelmessagereq-csharp-0000001722027502) req) 发布RTM频道消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 发布RTM频道消息请求。 |

**Return**

| Type | Description |
| --- | --- |
| string | 客户端发布RTM频道消息生成的唯一标识。 |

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
string clientMsgId = gameMediaEngine.PublishRtmChannelMessage(req);
```

#### PublishRtmChannelMessage

| Method |
| --- |
| public abstract string PublishRtmChannelMessage([PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/publishrtmchannelmessagereq-csharp-0000001722027502) req, OpenHarmonyJSCallback callback) 发布RTM频道消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 发布RTM频道消息请求。 |
| callback | 异步回调函数。 |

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
gameMediaEngine.PublishRtmChannelMessage(req, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string clientMsgId = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### SetRtmChannelPlayerProperties

| Method |
| --- |
| public abstract void SetRtmChannelPlayerProperties([SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/setrtmchannelplayerpropertiesreq-csharp-0000001721868074) req) 设置RTM频道内玩家自定义属性。 |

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
gameMediaEngine.SetRtmChannelPlayerProperties(req);
```

#### GetRtmChannelPlayerProperties

| Method |
| --- |
| public abstract void GetRtmChannelPlayerProperties([GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/getrtmchannelplayerpropertiesreq-csharp-0000001769587277) req) 查询RTM频道内玩家自定义属性。 |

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
gameMediaEngine.GetRtmChannelPlayerProperties(req);
```

#### DeleteRtmChannelPlayerProperties

| Method |
| --- |
| public abstract void DeleteRtmChannelPlayerProperties([DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/deletertmchannelplayerpropertiesreq-csharp-0000001721868078) req) 删除RTM频道内玩家自定义属性。 |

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
gameMediaEngine.DeleteRtmChannelPlayerProperties(req);
```

#### SetRtmChannelProperties

| Method |
| --- |
| public abstract void SetRtmChannelProperties([SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/setrtmchannelpropertiesreq-csharp-0000001721868082) req) 设置RTM频道自定义属性。 |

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
gameMediaEngine.SetRtmChannelProperties(req);
```

#### GetRtmChannelProperties

| Method |
| --- |
| public abstract void GetRtmChannelProperties([GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/getrtmchannelpropertiesreq-csharp-0000001769587285) req) 查询RTM频道自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 查询RTM频道自定义属性请求。 |

**Sample Code**

```
GetRtmChannelPropertiesReq req = new GetRtmChannelPropertiesReq();
req.ChannelId = "1243***2345345";
gameMediaEngine.GetRtmChannelProperties(req);
```

#### DeleteRtmChannelProperties

| Method |
| --- |
| public abstract void DeleteRtmChannelProperties([DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/deletertmchannelpropertiesreq-csharp-0000001721868086) req) 删除RTM频道自定义属性。 |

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
gameMediaEngine.DeleteRtmChannelProperties(req);
```

#### GetRtmSubscribedChannelInfo

| Method |
| --- |
| public abstract GetRtmSubscribedChannelInfoResult GetRtmSubscribedChannelInfo() 查询已订阅的RTM频道列表信息。 |

**Return**

| Type | Description |
| --- | --- |
| [GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/getrtmsubscribedchannelinforesult-csharp-0000001722027526) | 查询已订阅的RTM频道列表信息回调结果。 |

**Sample Code**

```
GetRtmSubscribedChannelInfoResult rtmSubscribedChannelInfoResult = gameMediaEngine.GetRtmSubscribedChannelInfo();
```

#### GetRtmSubscribedChannelInfo

| Method |
| --- |
| public abstract GetRtmSubscribedChannelInfoResult GetRtmSubscribedChannelInfo(OpenHarmonyJSCallback callback) 查询已订阅的RTM频道列表信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 异步回调函数。 |

**Sample Code**

```
gameMediaEngine.GetRtmSubscribedChannelInfo(new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string rtmSubscribedChannelInfoResult = data.Get<string>("data");
    // 处理业务逻辑
}));
```

#### GetRtmChannelInfo

| Method |
| --- |
| public abstract void GetRtmChannelInfo([GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/getrtmchannelinforeq-csharp-0000001721868090) req) 查询RTM频道信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| req | 查询RTM频道信息请求。 |

**Sample Code**

```
GetRtmChannelInfoReq req = new GetRtmChannelInfoReq();
req.ChannelId = "1243***2345345";
req.ReturnMembers = true;
gameMediaEngine.GetRtmChannelInfo(req);
```

#### GetRtmChannelHistoryMessages

| Method |
| --- |
| public abstract void GetRtmChannelHistoryMessages([GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/getrtmchannelhistorymessagesreq-csharp-0000001721868094) req) 查询RTM频道历史消息。 |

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
gameMediaEngine.GetRtmChannelHistoryMessages(req);
```
