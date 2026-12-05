---
title: "Call Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-callkit-b065
fileName: js-apidiff-callkit-b065
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Beta引入的API"
updated: "2026-11-30 09:44:37"
---
# Call Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：voipCall； API声明：function reportCallStateChange(callId: string, callState: VoipCallState, callType: VoipCallType): Promise<void>; 差异内容：function reportCallStateChange(callId: string, callState: VoipCallState, callType: VoipCallType): Promise<void>; | api/@hms.telephony.voipCall.d.ts |
| 新增API | NA | 类名：VoipCallAttribute； API声明：isConferenceCall?: boolean; 差异内容：isConferenceCall?: boolean; | api/@hms.telephony.voipCall.d.ts |
| 新增API | NA | 类名：VoipCallAttribute； API声明：isVoiceAnswerSupported?: boolean; 差异内容：isVoiceAnswerSupported?: boolean; | api/@hms.telephony.voipCall.d.ts |
| 新增API | NA | 类名：VoipCallState； API声明：VOIP_CALL_STATE_ANSWERED = 6 差异内容：VOIP_CALL_STATE_ANSWERED = 6 | api/@hms.telephony.voipCall.d.ts |
| 新增API | NA | 类名：VoipCallState； API声明：VOIP_CALL_STATE_DISCONNECTING = 7 差异内容：VOIP_CALL_STATE_DISCONNECTING = 7 | api/@hms.telephony.voipCall.d.ts |
