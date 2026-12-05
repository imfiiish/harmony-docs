---
title: "Outgoing Call"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/outgoing-calls
fileName: outgoing-calls
lang: en
section: "Guides and API references > Guides > Application Services > Call Service Kit"
updated: "2026-12-02 11:48:18"
---
# Outgoing Call

#### Use Cases

The app initiates a voice or video call.

When an outgoing call is made, the call capsule appears in the upper left corner of the screen since the app is in the foreground and no notification banner is needed. The display effect of an outgoing call is as follows.

| **Outgoing Voice Call (Calling)** | **Outgoing Voice Call (Ongoing)** | **Outgoing Video Call (Calling)** | **Outgoing Video Call (Ongoing)** |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/J36KDOjzSSGOUZuZuxA_6w/en-us_image_0000002800110326.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=14A679A39144E7BA1E01EA00B0F3736C223FEC7866B18BFFC55EC8DA1E3EB257) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/Mt75osQnSkiXZTI0VVoS-w/en-us_image_0000002828550221.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE1A2F5469655C4842B7F17F0ED51C2EB736F67F0410303BADB9E7AF586244F1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/NLCZNzH8SIucfbHnW0vBPg/en-us_image_0000002828670151.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=E771C906C246993605F505BC61DC57F8C400AF72950AAE4834DF8188C9D4C144) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/gGmswc29Re6hDMfm2tTeeg/en-us_image_0000002800270260.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9C74B6E4B11AE6DA4E82E32BC33F88AF43842DD56F4AB2B6974D80A63336DA9) |

For an outgoing call, the user can pull down the notification center panel to mute and unmute the call, or hang up on the live view banner.

| **Outgoing Call Live View Notification (Calling)** | **Outgoing Call Live View Notification (Ongoing)** |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/nm7IYcm8TIm1qUVuvCzDAw/en-us_image_0000002800110328.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=42ACFC81A7A05059477EE9A7B69CC4CB72FBA471C5EF5C7B263A7E1481DB7CDE) | ![Outgoing Voice Call6](figures/Outgoing-Voice-Call6.JPG |

#### Constraints

The outgoing call capability is supported on phones and tablets. Support for wearables was added in API version 6.0.0 (20), and support for PCs/2-in-1 devices was added in API version 6.1.1 (24).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/we7pf3bbS3uLTKMrDtf7nQ/en-us_image_0000002828550223.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=85CE6F0C354510F44ADCA1C426E600AB38C2F3D1AB70FF4AB2F84807C9E1BEB8)

#### API Description

APIs used for outgoing calls are provided by [voipCall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall). For more information, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall).

| API | Description |
| --- | --- |
| on(type: 'voipCallUiEvent', callback: Callback<VoipCallUiEventInfo>): void | Subscribes to **voipCallUiEvent**. |
| off(type: 'voipCallUiEvent', callback?: Callback<VoipCallUiEventInfo>): void | Unsubscribes from **voipCallUiEvent**. |
| reportOutgoingCall(voipCallAttribute: VoipCallAttribute): Promise<ErrorReason> | Reports the outgoing call. |
| reportCallAudioEventChange(callId: string, callAudioEvent: CallAudioEvent): Promise<void> | Reports the audio event. |
| reportCallStateChange(callId: string, callState: VoipCallState): Promise<void> | Reports the call status change. |
| reportCallStateChange(callId: string, callState: VoipCallState, callType: VoipCallType): Promise<void> | Reports the call status change and specifies the call type. |

#### Development Procedure

The development procedure for outgoing calls is similar to that for incoming calls.

1. Import dependencies.
  ```
  import { voipCall } from '@kit.CallServiceKit';
  import { image } from '@kit.ImageKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Subscribe to **voipCallUiEvent** to detect the user's mute, unmute, and hang-up operations on the live view notification banner. It is recommended to complete the step before reporting the outgoing call.
  The sample code is as follows:
  ```
  // Subscribe to voipCallUiEvent.
  voipCall.on('voipCallUiEvent', callback => {
    hilog.info(0x0000, 'CallDemo', 'Succeeded in registering voipCallUiEvent');
  });
  ```
3. After a call connection is established within the app, the outgoing call must be reported to Call Service Kit along with call details. For more information, please refer to [VoipCallAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallattribute).
  The system displays the call capsule in the upper-left corner of the screen.
  Sample code:
  ```
  // Construct parameters for reporting the outgoing call.
  let voipCallAttribute: voipCall.VoipCallAttribute = {
    callId: 'callId123',
    voipCallType: voipCall.VoipCallType.VOIP_CALL_VOICE,
    userName: 'Jack',
    userProfile: image.createPixelMapSync(new ArrayBuffer(100), { size: { width: 90, height: 90 } }),
    abilityName: 'VoipCallAbility',
    voipCallState: voipCall.VoipCallState.VOIP_CALL_STATE_DIALING,  // The outgoing call state must be DIALING.
    showBannerForIncomingCall: true
  };
  
  // Report the outgoing call to Call Service Kit.
  voipCall.reportOutgoingCall(voipCallAttribute).then(errorReason => {
    if (errorReason == voipCall.ErrorReason.ERROR_NONE) {
      hilog.info(0x0000, 'CallDemo', 'Succeeded in reporting the outgoing call');
    } else {
      hilog.error(0x0000, 'CallDemo', 'Failed to report the outgoing call: %{public}d', errorReason);
    }
  });
  ```
  When reporting an outgoing call, the call status must be **VOIP_CALL_STATE_DIALING**. Otherwise, Call Service Kit considers the parameter invalid and returns error code [1007200001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-error-code#section1007200001-invalid-parameter).
4. If the called party answers the call, the app needs to report the call status [VOIP_CALL_STATE_ACTIVE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallstate) to Call Service Kit. The system will then update the call capsule and starts displaying the call duration.
  The sample code is as follows:
  ```
  // ...The app server receives a message indicating that the call is answered.
  let answeredCallId = '123456'; // The value must be the same as the call ID carried in reportOutgoingCall. It is the unique ID of an in-app call.
  
  // Report the call status to Call Service Kit.
  voipCall.reportCallStateChange(answeredCallId, voipCall.VoipCallState.VOIP_CALL_STATE_ACTIVE);
  ```
5. For the outgoing call, the user can also pull down the notification center panel to mute or unmute the call on the live view notification banner.
  The development procedure is the same as that for an incoming call. For details, please refer to [incoming call scenario: muting or unmuting a call](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/incoming-calls#development-procedure).
6. Additionally, the user can pull down the notification center panel to end the call via a tap on the live view banner.
  The development procedure is the same as that for an incoming call. For details, please refer to [incoming call scenario: tapping to end a call](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/incoming-calls#development-procedure).
7. Unsubscribe from **voipCallUiEvent** after the call is ended.
  The sample code is as follows:
  ```
  // Unsubscribe from voipCallUiEvent.
  voipCall.off('voipCallUiEvent', callback => {
    hilog.info(0x0000, 'CallDemo', `Succeeded in unRegistering voipCallUiEvent, callId: ${callback.callId}`);
  });
  ```
