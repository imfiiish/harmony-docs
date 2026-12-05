---
title: "来电场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/incoming-calls
fileName: incoming-calls
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Call Service Kit（通话服务）"
updated: "2026-11-30 07:06:40"
---
# 来电场景

#### 场景介绍

应用接收到来自网络的音/视频通话，称为来电场景。

来电场景的效果图展示如下：

| **语音来电** | **视频来电** | **视频来电（不支持语音接听**） |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/VY-I9hNRTkmH0EhHzBYwfg/zh-cn_image_0000002826512567.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EDFADA29FF064967CC01E5A43B7C3BE4BAC587FAE86F15C8046BC49AACD331C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/8O6UoXGXTHGLRQXpnXwbHA/zh-cn_image_0000002798152572.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=A56F514D5897E6B510B93B4AA82205AFE7D4222C2E10A8F359AC756C56F882CD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/fcrGW2dPT0WJvnTQ2mPtyA/zh-cn_image_0000002797992642.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=42EBE1ED1DA1033769D6248AD2CCEE85D867BED8ACB442F8BFCF236673ED9521) |
| **通话中** | **锁屏语音来电** | **锁屏视频来电** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/lFLTyFcdR4WOFrcMFU206A/zh-cn_image_0000002826632509.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=C58A03DEAB5C91FDBA970C7B64146085ECFBEB069BDD1167CD2BD685C101C1A8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/2SxYzIJfTWOLlwEXBEv3wg/zh-cn_image_0000002826512569.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA4DED878285CA00B67702BC292029DCA73F7782DCCE0817E3761D09A90282A7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/-rPQ1jqOT7OKYRdA4nCOwA/zh-cn_image_0000002798152574.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AE219B0B4F958B6B24972000B9DF412AC65B073B19397C6E4D928080C656233) |

#### 约束与限制

来电场景支持Phone、Tablet设备，并从6.0.0(20)版本开始支持Wearable设备，6.1.1(24)版本开始支持PC/2in1设备。

#### 业务流程

#### 来电场景：接听流程图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/sWo7fO9aRDmRzlx0-dE8rQ/zh-cn_image_0000002797992644.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=32245711E7923E7CB457F00B5FBC204EB8CA582D6D1A1A78A91BC1842DE10EBF)

#### 来电场景：拒接流程图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/grlp5A89TO6ysddIPNHBOQ/zh-cn_image_0000002826632511.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=F55A79CBD9F68E238D51B4A4B1FE39C1798B7D5CAC511BE1185B949964C6702F)

#### 接口说明

来电场景的接口，由[voipCall](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall)提供。

| 接口名 | 描述 |
| --- | --- |
| on(type: 'voipCallUiEvent', callback: Callback<VoipCallUiEventInfo>): void | 订阅voipCallUiEvent事件。 |
| off(type: 'voipCallUiEvent', callback?: Callback<VoipCallUiEventInfo>): void | 取消订阅voipCallUiEvent事件。 |
| reportIncomingCall(voipCallAttribute: VoipCallAttribute): Promise<ErrorReason> | 上报来电。 |
| reportCallAudioEventChange(callId: string, callAudioEvent: CallAudioEvent): Promise<void> | 上报音频事件。 |
| reportCallStateChange(callId: string, callState: VoipCallState): Promise<void> | 上报通话状态改变。 |
| reportCallStateChange(callId: string, callState: VoipCallState, callType: VoipCallType): Promise<void> | 上报通话状态改变，并指定通话类型。 |

#### 开发步骤

