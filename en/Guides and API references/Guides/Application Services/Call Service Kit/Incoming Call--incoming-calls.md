---
title: "Incoming Call"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/incoming-calls
fileName: incoming-calls
lang: en
section: "Guides and API references > Guides > Application Services > Call Service Kit"
updated: "2026-12-02 11:48:17"
---
# Incoming Call

#### Use Cases

The app receives a voice or video call through the network.

The display effect of an incoming call is as follows.

| **Incoming Voice Call** | **Incoming Video Call** | **Incoming Video Call (Voice Mode Unsupported)** |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/XATtSOFbT3egonGK4pIQeA/en-us_image_0000002828670145.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=859C461DC8E1D7D86D1981D72581240FC5AD0D366CF96C233951ECC57F7FCE0C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/ge09o9ivTQ-FCrdtdwYAfw/en-us_image_0000002800270254.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=801BCE102239BA6D815F09B42EE072A369B2E24F24982FCA97830F34E43326DD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/u08Tx_VDRvabDH8MGkGhvw/en-us_image_0000002800110322.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3B1E50D36EFF9D5BFB6B8BD6EB3163473CFBCE72489C32E06BCF52730ECAC59) |
| **Ongoing Call** | **Incoming Voice Call on a Lock Screen** | **Incoming Video Call on a Lock Screen** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/FtQLHBTzT1e8wJckHPyegQ/en-us_image_0000002828550217.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA0CE4B9047728A2874D1A4585AA1558BF176538347DE37AD73D706D392EF09E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/OcNQ5OuITDe4lsn9gfvkhg/en-us_image_0000002828670147.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A026023D1EEFD1ADB84D7416DFD09B72E2763ABF16D6C0C03B6D587DC1711F2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/kGAv_yObRO663wPeZzeURA/en-us_image_0000002800270256.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F898D835D1E5AEAFD70420AA6140F690F0860DF67769696F507A37179E05EA5) |

#### Constraints

The incoming call capability is supported on phones and tablets. Support for wearables was added in API version 6.0.0 (20), and support for PCs/2-in-1 devices was added in API version 6.1.1 (24).

#### Service Process

#### Answering an Incoming Call

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/RZQV-KtnSA2b6hNghOWQBw/en-us_image_0000002800110324.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=75356AC9855CFA27D7855E3711E7E80453E7F86A77B09C38902FD071AF12C7D8)

#### Rejecting an Incoming Call

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/UG3Nh8HaTOKZ1MwG86Bd5Q/en-us_image_0000002828550219.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A0454E084CE3345F53152108C18D862953EBB490866950592AB32E1117074EB)

#### API Description

APIs used for incoming calls are provided by [voipCall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall). For more information, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall).

| API | Description |
| --- | --- |
| on(type: 'voipCallUiEvent', callback: Callback<VoipCallUiEventInfo>): void | Subscribes to **voipCallUiEvent**. |
| off(type: 'voipCallUiEvent', callback?: Callback<VoipCallUiEventInfo>): void | Unsubscribes from **voipCallUiEvent**. |
| reportIncomingCall(voipCallAttribute: VoipCallAttribute): Promise<ErrorReason> | Reports the incoming call. |
| reportCallAudioEventChange(callId: string, callAudioEvent: CallAudioEvent): Promise<void> | Reports the audio event. |
| reportCallStateChange(callId: string, callState: VoipCallState): Promise<void> | Reports the call status change. |
| reportCallStateChange(callId: string, callState: VoipCallState, callType: VoipCallType): Promise<void> | Reports the call status change and specifies the call type. |

#### Development Procedure

