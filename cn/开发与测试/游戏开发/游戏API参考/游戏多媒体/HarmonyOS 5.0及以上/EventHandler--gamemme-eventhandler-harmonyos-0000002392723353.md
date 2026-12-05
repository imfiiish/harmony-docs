---
title: "EventHandler"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventhandler-harmonyos-0000002392723353
fileName: gamemme-eventhandler-harmonyos-0000002392723353
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上"
updated: "2026-10-26 08:59:35"
---
# EventHandler

| Interface Info |
| --- |
| export interface EventHandler 游戏多媒体回调。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| void | [onCreate](#section12289737171019)(code: number, msg: string) 创建游戏多媒体实例回调。 |
| void | [onDestroy](#section25132046101118)(code: number, msg: string) 销毁游戏多媒体实例回调。 |
| void | [onJoinTeamRoom](#section1340344613395)(roomId: string, code: number, msg: string) 加入小队语音房间回调。 |
| void | [onJoinNationalRoom](#section169217507391)(roomId: string, code: number, msg: string) 加入国战语音房间回调。 |
| void | [onJoinRangeRoom](#section13637181914113)(roomId: string, code: number, msg: string) 加入范围语音房间回调。 |
| void | [onSwitchRoom](#section551190174014)(roomId: string, code: number, msg: string) 切换房间回调。 |
| void | [onTransferOwner](#section144754436012)(roomId: string, code: number, msg: string) 转让房主回调。 |
| void | [onLeaveRoom](#section18454134013)(roomId: string, code: number, msg: string) 离开房间回调。 |
| void | [onPlayerOnline](#section51202313013)(roomId: string, openId: string) 其他玩家加入房间回调。 |
| void | [onPlayerOffline](#section3571539508)(roomId: string, openId: string) 其他玩家离开房间回调。 |
| void | [onMutePlayer](#section1639511215408)(roomId: string, openId: string, isMuted: boolean, code: number, msg: string) 屏蔽指定玩家语音回调。 |
| void | [onMuteAllPlayers](#section1590854725918)(roomId: string, openIds: Array<string>, isMuted: boolean, code: number, msg: string) 屏蔽其他所有玩家语音回调。 |
| void | [onForbidPlayer](#section1784321118016)(roomId: string, openId: string, isForbidden: boolean, code: number, msg: string) 房主禁言指定玩家回调。 |
| void | [onForbidAllPlayers](#section187812171806)(roomId: string, openIds: Array<string>, isForbidden: boolean, code: number, msg: string) 房主禁言其他所有玩家回调。 |
| void | [onForbiddenByOwner](#section12563202220012)(roomId: string, openIds: Array<string>, isForbidden: boolean) 被禁言玩家收到禁言指令的回调。 |
| void | [onVoiceToText](#section89281254516)(String text, int code, String msg) 语音转文本的回调。 |
| void | [onSpeakersDetection](#section1453918816402)(userVolumeInfos: Array<[VolumeInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-volumeinfo-harmonyos-0000002359123404)>) 获取当前房间发言玩家回调。 |
| void | [onRemoteMicroStateChanged](#section20875114613016)(roomId: string, openId: string, isMute: boolean) 其他玩家的麦克风状态变化回调。 |
| void | [onRtmConnectionChanged](#section1975215428115)(status: [ConnectionStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-connectionstatus-harmonyos-0000002359123412), reason: string) RTM连接状态变化回调。 |
| void | [onSubscribeRtmChannel](#section4682135111319)(result: [SubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelresult-harmonyos-0000002359123416)) 订阅RTM频道回调。 |
| void | [onUnSubscribeRtmChannel](#section19660191061413)(result: [UnSubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelresult-harmonyos-0000002358963516)) 取消订阅RTM频道回调。 |
| void | [onPublishRtmPeerMessage](#section11778121913141)(result: [PublishRtmPeerMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessageresult-harmonyos-0000002392723385)) 发送RTM点对点消息回调。 |
| void | [onReceiveRtmPeerMessage](#section1319713112148)(result: [ReceiveRtmPeerMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmpeermessagenotify-harmonyos-0000002359123428)) 接收RTM点对点消息回调。 |
| void | [onPublishRtmChannelMessage](#section122291838141413)(result: [PublishRtmChannelMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessageresult-harmonyos-0000002392643525)) 发布RTM频道消息回调。 |
| void | [onReceiveRtmChannelMessage](#section440513435144)(result: [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmchannelmessagenotify-harmonyos-0000002392723397)) 接收RTM频道消息回调。 |
| void | [onSetRtmChannelPlayerProperties](#section1412574891414)(result: [SetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesresult-harmonyos-0000002359123436)) 设置RTM频道内玩家自定义属性回调。 |
| void | [onGetRtmChannelPlayerProperties](#section0221952151419)(result: [GetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-harmonyos-0000002358963544)) 查询RTM频道内玩家自定义属性回调。 |
| void | [onDeleteRtmChannelPlayerProperties](#section1726195610145)(result: [DeleteRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesresult-harmonyos-0000002359123448)) 删除RTM频道内玩家自定义属性回调。 |
| void | [onSetRtmChannelProperties](#section1030180181513)(result: [SetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesresult-harmonyos-0000002359123452)) 设置RTM频道自定义属性回调。 |
| void | [onGetRtmChannelProperties](#section1929185161518)(result: [GetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-harmonyos-0000002358963556)) 查询RTM频道自定义属性回调。 |
| void | [onDeleteRtmChannelProperties](#section12338142171711)(result: [DeleteRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesresult-harmonyos-0000002359123456)) 删除RTM频道自定义属性回调。 |
| void | [onRtmChannelPlayerPropertiesChanged](#section5120123491712)(result: [RtmChannelPlayerPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelplayerpropertiesnotify-harmonyos-0000002392723417)) RTM频道内玩家属性变更通知。 |
| void | [onRtmChannelPropertiesChanged](#section316382174)(result: [RtmChannelPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelpropertiesnotify-harmonyos-0000002392723433)) RTM频道属性变更通知。 |
| void | [onGetRtmChannelInfo](#section65042041111718)(result: [GetRtmChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-harmonyos-0000002359123460)) 查询RTM频道信息回调。 |
| void | [onGetRtmChannelHistoryMessages](#section16953184461717)(result: [GetRtmChannelHistoryMessagesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-harmonyos-0000002392723441)) 查询RTM频道历史消息回调。 |
| void | [onRecordAudioMsg](#section1556521463920)(filePath: string, code: number, msg: string) 录制语音消息回调。 |
| void | [onUploadAudioMsgFile](#section244313389817)(filePath: string, fileId: string, code: number, msg: string) 上传语音消息回调。 |
| void | [onDownloadAudioMsgFile](#section62836356396)(filePath: string, fileId: string, code: number, msg: string) 下载语音消息回调。 |
| void | [onPlayAudioMsg](#section9172134211399)(filePath: string, code: number, msg: string) 播放语音消息回调。 |
| void | [onStartDetectAudioFile](#section1286293365418)(fileId: string, code: number, msg: string) 风控送检语音消息文件回调。 |
| void | [onAudioClipStateChangedNotify](#section1379514121414)(localAudioClipStateInfo: [LocalAudioClipStateInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-localaudioclipstateinfo-harmonyos-0000002359123476)) 播放本地音效状态回调。 |

#### Methods

#### onCreate

| Method |
| --- |
| onCreate(code: number, msg: string): void 创建游戏多媒体实例回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onCreate(code: number, msg: string) {
  console.log('onCreate : code=' + code + ', msg=' + msg);
}
```

#### onDestroy

| Method |
| --- |
| onDestroy(code: number, msg: string): void 销毁游戏多媒体实例回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onDestroy(code: number, msg: string) {
  console.log('onDestroy : code=' + code + ', msg=' + msg);
}
```

#### onJoinTeamRoom

| Method |
| --- |
| onJoinTeamRoom(roomId: string, code: number, msg: string): void 加入小队语音房间回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onJoinTeamRoom(roomId: string, code: number, msg: string) {
  console.log('onJoinTeamRoom : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```

#### onJoinNationalRoom

| Method |
| --- |
| onJoinNationalRoom(roomId: string, code: number, msg: string): void 加入国战语音房间回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onJoinNationalRoom(roomId: string, code: number, msg: string) {
  console.log('onJoinNationalRoom : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```

#### onJoinRangeRoom

| Method |
| --- |
| onJoinRangeRoom(roomId: string, code: number, msg: string): void 加入范围语音房间回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onJoinRangeRoom(roomId: string, code: number, msg: string) {
  console.log('onJoinRangeRoom : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```

#### onSwitchRoom

| Method |
| --- |
| onSwitchRoom(roomId: string, code: number, msg: string): void 切换房间回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onSwitchRoom(roomId: string, code: number, msg: string) {
  console.log('onSwitchRoom : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```

#### onTransferOwner

| Method |
| --- |
| onTransferOwner(roomId: string, code: number, msg: string): void 转让房主回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onTransferOwner(roomId: string, code: number, msg: string) {
  console.log('onTransferOwner : code=' + code + ', msg =' + msg + ', roomId=' + roomId);
}
```

#### onLeaveRoom

| Method |
| --- |
| onLeaveRoom(roomId: string, code: number, msg: string): void 离开房间回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onLeaveRoom(roomId: string, code: number, msg: string) {
  console.log('onLeaveRoom : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```

#### onPlayerOnline

| Method |
| --- |
| onPlayerOnline(roomId: string, openId: string): void 其他玩家加入房间回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 玩家ID。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |

**Sample Code**

```
onPlayerOnline(roomId: string, openId: string) {
  console.log('onPlayerOnline : openId=' + openId + ', roomId=' + roomId);
}
```

#### onPlayerOffline

| Method |
| --- |
| onPlayerOffline(roomId: string, openId: string): void 其他玩家离开房间回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 玩家ID。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |

**Sample Code**

```
onPlayerOffline(roomId: string, openId: string) {
  console.log('onPlayerOffline : openId=' + openId + ', roomId=' + roomId);
}
```

#### onMutePlayer

| Method |
| --- |
| onMutePlayer(roomId: string, openId: string, isMuted: boolean, code: number, msg: string): void 屏蔽指定玩家语音回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 被屏蔽玩家的ID。 |
| isMuted | 是否屏蔽。 true：是false：否 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onMutePlayer(roomId: string, openId: string, isMuted: boolean, code: number, msg: string) {
  console.log('onMutePlayer : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```

#### onMuteAllPlayers

| Method |
| --- |
| onMuteAllPlayers(roomId: string, openIds: Array<string>, isMuted: boolean, code: number, msg: string): void 屏蔽其他所有玩家语音回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openIds | 被屏蔽玩家的ID集合。 |
| isMuted | 是否屏蔽。 true：是false：否 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onMuteAllPlayers(roomId: string, openIds: string[], isMuted: boolean, code: number, msg: string) {
  console.log('onMuteAllPlayers : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```

#### onForbidPlayer

| Method |
| --- |
| onForbidPlayer(roomId: string, openId: string, isForbidden: boolean, code: number, msg: string): void 房主禁言指定玩家回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 被禁言玩家的ID。 |
| isForbidden | 是否禁言。 true：是false：否 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onForbidPlayer(roomId: string, openId: string, isForbidden: boolean, code: number, msg: string) {
  console.log('onForbidPlayer : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
}
```

#### onForbidAllPlayers

| Method |
| --- |
| onForbidAllPlayers(roomId: string, openIds: Array<string>, isForbidden: boolean, code: number, msg: string): void 房主禁言其他所有玩家回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openIds | 被禁言玩家的ID集合。 |
| isForbidden | 是否禁言。 true：是false：否 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onForbidAllPlayers(roomId: string, openIds: string[], isForbidden: boolean, code: number, msg: string) {
  console.log('onForbidAllPlayers : code=' + code + ', msg=' + msg + ', roomId = ' + roomId + ', openIds' + openIds + ', isForbidden' + isForbidden);
}
```

#### onForbiddenByOwner

| Method |
| --- |
| onForbiddenByOwner(roomId: string, openIds: Array<string>, isForbidden: boolean): void 被禁言玩家收到禁言指令的回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openIds | 被屏蔽的玩家ID集合。 |
| isForbidden | 是否被禁言。 true：是false：否 |

**Sample Code**

```
onForbiddenByOwner(roomId: string, openIds: string[], isForbidden: boolean) {
  console.log('onForbiddenByOwner : openIds=' + openIds + ', isForbidden=' + isForbidden + ', roomId = ' + roomId);
}
```

#### onVoiceToText

| Method |
| --- |
| onVoiceToText(String text, int code, String msg): void 语音转文本回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| text | 语音转换后的文本。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onVoiceToText(text: string, code: number, msg: string) {
   console.log('onVoiceToText : text=' + text + ', code=' + code + ', reason=' + msg);
}
```

#### onSpeakersDetection

| Method |
| --- |
| onSpeakersDetection(userVolumeInfos: Array<[VolumeInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-volumeinfo-harmonyos-0000002359123404)>): void 获取当前房间发言玩家回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| userVolumeInfos | 玩家音量信息。 |

**Sample Code**

```
onSpeakersDetection(userVolumeInfos: Array<VolumeInfo>) {
  if (!userVolumeInfos) {
    userVolumeInfos = [];
  }

  for (let i = 0; i < userVolumeInfos.length; i++) {
    console.log('onSpeakersDetection : openId=' + userVolumeInfos[i].openId + ', volume=' + userVolumeInfos[i].volume);
  }
}
```

#### onRemoteMicroStateChanged

| Method |
| --- |
| onRemoteMicroStateChanged(roomId: string, openId: string, isMute: boolean): void 其他玩家的麦克风状态变化回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| roomId | 房间ID。 |
| openId | 玩家ID。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| isMute | 是否开启静音。 true：开启静音。false：关闭静音。 |

**Sample Code**

```
onRemoteMicroStateChanged(roomId: string, openId: string, isMute: boolean) {
  console.log('onRemoteMicroStateChanged : roomId = ' + roomId + ', openId = ' + openId + ', isMute=' + isMute);
}
```

#### onRtmConnectionChanged

| Method |
| --- |
| onRtmConnectionChanged(status: [ConnectionStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-connectionstatus-harmonyos-0000002359123412), reason: string): void RTM连接状态变化回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| status | RTM连接状态。 |
| reason | RTM连接状态的原因描述。 |

**Sample Code**

```
onRtmConnectionChanged(status: ConnectionStatus, reason: string) {
  console.log(`onRtmConnectionChanged: status = ${status}`);
}
```

#### onSubscribeRtmChannel

| Method |
| --- |
| onSubscribeRtmChannel(result: [SubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-subscribertmchannelresult-harmonyos-0000002359123416)): void 订阅RTM频道回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 订阅RTM频道结果。 |

**Sample Code**

```
onSubscribeRtmChannel(result: SubscribeRtmChannelResult) {
  console.log(`onSubscribeRtmChannel: channelId = ${result.channelId}`);
}
```

#### onUnSubscribeRtmChannel

| Method |
| --- |
| onUnSubscribeRtmChannel(result: [UnSubscribeRtmChannelResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-unsubscribertmchannelresult-harmonyos-0000002358963516)): void 取消订阅RTM频道回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 取消订阅RTM频道结果。 |

**Sample Code**

```
onUnSubscribeRtmChannel(result: UnSubscribeRtmChannelResult) {
  console.log(`onUnSubscribeRtmChannel: channelId = ${result.channelId}`);
}
```

#### onPublishRtmPeerMessage

| Method |
| --- |
| onPublishRtmPeerMessage(result: [PublishRtmPeerMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessageresult-harmonyos-0000002392723385)): void 发送RTM点对点消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 发送RTM点对点消息结果。 |

**Sample Code**

```
onPublishRtmPeerMessage(result: PublishRtmPeerMessageResult): void {
  console.log(`onPublishRtmPeerMessage: code = ${result.code}`);
}
```

#### onReceiveRtmPeerMessage

| Method |
| --- |
| onReceiveRtmPeerMessage(result: [ReceiveRtmPeerMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmpeermessagenotify-harmonyos-0000002359123428)): void 接收RTM点对点消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 接收RTM点对点消息结果。 |

**Sample Code**

```
onReceiveRtmPeerMessage(result: ReceiveRtmPeerMessageNotify): void {
  console.log(`onReceiveRtmPeerMessage: senderId = ${result.senderId}`);
}
```

#### onPublishRtmChannelMessage

| Method |
| --- |
| onPublishRtmChannelMessage(result: [PublishRtmChannelMessageResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessageresult-harmonyos-0000002392643525)): void 发布RTM频道消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 发布RTM频道消息结果。 |

**Sample Code**

```
onPublishRtmChannelMessage(result: PublishRtmChannelMessageResult) {
  console.log(`onPublishRtmChannelMessage: channelId = ${result.channelId}`);
}
```

#### onReceiveRtmChannelMessage

| Method |
| --- |
| onReceiveRtmChannelMessage(result: [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmchannelmessagenotify-harmonyos-0000002392723397)): void 接收RTM频道消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 接收RTM频道消息结果。 |

**Sample Code**

```
onReceiveRtmChannelMessage(result: ReceiveRtmChannelMessageNotify): void {
  console.log(`onReceiveRtmChannelMessage: senderId = ${result.senderId}`);
}
```

#### onSetRtmChannelPlayerProperties

| Method |
| --- |
| onSetRtmChannelPlayerProperties(result: [SetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesresult-harmonyos-0000002359123436)): void 设置RTM频道内玩家自定义属性回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 设置RTM频道内玩家自定义属性结果。 |

**Sample Code**

```
onSetRtmChannelPlayerProperties(result: SetRtmChannelPlayerPropertiesResult): void {
  console.log(`onSetRtmChannelPlayerProperties: channelId = ${result.channelId}`);
}
```

#### onGetRtmChannelPlayerProperties

| Method |
| --- |
| onGetRtmChannelPlayerProperties(result: [GetRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-harmonyos-0000002358963544)): void 查询RTM频道内玩家自定义属性回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 查询RTM频道内玩家自定义属性结果。 |

**Sample Code**

```
onGetRtmChannelPlayerProperties(result: GetRtmChannelPlayerPropertiesResult): void {
  console.log(`onGetRtmChannelPlayerProperties: channelId = ${result.channelId}`);
}
```

#### onDeleteRtmChannelPlayerProperties

| Method |
| --- |
| onDeleteRtmChannelPlayerProperties(result: [DeleteRtmChannelPlayerPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelplayerpropertiesresult-harmonyos-0000002359123448)): void 删除RTM频道内玩家自定义属性回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 删除RTM频道内玩家自定义属性结果。 |

**Sample Code**

```
onDeleteRtmChannelPlayerProperties(result: DeleteRtmChannelPlayerPropertiesResult): void {
  console.log(`onDeleteRtmChannelPlayerProperties: channelId = ${result.channelId}`);
}
```

#### onSetRtmChannelProperties

| Method |
| --- |
| onSetRtmChannelProperties(result: [SetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesresult-harmonyos-0000002359123452)): void 设置RTM频道自定义属性回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 设置RTM频道自定义属性结果。 |

**Sample Code**

```
onSetRtmChannelProperties(result: SetRtmChannelPropertiesResult): void {
  console.log(`onSetRtmChannelProperties: channelId = ${result.channelId}`);
}
```

#### onGetRtmChannelProperties

| Method |
| --- |
| onGetRtmChannelProperties(result: [GetRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-harmonyos-0000002358963556)): void 查询RTM频道自定义属性回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 查询RTM频道自定义属性结果。 |

**Sample Code**

```
onGetRtmChannelProperties(result: GetRtmChannelPropertiesResult): void {
  console.log(`onGetRtmChannelProperties: channelId = ${result.channelId}`);
}
```

#### onDeleteRtmChannelProperties

| Method |
| --- |
| onDeleteRtmChannelProperties(result: [DeleteRtmChannelPropertiesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesresult-harmonyos-0000002359123456)): void 删除RTM频道自定义属性回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 删除RTM频道自定义属性结果。 |

**Sample Code**

```
onDeleteRtmChannelProperties(result: DeleteRtmChannelPropertiesResult): void {
  console.log(`onDeleteRtmChannelProperties: channelId = ${result.channelId}`);
}
```

#### onRtmChannelPlayerPropertiesChanged

| Method |
| --- |
| onRtmChannelPlayerPropertiesChanged(result: [RtmChannelPlayerPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelplayerpropertiesnotify-harmonyos-0000002392723417)): void RTM频道内玩家属性变更回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | RTM频道内玩家属性变更通知。 |

**Sample Code**

```
onRtmChannelPlayerPropertiesChanged(result: RtmChannelPlayerPropertiesNotify): void {
  console.log(`onRtmChannelPlayerPropertiesChanged: channelId = ${result.channelId}`);
}
```

#### onRtmChannelPropertiesChanged

| Method |
| --- |
| onRtmChannelPropertiesChanged(result: [RtmChannelPropertiesNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelpropertiesnotify-harmonyos-0000002392723433)): void RTM频道属性变更回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | RTM频道属性变更通知。 |

**Sample Code**

```
onRtmChannelPropertiesChanged(result: RtmChannelPropertiesNotify): void {
  console.log(`onRtmChannelPropertiesChanged: channelId = ${result.channelId}`);
}
```

#### onGetRtmChannelInfo

| Method |
| --- |
| onGetRtmChannelInfo(result: [GetRtmChannelInfoResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-harmonyos-0000002359123460)): void 查询RTM频道信息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 查询RTM频道信息结果。 |

**Sample Code**

```
onGetRtmChannelInfo(result: GetRtmChannelInfoResult) {
  console.log(`onGetRtmChannelInfo: channelId = ${result.channelId}`);
}
```

#### onGetRtmChannelHistoryMessages

| Method |
| --- |
| onGetRtmChannelHistoryMessages(result: [GetRtmChannelHistoryMessagesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-harmonyos-0000002392723441)): void 查询RTM频道历史消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| result | 查询RTM频道历史消息结果。 |

**Sample Code**

```
onGetRtmChannelHistoryMessages(result: GetRtmChannelHistoryMessagesResult): void {
  console.log(`onGetRtmChannelHistoryMessages: channelId = ${result.channelId}`);
}
```

#### onRecordAudioMsg

| Method |
| --- |
| onRecordAudioMsg(filePath: string, code: number, msg: string,): void 录制语音消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| filePath | 待录制语音消息文件的本地存储地址。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onRecordAudioMsg(filePath: string, code: number, msg: string) {
  console.log('onRecordAudioMsg : code=' + code + ', msg=' + msg + ', filePath' + filePath);
}
```

#### onUploadAudioMsgFile

| Method |
| --- |
| onUploadAudioMsgFile(filePath: string, fileId: string, code: number, msg: string): void 上传语音消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| filePath | 待上传语音消息文件的本地地址。 |
| fileId | 待下载文件唯一标识。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onUploadAudioMsgFile(filePath: string, fileId: string, code: number, msg: string) {
  console.log('onUploadAudioMsgFile : code=' + code + ', msg=' + msg);
}
```

#### onDownloadAudioMsgFile

| Method |
| --- |
| onDownloadAudioMsgFile(filePath: string, fileId: string, code: number, msg: string): void 下载语音消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| filePath | 待下载语音消息文件的存储地址。 |
| fileId | 待下载文件唯一标识。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onDownloadAudioMsgFile(filePath: string, fileId: string, code: number, msg: string) {
  console.log('onDownloadAudioMsgFile : code=' + code + ', msg=' + msg);
}
```

#### onPlayAudioMsg

| Method |
| --- |
| onPlayAudioMsg(filePath: string, code: number, msg: string): void 播放语音消息回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| filePath | 待播放语音消息文件的本地地址。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onPlayAudioMsg(filePath: string, code: number, msg: string) {
  console.log('onPlayAudioMsg : code=' + code + ', msg=' + msg);
}
```

#### onStartDetectAudioFile

| Method |
| --- |
| onStartDetectAudioFile(fileId: string, code: number, msg: string): void 风控送检语音消息文件回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| fileId | 文件ID。 |
| code | 结果码。 说明： 返回值为0则表示成功，返回值为[其他](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-hwpgmeerror-harmonyos-0000002359123484#section7001115218)则表示失败。 |
| msg | 结果码描述信息。 |

**Sample Code**

```
onStartDetectAudioFile(fileId: string, code: number, msg: string) {
  console.log('onStartDetectAudioFile : code=' + code + ', msg=' + msg);
}
```

#### onAudioClipStateChangedNotify

| Method |
| --- |
| onAudioClipStateChangedNotify(localAudioClipStateInfo: [LocalAudioClipStateInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-localaudioclipstateinfo-harmonyos-0000002359123476)): void 播放本地音效状态回调。 |

**Callback Parameters**

| Name | Description |
| --- | --- |
| localAudioClipStateInfo | 音效文件状态信息。 |

**Sample Code**

```
onAudioClipStateChangedNotify(localAudioClipStateInfo: LocalAudioClipStateInfo) {
  console.log('onTransferOwner : state=' + localAudioClipStateInfo.state + ', soundId=' + localAudioClipStateInfo.soundId + ', reason=' + localAudioClipStateInfo.reason);
}
```
