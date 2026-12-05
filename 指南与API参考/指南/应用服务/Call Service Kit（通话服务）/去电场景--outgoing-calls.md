---
title: "去电场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/outgoing-calls
fileName: outgoing-calls
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Call Service Kit（通话服务）"
updated: "2026-11-30 07:06:42"
---
# 去电场景

#### 场景介绍

应用主动发起音/视频通话，称为去电场景。

去电场景，由于应用在前台，不需要横幅通知，只在屏幕左上角，展示通话胶囊。去电场景的效果图展示如下：

| **语音去电(正在呼叫)** | **语音去电（通话中）** | **视频去电（正在呼叫）** | **视频去电（通话中）** |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/TVuxumEESc-VwkTUCXA4Pw/zh-cn_image_0000002797992646.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=E49733EB482C87B6811D32C49BE046106814212FC5461BF801B5F1E8C1629472) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/dxdXf6zURvOeJCFPTEFvdA/zh-cn_image_0000002826632513.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B531752AA3CCEBDB175FF9E675A8E98D99F7BC2F53A082382387C0CA3C830DA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/ZfTUOMC3T6eMj3t-fQOqgA/zh-cn_image_0000002826512573.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFC4A47C3B7ED30EDD44198B43866153262107F661797000783587BB823C03CF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/p79itXT0Sva4DZB4RYtg2Q/zh-cn_image_0000002798152578.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=A57EC9E818BB6DD1D86030049BD58C10D79A4D6536CC95044A82B21218005F50) |

去电场景，用户也可以拉起通知中心面板，在实况窗横幅上做静音与解除静音、挂断通话等操作。

| **去电实况窗通知（正在呼叫）** | **去电实况窗通知（通话中）** |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/A5Vd7GkGQBaZ2JOZczvx0g/zh-cn_image_0000002797992648.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=E22565116740C4AFDC862F2A06CDA338BBB51643B6A3BC3D0ACFBFA8B9E1E9E6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/-G5ECalET4qkV3i6UvpRIQ/zh-cn_image_0000002826632515.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EA011505379344F84BB538BCE8A16A990BF7DFBCE0965F48CEBB3418A878F6C) |

#### 约束与限制

去电场景支持Phone、Tablet设备，并从6.0.0(20)版本开始支持Wearable设备，6.1.1(24)版本开始支持PC/2in1设备。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/7kUPKABsR5CGKvkFK2iUeA/zh-cn_image_0000002826512575.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D246C9B775B11FCF7BF2198B3D2F7A70E1B38F2C6160B0543AD43453BC61BFB)

#### 接口说明

去电场景的接口，由[voipCall](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall)提供。

| 接口名 | 描述 |
| --- | --- |
| on(type: 'voipCallUiEvent', callback: Callback<VoipCallUiEventInfo>): void | 订阅voipCallUiEvent事件。 |
| off(type: 'voipCallUiEvent', callback?: Callback<VoipCallUiEventInfo>): void | 取消订阅voipCallUiEvent事件。 |
| reportOutgoingCall(voipCallAttribute: VoipCallAttribute): Promise<ErrorReason> | 上报去电。 |
| reportCallAudioEventChange(callId: string, callAudioEvent: CallAudioEvent): Promise<void> | 上报音频事件。 |
| reportCallStateChange(callId: string, callState: VoipCallState): Promise<void> | 上报通话状态改变。 |
| reportCallStateChange(callId: string, callState: VoipCallState, callType: VoipCallType): Promise<void> | 上报通话状态改变，并指定通话类型。 |

#### 开发步骤

去电场景的开发步骤与来电场景相似。

1. 导入相关依赖。
  ```
  import { voipCall } from '@kit.CallServiceKit';
  import { image } from '@kit.ImageKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 为了感知到用户在实况窗上做的静音与解除静音、挂断通话等操作，应用需要注册voipCallUiEvent事件。建议在上报去电之前注册。
  示例代码如下：
  ```
  // 注册voipCallUiEvent事件
  voipCall.on('voipCallUiEvent', callback => {
    hilog.info(0x0000, 'CallDemo', 'Succeeded in registering voipCallUiEvent');
  });
  ```
3. 应用内部建立通话连接之后，需要向Call Service Kit上报去电，并携带通话信息，详见[VoipCallAttribute](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallattribute)。
  系统会在屏幕左上角，展示通话胶囊。
  以语音去电为例，示例代码如下：
  ```
  // 构建上报去电的参数
  let voipCallAttribute: voipCall.VoipCallAttribute = {
    callId: 'callId123',
    voipCallType: voipCall.VoipCallType.VOIP_CALL_VOICE,
    userName: 'Jack',
    userProfile: image.createPixelMapSync(new ArrayBuffer(100), { size: { width: 90, height: 90 } }),
    abilityName: 'VoipCallAbility',
    voipCallState: voipCall.VoipCallState.VOIP_CALL_STATE_DIALING,  // 去电的状态必须是DIALING
    showBannerForIncomingCall: true
  };
  
  // 向Call Service Kit上报去电
  voipCall.reportOutgoingCall(voipCallAttribute).then(errorReason => {
    if (errorReason == voipCall.ErrorReason.ERROR_NONE) {
      hilog.info(0x0000, 'CallDemo', 'Succeeded in reporting the outgoing call');
    } else {
      hilog.error(0x0000, 'CallDemo', 'Failed to report the outgoing call: %{public}d', errorReason);
    }
  });
  ```
  上报去电时，通话状态必须是VOIP_CALL_STATE_DIALING，否则Call Service Kit会认为参数不合法而返回[1007200001 参数无效](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-error-code#section1007200001-参数无效)。
4. 如果对端接听，应用需要向Call Service Kit上报通话状态[VOIP_CALL_STATE_ACTIVE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/call-voipcall#voipcallstate)。系统会更新通话胶囊，开始展示通话计时。
  示例代码如下：
  ```
  // ...应用服务器收到对端接听的消息
  let answeredCallId = '123456'; // 与reportOutgoingCall携带callId一致，应用内通话唯一ID。
  
  // 向Call Service Kit上报通话状态
  voipCall.reportCallStateChange(answeredCallId, voipCall.VoipCallState.VOIP_CALL_STATE_ACTIVE);
  ```
5. 去电场景，用户也可以拉起通知中心面板，在实况窗通知上执行静音或解除静音。
  开发方法与来电场景相同，详见[来电场景：静音与解除静音](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/incoming-calls#开发步骤)。
6. 去电场景，用户也可以拉起通知中心面板，在实况窗通知上点击挂断。
  开发方式与来电场景相同，详见[来电场景：用户点击挂断](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/incoming-calls#开发步骤)。
7. 通话结束后，可以解除voipCallUiEvent事件。
  示例代码如下：
  ```
  // 解除voipCallUiEvent事件
  voipCall.off('voipCallUiEvent', callback => {
    hilog.info(0x0000, 'CallDemo', `Succeeded in unRegistering voipCallUiEvent, callId: ${callback.callId}`);
  });
  ```
