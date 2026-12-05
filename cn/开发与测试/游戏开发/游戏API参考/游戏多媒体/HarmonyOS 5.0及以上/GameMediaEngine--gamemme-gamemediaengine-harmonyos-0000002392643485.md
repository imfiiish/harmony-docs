---
title: "GameMediaEngine"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-harmonyos-0000002392643485
fileName: gamemme-gamemediaengine-harmonyos-0000002392643485
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上"
updated: "2026-10-26 08:59:35"
---
# GameMediaEngine

| Class Info |
| --- |
| export class GameMediaEngine 游戏多媒体对象。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| Promise<GameMediaEngine> | [create](#section366172114616)(options: [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-harmonyos-0000002392643493), eventHandler: [EventHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventhandler-harmonyos-0000002392723353)) 创建游戏多媒体对象。 |
| Promise<void> | [destroy](#section36632216465)() 销毁游戏多媒体对象。 |
| Promise<void> | [joinTeamRoom](#section681610210110)(roomId: string) 加入小队语音房间。 |
| Promise<void> | [joinNationalRoom](#section149600319310)(roomId: string, roleType: number) 加入国战语音房间。 |
| Promise<void> | [joinRangeRoom](#section55155121859)(roomId: string) 加入范围语音房间。 |
| Promise<number> | [updateSelfPosition](#section11572124810519)(selfPosition: [SelfPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-selfposition-harmonyos-0000002392723365)) 更新自身的位置信息。 |
| Promise<number> | [updateRemotePosition](#section3976836369)(remotePlayerPositions: [RemotePlayerPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-remoteplayerposition-harmonyos-0000002358963504)[]) 更新其他玩家的位置信息。 |
| Promise<number> | [setAudioRecvRange](#section35878131182)(range: number) 设置语音接收范围。 |
| Promise<number> | [clearRemotePlayerPosition](#section185619282094)(openId: string) 清理其他指定玩家的位置信息。 |
| Promise<number> | [clearAllRemotePositions](#section859216551087)() 清理其他所有玩家的位置信息。 |
| Promise<void> | [switchRoom](#section152623252033)(roomId: string) 切换房间。 |
| Promise<void> | [transferOwner](#section876624518313)(roomId: string, ownerId: string) 转让房主。 |
| Promise<void> | [leaveRoom](#section12973194414512)(roomId: string, ownerId?: string) 玩家离开房间，或房主离开房间并指定新房主。 |
| Promise<Room> | [getRoom](#section129432591757)(roomId: string) 获取房间信息。 |
| Promise<number> | [enableMic](#section1221419101663)(isEnabled: boolean) 开启玩家自身麦克风。 |
| Promise<number> | [adjustPlaybackVolume](#section13405102019395)(volume: number) 设置扬声器播放音量。 |
| Promise<void> | [mutePlayer](#section6103202018610)(roomId: string, openId: string, isMuted: boolean) 屏蔽指定玩家语音。 |
| Promise<void> | [muteAllPlayers](#section1584715461869)(roomId: string, isMuted: boolean) 屏蔽其他全部玩家。 |
| Promise<void> | [forbidPlayer](#section199764542612)(roomId: string, openId: string, isForbidden: boolean) 房主禁言指定玩家。 |
| Promise<void> | [forbidAllPlayers](#section142231734714)(roomId: string, isForbidden: boolean) 房主禁言其他所有玩家。 |
| Promise<void> | [startDetectAudioFile](#section96939502356)(fileId: string) 风控送检语音消息文件。 |
| Promise<void> | [startRecordAudioToText](#section136231037195510)(voiceParam: [VoiceParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/voiceparam-harmonyos-0000002392643585)) 开始录音转文字。 |
| Promise<void> | [stopRecordAudioToText](#section1610815395556)() 停止录音转文字。 |
| Promise<void> | [enableSpeakersDetection](#section927910184710)(roomId: string, interval: number) 开启音量回调，用于获取当前房间发言玩家。 |
| Promise<number> | [enableSpatialSound](#section155573113218)(roomId: string, enable: boolean) 开启/关闭3D音效。 |
| Promise<boolean> | [isEnableSpatialSound](#section7584611355)(roomId: string) 获取3D音效的开启状态。 |
| Promise<number> | [enableVoiceConversion](#section1697917281186)(roomId: string, voiceType: [VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)) 开启/关闭变声。 |
| Promise<[VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)> | [getVoiceConversionType](#section185397466105)(roomId: string) 获取变声类型。 |
| Promise<number> | [enableEarsBack](#section1517010421127)(enable: boolean) 开启/关闭耳返。 |
| Promise<boolean> | [isEarsBackEnable](#section777841881417)() 耳返是否开启。 |
| Promise<void> | [subscribeRtmChannel](#section5231817151019)(req: [SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelreq-harmonyos-0000002392643517)) 订阅频道。 |
| Promise<void> | [unSubscribeRtmChannel](#section33663615175)(req: [UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelreq-harmonyos-0000002392723381)) 取消订阅RTM频道。 |
| Promise<string> | [publishRtmPeerMessage](#section626619454195)(req: [PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessagereq-harmonyos-0000002359123424)) 发送RTM点对点消息。 |
| Promise<string> | [publishRtmChannelMessage](#section19181114121418)(req: [PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessagereq-harmonyos-0000002358963520)) 发布RTM频道消息。 |
| Promise<void> | [setRtmChannelPlayerProperties](#section172701632195318)(req: [SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-harmonyos-0000002392643533)) 设置RTM频道内玩家自定义属性。 |
| Promise<void> | [getRtmChannelPlayerProperties](#section687712538537)(req: [GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-harmonyos-0000002392723405)) 查询RTM频道内玩家自定义属性。 |
| Promise<void> | [deleteRtmChannelPlayerProperties](#section381417715410)(req: [DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-harmonyos-0000002392643541)) 删除RTM频道内玩家自定义属性。 |
| Promise<void> | [setRtmChannelProperties](#section168610195543)(req: [SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-harmonyos-0000002392643549)) 设置RTM频道自定义属性。 |
| Promise<void> | [getRtmChannelProperties](#section198061235105412)(req: [GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-harmonyos-0000002392723425)) 查询RTM频道自定义属性。 |
| Promise<void> | [deleteRtmChannelProperties](#section1727044935412)(req: [DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-harmonyos-0000002392643557)) 删除RTM频道自定义属性。 |
| Promise<[GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-harmonyos-0000002358963568)> | [getRtmSubscribedChannelInfo](#section78665154216)() 查询已订阅RTM频道信息。 |
| Promise<void> | [getRtmChannelInfo](#section18268174772317)(req: [GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-harmonyos-0000002392643561)) 查询RTM频道信息。 |
| Promise<void> | [getRtmChannelHistoryMessages](#section159991595542)(req: [GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-harmonyos-0000002359123464)) 查询RTM频道历史消息。 |
| Promise<void> | [startRecordAudioMsg](#section415117411091)(filePath: string, voiceType?: [VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)) 开始录制语音消息。 |
| Promise<void> | [stopRecordAudioMsg](#section17819104310917)() 停止录制语音消息。 |
| Promise<void> | [uploadAudioMsgFile](#section66813455911)(filePath: string, msTimeout:number) 上传语音消息文件。 |
| Promise<void> | [downloadAudioMsgFile](#section11348125741317)(fileId: string, filePath: string, msTimeout:number) 下载语音消息文件。 |
| Promise<void> | [playAudioMsg](#section1972154910919)(filePath: string) 播放语音消息。 |
| Promise<void> | [stopPlayAudioMsg](#section1223514518912)() 停止播放语音消息。 |
| Promise<[AudioMsgFileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-audiomsgfileinfo-harmonyos-0000002392723453)> | [getAudioMsgFileInfo](#section1465081415)(filePath: string) 获取语音消息文件时长和大小。 |
| Promise<number> | [playLocalAudioClip](#section43433259718)(localAudioInfo: LocalAudioInfo) 播放本地音效。 |
| Promise<number> | [pauseLocalAudioClip](#section992018344713)(int soundId) 暂停播放指定的本地音效。 |
| Promise<number> | [pauseAllLocalAudioClips](#section1891015149619)() 暂停播放所有本地音效。 |
| Promise<number> | [resumeLocalAudioClip](#section157188236618)(int soundId) 从暂停中恢复播放指定的本地音效。 |
| Promise<number> | [resumeAllLocalAudioClips](#section355711301766)() 从暂停中恢复播放所有本地音效。 |
| Promise<number> | [stopLocalAudioClip](#section123014361964)(int soundId) 停止播放指定的本地音效。 |
| Promise<number> | [stopAllLocalAudioClips](#section175414420615)() 停止播放所有本地音效。 |
| Promise<number> | [setVolumeOfLocalAudioClip](#section15621164715619)(int soundId, int volume) 设置指定的本地音效音量系数。 |
| Promise<number> | [setLocalAudioClipsVolume](#section266115217610)(int volume) 设置所有本地音效的音量系数。 |
| Promise<number> | [getVolumeOfLocalAudioClip](#section1478113577613)(int soundId) 获取指定的本地音效音量系数。 |
| Promise<number> | [getLocalAudioClipsVolume](#section135661021079)() 获取所有本地音效的音量系数。 |

#### Methods

#### create

| Method |
| --- |
| create(options: [EngineCreateParams](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-enginecreateparams-harmonyos-0000002392643493), eventHandler: [EventHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventhandler-harmonyos-0000002392723353)) 创建游戏多媒体对象。 |

**Parameters**

| Name | Description |
| --- | --- |
| options | 多媒体对象创建参数。 |
| eventHandler | 事件回调。 |

Return

| Type | Description |
| --- | --- |
| Promise<GameMediaEngine> | 创建的游戏多媒体对象。 |

Sample Code

```
const options: EngineCreateParams = {
  context：UIAbilityContext,
  openId: '123',
  appId: '1230987',
  clientId: '1a2b3c**4d5e6f',
  clientSecret: 'a0b9c8***d7e6f5'
};
let eventHandler : EventHandler = EventHandlerImpl.GetInstance();
const gameMediaEngine = await GameMediaEngine.create(options, eventHandler);
```

#### destroy

| Method |
| --- |
| destroy(): Promise<void> 销毁游戏多媒体对象。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
GameMediaEngine.destroy();
```

#### joinTeamRoom

| Method |
| --- |
| joinTeamRoom(roomId: string): Promise<void> 加入小队语音房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 自定义的房间ID，由数字（0~9）、大小写字母（A~Z, a~z）或下划线（_）组成的最大长度为32的字符串。 |

**Sample Code**

```
gameMediaEngine.joinTeamRoom("123***234");
```

#### joinNationalRoom

| Method |
| --- |
| joinNationalRoom(roomId: string, roleType: number): Promise<void> 加入国战语音房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 自定义的房间ID，由数字（0~9）、大小写字母（A~Z, a~z）或下划线（_）组成的最大长度为32的字符串。 |
| roleType | 玩家角色。 1：指挥官2：群众 |

**Sample Code**

```
gameMediaEngine.joinNationalRoom("123***234", 1);
```

#### joinRangeRoom

| Method |
| --- |
| joinRangeRoom(roomId: string): Promise<void> 加入范围语音房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 自定义的房间ID，由数字（0~9）、大小写字母（A~Z, a~z）或下划线（_）组成的最大长度为32的字符串。 |

**Sample Code**

```
gameMediaEngine.joinRangeRoom("123***234");
```

#### updateSelfPosition

| Method |
| --- |
| updateSelfPosition(selfPosition: [SelfPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-selfposition-harmonyos-0000002392723365)): Promise<number> 更新自身位置。 |

**Parameters**

| Name | Description |
| --- | --- |
| position | 自身在世界坐标系中的坐标和朝向。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.updateSelfPosition(selfPosition);
```

#### updateRemotePosition

| Method |
| --- |
| updateRemotePosition(remotePlayerPositions: [RemotePlayerPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-remoteplayerposition-harmonyos-0000002358963504)[]): Promise<number> 更新其他玩家位置。 |

**Parameters**

| Name | Description |
| --- | --- |
| positionList | 其他玩家在世界坐标系中的坐标。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.updateRemotePosition(positions);
```

#### setAudioRecvRange

| Method |
| --- |
| setAudioRecvRange(range: number): Promise<number> 设置语音接收范围。 |

**Parameters**

| Name | Description |
| --- | --- |
| range | 语音接收范围，大于等于0。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.setAudioRecvRange(Number(range));
```

#### clearRemotePlayerPosition

| Method |
| --- |
| clearRemotePlayerPosition(openId: string): Promise<number> 清理指定玩家的位置信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| openId | 指定玩家的ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.clearRemotePlayerPosition(openId);
```

#### clearAllRemotePositions

| Method |
| --- |
| clearAllRemotePositions(): Promise<number> 清理其他所有玩家的位置信息。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.clearAllRemotePositions();
```

#### switchRoom

| Method |
| --- |
| switchRoom(roomId: string): Promise<void> 切换房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 待切换房间的ID。 |

**Sample Code**

```
gameMediaEngine.switchRoom("123***213412");
```

#### transferOwner

| Method |
| --- |
| transferOwner(roomId: string, ownerId: string): Promise<void> 转让房主。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| ownerId | 指定的下任房主ID。 |

**Sample Code**

```
gameMediaEngine.transferOwner("123***54324", "213***3245");
```

#### leaveRoom

| Method |
| --- |
| leaveRoom(roomId: string, ownerId?: string): Promise<void> 玩家离开房间，或房主离开房间并指定新房主。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 离开房间的ID。 |
| ownerId | 指定下任房主的玩家ID。 说明： 普通玩家离开房间时，传null、空字符串或不传即可。房主离开房间时，传null、空字符串或不传则表示随机指定新房主。 |

**Sample Code**

```
gameMediaEngine.leaveRoom("1234***1234", null);
```

#### getRoom

| Method |
| --- |
| getRoom(roomId: string): Promise<Room> 获取指定房间的房间信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<Room> | 指定房间的房间信息。 |

**Sample Code**

```
Room roomInfo = await gameMediaEngine.getRoom("123***2345345");
```

#### enableMic

| Method |
| --- |
| enableMic(isEnabled: boolean): Promise<number> 开启玩家自身麦克风。 |

**Parameters**

| Name | Description |
| --- | --- |
| isEnabled | 是否开启玩家自身麦克风。 true：是false：否 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
int result = gameMediaEngine.enableMic(true);
```

#### adjustPlaybackVolume

| Method |
| --- |
| adjustPlaybackVolume(volume: number): Promise<number> 设置扬声器播放音量，即调整房间扬声器播放音量增益值。 |

**Parameters**

| Name | Description |
| --- | --- |
| volume | 扬声器播放音量值，取值范围[0, 100]，默认音量值为10无增益，10以下表示负增益，10以上表示正增益。 说明： 调用此接口设置音量值不影响系统音量。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.adjustPlaybackVolume(100);
```

#### mutePlayer

| Method |
| --- |
| mutePlayer(roomId: string, openId: string, isMuted:boolean): Promise<void> 屏蔽指定玩家语音。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 屏蔽指定玩家的ID。 |
| isMuted | 是否屏蔽指定玩家语音。 true：是false：否 |

**Sample Code**

```
gameMediaEngine.mutePlayer("123***21345", "123***21345", true);
```

#### muteAllPlayers

| Method |
| --- |
| muteAllPlayers(roomId: string, isMuted:boolean): Promise<void> 屏蔽其他所有玩家语音。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| isMuted | 是否屏蔽其他所有玩家语音。 true：是false：否 |

**Sample Code**

```
gameMediaEngine.muteAllPlayers("123***21345", true);
```

#### forbidPlayer

| Method |
| --- |
| forbidPlayer(roomId: string, openId: string, isForbidden: boolean): Promise<void> 房主禁言指定玩家。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 被禁言玩家的ID。 |
| isForbidden | 是否禁言指定玩家。 true：是false：否 |

**Sample Code**

```
gameMediaEngine.forbidPlayer("123***21345", "123***21345", true);
```

#### forbidAllPlayers

| Method |
| --- |
| forbidAllPlayers(roomId: string, isForbidden: boolean): Promise<void> 房主禁言其他所有玩家。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| isForbidden | 是否禁言其他所有玩家。 true：是false：否 |

**Sample Code**

```
gameMediaEngine.forbidAllPlayers("123***21345", true);
```

#### startDetectAudioFile

| Method |
| --- |
| startDetectAudioFile(fileId: string): Promise<void> 风控送检语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 语音消息音频文件ID。 |

**Sample Code**

```
gameMediaEngine.startDetectAudioFile(fileId); // fileId: 语音消息音频文件ID
```

#### startRecordAudioToText

| Method |
| --- |
| startRecordAudioToText(voiceParam: [VoiceParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/voiceparam-harmonyos-0000002392643585)): Promise<void> 开始录音转文字。 |

**Parameters**

| Name | Description |
| --- | --- |
| voiceParam | 音频参数。 |

**Sample Code**

```
gameMediaEngine.startRecordAudioToText(voiceParam); // voiceParam:音频参数
```

#### stopRecordAudioToText

| Method |
| --- |
| stopRecordAudioToText(): Promise<void> 停止录音转文字。 |

**Sample Code**

```
gameMediaEngine.stopRecordAudioToText();
```

#### enableSpeakersDetection

| Method |
| --- |
| enableSpeakersDetection(roomId: string, interval: number): Promise<void> 开启音量回调，用于获取当前房间发言玩家，默认为关闭状态。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| interval | 当前发言玩家列表回调的时间间隔，有效值范围为[100, 10000]，单位: 毫秒。当传入0时，即关闭音量回调。 |

**Sample Code**

```
gameMediaEngine.enableSpeakersDetection("123***21345", 1000);
```

#### enableSpatialSound

| Method |
| --- |
| enableSpatialSound(roomId: string, enable: boolean): Promise<number> 开启/关闭3D音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| enable | 是否开启3D音效。 true：开启false：关闭 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.enableSpatialSound("123***21345", true);
```

#### isEnableSpatialSound

| Method |
| --- |
| isEnableSpatialSound(roomId: string): Promise<boolean> 获取3D音效的开启状态。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<boolean> | 返回结果。 true：3D音效已开启false：3D音效未开启 |

**Sample Code**

```
const status: boolean = await gameMediaEngine.isEnableSpatialSound("123***21345");
```

#### enableVoiceConversion

| Method |
| --- |
| enableVoiceConversion(roomId: string, voiceType: [VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)): Promise<number> 开启/关闭变声。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| voiceType | 变声类型，具体请参见[VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)。 说明： 如变声类型为原声类型，则表示关闭变声。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.enableVoiceConversion("123***21345", VoiceType.ROBOT);
```

#### getVoiceConversionType

| Method |
| --- |
| getVoiceConversionType(roomId: string): Promise<[VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)> 获取变声类型。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<VoiceType> | 当前变声类型，具体请参见[VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)。 |

**Sample Code**

```
const type: VoiceType = gameMediaEngine.getVoiceConversionType("123***21345");
```

#### enableEarsBack

| Method |
| --- |
| enableEarsBack(enable: boolean): Promise<number> 开启/关闭耳返。 |

**Parameters**

| Name | Description |
| --- | --- |
| enable | 是否开启耳返。 true：开启false：不开启 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
gameMediaEngine.enableEarsBack(true);
```

#### isEarsBackEnable

| Method |
| --- |
| isEarsBackEnable(): Promise<boolean> 耳返是否开启。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<boolean> | 返回结果。 true：耳返已开启false：耳返未开启 |

**Sample Code**

```
const status: boolean = await gameMediaEngine.isEarsBackEnable();
```

#### subscribeRtmChannel

| Method |
| --- |
| subscribeRtmChannel(req: SubscribeRtmChannelReq): Promise<void> 订阅频道。 |

**Parameters**

| Name | Description |
| --- | --- |
| [SubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelreq-harmonyos-0000002392643517) | 订阅频道请求对象。 |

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
| [UnSubscribeRtmChannelReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelreq-harmonyos-0000002392723381) | 取消订阅频道请求对象。 |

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
| [PublishRtmPeerMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessagereq-harmonyos-0000002359123424) | 发送RTM点对点消息请求对象。 |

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
| [PublishRtmChannelMessageReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessagereq-harmonyos-0000002358963520) | 发布RTM频道消息请求对象。 |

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
| [SetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-harmonyos-0000002392643533) | 设置RTM频道内玩家自定义属性请求对象。 |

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
| [GetRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-harmonyos-0000002392723405) | 查询RTM频道内玩家自定义属性请求对象。 |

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
| [DeleteRtmChannelPlayerPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesreq-harmonyos-0000002392643541) | 删除RTM频道内玩家自定义属性请求对象。 |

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
| [SetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-harmonyos-0000002392643549) | 设置RTM频道自定义属性请求对象。 |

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
| [GetRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesreq-harmonyos-0000002392723425) | 查询RTM频道自定义属性请求对象。 |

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
| [DeleteRtmChannelPropertiesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-harmonyos-0000002392643557) | 删除RTM频道自定义属性请求对象。 |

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
| Promise<[GetRtmSubscribedChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmsubscribedchannelinforesult-harmonyos-0000002358963568)> | 已订阅的RTM频道信息。 |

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
| [GetRtmChannelInfoReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-harmonyos-0000002392643561) | 查询RTM频道信息请求对象。 |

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
| [GetRtmChannelHistoryMessagesReq](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-harmonyos-0000002359123464) | 查询RTM频道历史消息请求对象。 |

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

#### startRecordAudioMsg

| Method |
| --- |
| startRecordAudioMsg(filePath: string, voiceType?: [VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)): Promise<void> 开始录制语音消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 录制的音频文件本地保存地址。 |
| voiceType | 变声类型，具体请参见[VoiceType](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-voicetype-harmonyos-0000002392723369)。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
const filePath = UIAbilityContext.cacheDir + '/xxx.m4a';
gameMediaEngine.startRecordAudioMsg(filePath);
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
| filePath | 音频文件的待上传路径。 |
| msTimeout | 上传超时时间，单位：毫秒，取值范围[3000, 7000]。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
const filePath = UIAbilityContext.cacheDir + '/xxx.m4a';
gameMediaEngine.uploadAudioMsgFile(filePath, 5000);
```

#### downloadAudioMsgFile

| Method |
| --- |
| downloadAudioMsgFile(fileId: string, filePath: string, msTimeout: number): Promise<void> 下载语音消息文件。 |

**Parameters**

| Name | Description |
| --- | --- |
| fileId | 待下载文件唯一标识，即文件ID。 |
| filePath | 文件下载的存储地址。 |
| msTimeOut | 超时时间，单位：毫秒，取值范围[3000, 7000]。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
const filePath = UIAbilityContext.cacheDir + '/xxx.m4a';
gameMediaEngine.downloadAudioMsgFile('xxxxx', filePath, 5000);
```

#### playAudioMsg

| Method |
| --- |
| playAudioMsg(filePath: string): Promise<void> 播放语音消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 播放语音的文件路径。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
const filePath = UIAbilityContext.cacheDir + '/xxx.m4a';
gameMediaEngine.playAudioMsg(filePath);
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

#### getAudioMsgFileInfo

| Method |
| --- |
| getAudioMsgFileInfo(filePath: string): Promise<AudioMsgFileInfo> 获取语音消息文件时长和大小。 |

**Parameters**

| Name | Description |
| --- | --- |
| filePath | 获取音频文件信息的文件路径。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[AudioMsgFileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-audiomsgfileinfo-harmonyos-0000002392723453)> | 语音消息文件时长和大小。 |

**Sample Code**

```
const gameMediaEngine = await GameMediaEngine.create(options);
const filePath = UIAbilityContext.cacheDir + '/xxx.m4a';
let fileInfo = await gameMediaEngine.getAudioMsgFileInfo(filePath);
```

#### playLocalAudioClip

| Method |
| --- |
| playLocalAudioClip(localAudioInfo: [LocalAudioInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-audiomsgfileinfo-harmonyos-0000002392643581)): Promise<number> 播放本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| localAudioInfo | 播放本地音效文件参数对象。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let localAudioInfo: LocalAudioInfo = {
      soundId: 1, // SoundId:音效ID,大于等于0
      volume: 100, // Volume:音效音量系数,取值范围[0, 100],默认值100
      filePath: ‘/data/data/1.m4a’, // FilePath:音效文件路径,本地路径和网络URL均可
      loop: 1 // Loop：循环播放次数,大于等于0,默认值0表示无限循环
    }
 let result = await gameMediaEngine.playLocalAudioClip(localAudioInfo);
```

#### pauseLocalAudioClip

| Method |
| --- |
| pauseLocalAudioClip(soundId: number): Promise<number> 暂停播放指定的本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let result = await gameMediaEngine.pauseLocalAudioClip(1);
```

#### pauseAllLocalAudioClips

| Method |
| --- |
| pauseAllLocalAudioClips(): Promise<number> 暂停播放所有本地音效。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let result = await gameMediaEngine.pauseAllLocalAudioClips();
```

#### resumeLocalAudioClip

| Method |
| --- |
| resumeLocalAudioClip(soundId: number): Promise<number> 从暂停中恢复播放本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let result = await gameMediaEngine.resumeLocalAudioClip(1);
```

#### resumeAllLocalAudioClips

| Method |
| --- |
| resumeAllLocalAudioClips(): Promise<number> 从暂停中恢复播放所有本地音效。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let result = await gameMediaEngine.resumeAllLocalAudioClips();
```

#### stopLocalAudioClip

| Method |
| --- |
| stopLocalAudioClip(soundId: number): Promise<number> 停止播放指定的本地音效。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let result = await gameMediaEngine.stopLocalAudioClip(1);
```

#### stopAllLocalAudioClips

| Method |
| --- |
| stopAllLocalAudioClips(): Promise<number> 停止播放所有本地音效。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let result = await gameMediaEngine.stopAllLocalAudioClips();
```

#### setVolumeOfLocalAudioClip

| Method |
| --- |
| setVolumeOfLocalAudioClip(soundId: number, volume: number): Promise<number> 设置指定的本地音效音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |
| volume | 指定的本地音效音量系数，取值范围[0, 100]，默认值100。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let result = await gameMediaEngine.setVolumeOfLocalAudioClip(1, 100);
```

#### setLocalAudioClipsVolume

| Method |
| --- |
| setLocalAudioClipsVolume(volume: number): Promise<number> 设置所有本地音效的音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| volume | 所有本地音效的音量系数，取值范围[0, 100]，默认值100。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 返回结果。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |

**Sample Code**

```
let result = await gameMediaEngine.setLocalAudioClipsVolume(100);
```

#### getVolumeOfLocalAudioClip

| Method |
| --- |
| getVolumeOfLocalAudioClip(soundId: number): Promise<number> 获取指定的本地音效音量系数。 |

**Parameters**

| Name | Description |
| --- | --- |
| soundId | 音效ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 指定的本地音效音量系数，如返回小于0或大于100的值则为接口调用失败。 |

**Sample Code**

```
let result = await gameMediaEngine.getVolumeOfLocalAudioClip(1);
```

#### getLocalAudioClipsVolume

| Method |
| --- |
| getLocalAudioClipsVolume(): Promise<number> 获取所有本地音效的音量系数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<number> | 所有本地音效的音量系数，如返回小于0或大于100的值则为接口调用失败。 |

**Sample Code**

```
let result = await gameMediaEngine.getLocalAudioClipsVolume();
```