1. Import dependencies.
  ```
  import { voipCall } from '@kit.CallServiceKit';
  import { image } from '@kit.ImageKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Subscribe to **voipCallUiEvent** to detect the user's answering, hanging up, muting, and unmuting operations on the banner. It is recommended to complete the step before reporting the incoming call.
  The sample code is as follows:
  ```
  // Subscribe to voipCallUiEvent.
  voipCall.on('voipCallUiEvent', callback => {
    hilog.info(0x0000, 'CallDemo', 'Succeeded in registering voipCallUiEvent');
  });
  ```
3. After a call connection is established within the app, the incoming call must be reported to Call Service Kit along with call details. For more information, please refer to [VoipCallAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallattribute).
  If the app is running in the background, the system will display a banner for the incoming call.
  The sample code is as follows:
  ```
  // Construct parameters for reporting the incoming call.
  let voipCallAttribute: voipCall.VoipCallAttribute = {
    callId: 'callId123',
    voipCallType: voipCall.VoipCallType.VOIP_CALL_VOICE,
    userName: 'Callman',
    userProfile: image.createPixelMapSync(new ArrayBuffer(100), { size: { width: 90, height: 90 } }),
    abilityName: 'VoipCallAbility',
    voipCallState: voipCall.VoipCallState.VOIP_CALL_STATE_RINGING,
    showBannerForIncomingCall: true
  };
  
  // Report the incoming call.
  voipCall.reportIncomingCall(voipCallAttribute).then(errorReason => {
    if (errorReason == voipCall.ErrorReason.ERROR_NONE) {
      hilog.info(0x0000, 'CallDemo', 'Succeeded in reporting the incoming call');
    } else {
      hilog.error(0x0000, 'CallDemo', 'Failed to report the incoming call: %{public}d', errorReason);
    }
  });
  ```
  For a video call, the [isVoiceAnswerSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallattribute) parameter can be used to specify whether voice-only answering is allowed. The sample code is as follows:
  ```
  // Construct parameters for reporting the incoming call.
  let voipCallAttribute: voipCall.VoipCallAttribute = {
    callId: 'callId123',
    voipCallType: voipCall.VoipCallType.VOIP_CALL_VIDEO,
    userName: 'Jack',
    userProfile: image.createPixelMapSync(new ArrayBuffer(100), { size: { width: 90, height: 90 } }),
    abilityName: 'VoipCallAbility',
    voipCallState: voipCall.VoipCallState.VOIP_CALL_STATE_RINGING,
    showBannerForIncomingCall: true,
    isVoiceAnswerSupported: false  // Voice answering is not supported for video calls.
  };
  ```
4. The user can choose to answer or reject the call.
  Answering methods: reporting the status twice and reporting the status once
  - (Recommended) Reporting the status twice
    For example, for a voice call, once receiving the [VOIP_CALL_EVENT_VOICE_ANSWER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcalluievent) callback, the app immediately reports the [VOIP_CALL_STATE_ANSWERED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallstate) state to Call Service Kit and implements call answering simultaneously.
    After call answering is completed, the app reports the [VOIP_CALL_STATE_ACTIVE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallstate) state to Call Service Kit. The system will then update the notification banner.
    The sample code is as follows:
    ```
    voipCall.on('voipCallUiEvent', callback => {
      if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_VOICE_ANSWER) {
        // Immediately report the answered state to Call Service Kit.
        voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_ANSWERED);
    
        // Implement call answering in the app.
    
        // After the call is answered in the app, report the active state to Call Service Kit.
        voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_ACTIVE);
      }
    });
    ```
    The display effect of an ongoing call is as follows.
    | **Connecting** | **Connected** |
    | --- | --- |
    | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/m3iHij6CR2GnQM78U5YTHg/en-us_image_0000002828670149.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=51E7389F0CEE4E907548DB85D748C7632B690BC9254A71FAEB75A2F8D80AC27F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/UHpDkk9SSmq8Xq53P4FZEw/en-us_image_0000002828550217.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=34F017D6CBAFD31DBBB7C4A6477871B891FA67685803D43C2794BA43F4F52764) |
    Benefits of reporting the status twice:
    Due to network issues, a noticeable delay (example: around 1 second) may occur between the user's tap on the answer button and the call being answered. User experience may be compromised if the banner continues to notify of the ringing state during the delay.
    Reporting the status twice updates the screen for the user when the call is answered.
  - Reporting the status once
  For example, for a voice call, once receiving the [VOIP_CALL_EVENT_VOICE_ANSWER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcalluievent) callback, the app implements call answering.
  After call answering is completed, the app reports the [VOIP_CALL_STATE_ACTIVE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallstate) state to Call Service Kit.
  The sample code is as follows:
  ```
  voipCall.on('voipCallUiEvent', callback => {
    if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_VOICE_ANSWER) {
      // Implement call answering in the app.
  
      // After the call is answered in the app, report the call status to Call Service Kit.
      voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_ACTIVE);
    }
  });
  ```
  If the user taps the button for rejecting the call on the notification banner, the app will complete the rejection upon receiving the [VOIP_CALL_EVENT_REJECT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcalluievent) callback, then report the [VOIP_CALL_STATE_DISCONNECTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallstate) state to Call Service Kit. The system will dismiss the notification banner accordingly.
  After the call is rejected, skip steps 5 and 6 and go directly to step 7.
  The sample code is as follows:
  ```
  voipCall.on('voipCallUiEvent', callback => {
    if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_REJECT) {
      // Implement call rejection in the app.
  
      // Report the call status to Call Service Kit.
      voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_DISCONNECTED);
    }
  });
  ```
5. During the call, the user can mute or unmute the call as needed.
  For example, when the user taps the mute button on the notification banner, Call Service Kit will trigger the [VOIP_CALL_EVENT_MUTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcalluievent) callback and report the event to the app.
  After the app completes the mute operation, it will then report the [AUDIO_EVENT_MUTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#callaudioevent) state to Call Service Kit.
  The sample code is as follows:
  ```
  voipCall.on('voipCallUiEvent', callback => {
    if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_MUTED) {
      // Report the muted state to Call Service Kit.
      voipCall.reportCallAudioEventChange(callback.callId, voipCall.CallAudioEvent.AUDIO_EVENT_MUTED);
    } else if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_UNMUTED) {
      // Report the unmuted state to Call Service Kit.
      voipCall.reportCallAudioEventChange(callback.callId, voipCall.CallAudioEvent.AUDIO_EVENT_UNMUTED);
    }
  });
  ```
  The display effect of the banner notification for muting and unmuting is as follows.
  | **Muting** | **Unmuting** |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/4Df5X-CRTuixhSBaEnyeoA/en-us_image_0000002800270258.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EBB84F33884EF2260E094F01FD725344ADAA26AA6001548DA678AFC3905729E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/LDJsaL6YSRunqtksAKAcJA/en-us_image_0000002828550217.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=146E7600F38418268075FF3D248289CFDDCBB0F75F763F5F426ACFDC14099C42) |
6. When the user taps the button for hanging up, Call Service Kit will trigger the [VOIP_CALL_EVENT_HANGUP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcalluievent) callback and report the event to the app.
  The app then ends the call after receiving the event and reports the [VOIP_CALL_STATE_DISCONNECTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallstate) state to Call Service Kit. The system will then cancel the banner notification.
  The sample code is as follows:
  ```
  voipCall.on('voipCallUiEvent', callback => {
    if (callback?.voipCallUiEvent == voipCall.VoipCallUiEvent.VOIP_CALL_EVENT_HANGUP) {
      // ...Implement call hang-up in the app.
  
      // Report the call status to Call Service Kit.
      voipCall.reportCallStateChange(callback.callId, voipCall.VoipCallState.VOIP_CALL_STATE_DISCONNECTED);
    }
  });
  ```
7. Unsubscribe from **voipCallUiEvent** if necessary, as the app no longer needs to detect the user's operations on the banner after the call ends.
  The sample code is as follows:
  ```
  // Unsubscribe from voipCallUiEvent.
  voipCall.off('voipCallUiEvent', callback => {
    hilog.info(0x0000, 'CallDemo', `Succeeded in unRegistering voipCallUiEvent, callId: ${callback.callId}`);
  });
  ```
