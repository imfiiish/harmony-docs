---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-telephonykit-6011
fileName: js-apidiff-telephonykit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:13"
---
# Telephony Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: call; API declaration: export enum TelCallState Difference: export enum TelCallState | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: TelCallState; API declaration: TEL_CALL_STATE_UNKNOWN = -1 Difference: TEL_CALL_STATE_UNKNOWN = -1 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: TelCallState; API declaration: TEL_CALL_STATE_IDLE = 0 Difference: TEL_CALL_STATE_IDLE = 0 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: TelCallState; API declaration: TEL_CALL_STATE_RINGING = 1 Difference: TEL_CALL_STATE_RINGING = 1 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: TelCallState; API declaration: TEL_CALL_STATE_OFFHOOK = 2 Difference: TEL_CALL_STATE_OFFHOOK = 2 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: TelCallState; API declaration: TEL_CALL_STATE_ANSWERED = 3 Difference: TEL_CALL_STATE_ANSWERED = 3 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: TelCallState; API declaration: TEL_CALL_STATE_CONNECTED = 4 Difference: TEL_CALL_STATE_CONNECTED = 4 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: observer; API declaration: type TelCallState = call.TelCallState; Difference: type TelCallState = call.TelCallState; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: observer; API declaration: function on(type: 'callStateChangeEx', callback: Callback<TelCallState>, options?: ObserverOptions): void; Difference: function on(type: 'callStateChangeEx', callback: Callback<TelCallState>, options?: ObserverOptions): void; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: observer; API declaration: function off(type: 'callStateChangeEx', callback?: Callback<TelCallState>): void; Difference: function off(type: 'callStateChangeEx', callback?: Callback<TelCallState>): void; | api/@ohos.telephony.observer.d.ts |