1. 导入相关依赖。
  ```
  import { voipCall } from '@kit.CallServiceKit';
  import { image } from '@kit.ImageKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 为了感知到用户在横幅通知上做的接听、挂断、静音与解除静音等操作，应用需要注册voipCallUiEvent事件。建议在上报来电之前注册。
  示例代码如下：
  ```
  // 注册voipCallUiEvent事件
  voipCall.on('voipCallUiEvent', callback => {
    hilog.info(0x0000, 'CallDemo', 'Succeeded in registering voipCallUiEvent');
  });
  ```
3. 应用内部建立通话连接之后，需要向Call Service Kit上报来电，并携带通话信息，详见[VoipCallAttribute](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallattribute)。
  如果当时应用在后台，系统会展示来电横幅。
  示例代码如下：
  ```
  // 构造上报来电的参数
  let voipCallAttribute: voipCall.VoipCallAttribute = {
    callId: 'callId123',
    voipCallType: voipCall.VoipCallType.VOIP_CALL_VOICE,
    userName: 'Callman',
    userProfile: image.createPixelMapSync(new ArrayBuffer(100), { size: { width: 90, height: 90 } }),
    abilityName: 'VoipCallAbility',
    voipCallState: voipCall.VoipCallState.VOIP_CALL_STATE_RINGING,
    showBannerForIncomingCall: true
  };
  
  // 上报来电
  voipCall.reportIncomingCall(voipCallAttribute).then(errorReason => {
    if (errorReason == voipCall.ErrorReason.ERROR_NONE) {
      hilog.info(0x0000, 'CallDemo', 'Succeeded in reporting the incoming call');
    } else {
      hilog.error(0x0000, 'CallDemo', 'Failed to report the incoming call: %{public}d', errorReason);
    }
  });
  ```
  对于视频通话，可以通过参数[isVoiceAnswerSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallattribute)指定是否允许语音接听，示例代码如下：
  ```
  // 构造上报来电的参数
  let voipCallAttribute: voipCall.VoipCallAttribute = {
    callId: 'callId123',
    voipCallType: voipCall.VoipCallType.VOIP_CALL_VIDEO,
    userName: 'Jack',
    userProfile: image.createPixelMapSync(new ArrayBuffer(100), { size: { width: 90, height: 90 } }),
    abilityName: 'VoipCallAbility',
    voipCallState: voipCall.VoipCallState.VOIP_CALL_STATE_RINGING,
    showBannerForIncomingCall: true,
    isVoiceAnswerSupported: false  // 视频通话不支持语音接听
  };
  ```
4. 接收到来电之后，用户可以选择接听或拒接。
  接听有两种开发方式：上报两次状态、只上报一次状态。
  - 上报两次状态（推荐）。
    以语音通话为例，应用在接收到[VOIP_CALL_EVENT_VOICE_ANSWER](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcalluievent)事件回调之后，立即向Call Service Kit上报[VOIP_CALL_STATE_ANSWERED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallstate)状态，并同时执行应用内接听。
    在完成应用内接听之后，再向Call Service Kit上报[VOIP_CALL_STATE_ACTIVE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallstate)状态，系统会更新通话横幅。
    示例代码如下：
    ```
    voipCall.on('voipCallUiEvent', callback => {
      if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_VOICE_ANSWER) {
        // 立即向Call Service Kit上报answered状态
        voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_ANSWERED);
    
        // ...在应用内完成接听
    
        // 应用内接听后，向Call Service Kit上报active状态
        voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_ACTIVE);
      }
    });
    ```
    接听过程的效果图展示如下：
    | **正在接通** | **接通后** |
    | --- | --- |
    | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/CWUS0s2ITEaFvMYttbiGzg/zh-cn_image_0000002826512571.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F460FF4043F5A52AFD1D3C6A03504F9936587BE34AA2A1EE2EEB0AFA97C7DB9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/N7nY0IsWQES6DvwOVP8xJw/zh-cn_image_0000002826632509.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCAD798A03F5E65D1C2AA62C261A4F3D6DA8789494A113020FB87612DA41D886) |
    通话接听时，上报两次状态的好处是：
    因为网络等原因，从用户点击接听，到通话真正被接通的时间间隔可能比较长（比如，1s左右）。这段时间，如果横幅通知的样式不变，一直停留在来电状态，用户可能认为点击接听无响应，体验不好。
    上报两次状态，可以在接听的过程中，在界面上给用户以反馈。
  - 只上报一次状态。
  以语音通话为例，应用在接收到[VOIP_CALL_EVENT_VOICE_ANSWER](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcalluievent)事件回调之后，执行应用内接听。
  一直到完成应用内接听后，再向Call Service Kit上报[VOIP_CALL_STATE_ACTIVE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallstate)状态。
  示例代码如下：
  ```
  voipCall.on('voipCallUiEvent', callback => {
    if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_VOICE_ANSWER) {
      // ...在应用内完成接听
  
      // 应用内接听后，向Call Service Kit上报通话状态
      voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_ACTIVE);
    }
  });
  ```
  如果用户在横幅通知上点击拒接，则应用在接收到[VOIP_CALL_EVENT_REJECT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcalluievent)事件回调之后，在应用内完成拒接，然后向Call Service Kit 上报[VOIP_CALL_STATE_DISCONNECTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallstate)状态，系统会取消横幅通知。
  拒接之后，应用可跳过5、6步，直接看第7步。
  拒接的示例代码如下：
  ```
  voipCall.on('voipCallUiEvent', callback => {
    if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_REJECT) {
      // ...应用内完成拒接
  
      // 向Call Service Kit上报通话状态
      voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_DISCONNECTED);
    }
  });
  ```
5. 在通话过程中，用户可以根据需要，可以静音或解除静音。
  以静音为例，用户在横幅上点击静音，Call Service Kit会给应用回调[VOIP_CALL_EVENT_MUTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcalluievent)事件。
  应用在完成静音后，应向Call Service Kit上报[AUDIO_EVENT_MUTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#callaudioevent)音频状态。
  示例代码如下：
  ```
  voipCall.on('voipCallUiEvent', callback => {
    if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_MUTED) {
      // 向Call Service Kit上报静音
      voipCall.reportCallAudioEventChange(callback.callId, voipCall.CallAudioEvent.AUDIO_EVENT_MUTED);
    } else if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_UNMUTED) {
      // 向Call Service Kit上报解除静音
      voipCall.reportCallAudioEventChange(callback.callId, voipCall.CallAudioEvent.AUDIO_EVENT_UNMUTED);
    }
  });
  ```
  静音、解除静音的横幅通知效果图展示如下：
  | **静音** | **解除静音** |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/G4zw2An6QGOzR-zWWJsN5w/zh-cn_image_0000002798152576.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9C7FECB792737D20B0E23FF6F4A25734764F2337917E4FD82862E5F87E088A9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/IbvfaFSKTd2BfQEGfVrrdA/zh-cn_image_0000002826632509.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F8E0F5EFD46DC311DE4717BD7119E259ED2FCDD3A78EE508E311FD48FDDD536) |
6. 用户在横幅点击挂断，Call Service Kit会给应用回调[VOIP_CALL_EVENT_HANGUP](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcalluievent)事件。
  应用收到该事件后，应在应用内完成挂断，然后，向Call Service Kit上报[VOIP_CALL_STATE_DISCONNECTED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallstate)状态，系统会取消横幅通知。
  示例代码如下：
  ```
  voipCall.on('voipCallUiEvent', callback => {
    if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_HANGUP) {
      // ...应用内完成挂断
  
      // 向Call Service Kit上报通话状态
      voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_DISCONNECTED);
    }
  });
  ```
7. 通话结束后，应用不再需要感知到用户在通话横幅上的操作，可以解除voipCallUiEvent事件。
  示例代码如下：
  ```
  // 解除voipCallUiEvent事件
  voipCall.off('voipCallUiEvent', callback => {
    hilog.info(0x0000, 'CallDemo', `Succeeded in unRegistering voipCallUiEvent, callId: ${callback.callId}`);
  });
  ```
