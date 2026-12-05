---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-telephonykit-6101
fileName: js-apidiff-telephonykit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Telephony Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: radio; API declaration: function getRadioTechSync(slotId: number): NetworkRadioTech; Difference: NA | Class Name: radio; API declaration: function getRadioTechSync(slotId: number): NetworkRadioTech; Difference: 201,401,8300001,8300002,8300003,8300999 | api/@ohos.telephony.radio.d.ts |
| API added | NA | Class Name: call; API declaration: function answerCall(callback: AsyncCallback<void>): void; Difference: function answerCall(callback: AsyncCallback<void>): void; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: call; API declaration: function hangUpCall(callback: AsyncCallback<void>): void; Difference: function hangUpCall(callback: AsyncCallback<void>): void; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: call; API declaration: function rejectCall(callback: AsyncCallback<void>): void; Difference: function rejectCall(callback: AsyncCallback<void>): void; | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: call; API declaration: export enum CCallState Difference: export enum CCallState | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_UNKNOWN = -1 Difference: CCALL_STATE_UNKNOWN = -1 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_ACTIVE = 0 Difference: CCALL_STATE_ACTIVE = 0 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_HOLDING = 1 Difference: CCALL_STATE_HOLDING = 1 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_DIALING = 2 Difference: CCALL_STATE_DIALING = 2 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_ALERTING = 3 Difference: CCALL_STATE_ALERTING = 3 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_INCOMING = 4 Difference: CCALL_STATE_INCOMING = 4 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_WAITING = 5 Difference: CCALL_STATE_WAITING = 5 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_DISCONNECTED = 6 Difference: CCALL_STATE_DISCONNECTED = 6 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_DISCONNECTING = 7 Difference: CCALL_STATE_DISCONNECTING = 7 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_IDLE = 8 Difference: CCALL_STATE_IDLE = 8 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: CCallState; API declaration: CCALL_STATE_ANSWERED = 9 Difference: CCALL_STATE_ANSWERED = 9 | api/@ohos.telephony.call.d.ts |
| API added | NA | Class Name: observer; API declaration: type CCallState = call.CCallState; Difference: type CCallState = call.CCallState; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: observer; API declaration: function onCCallStateChange(callback: Callback<CCallStateInfo>, options?: ObserverOptions): void; Difference: function onCCallStateChange(callback: Callback<CCallStateInfo>, options?: ObserverOptions): void; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: observer; API declaration: function offCCallStateChange(callback?: Callback<CCallStateInfo>): void; Difference: function offCCallStateChange(callback?: Callback<CCallStateInfo>): void; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: observer; API declaration: export interface CCallStateInfo Difference: export interface CCallStateInfo | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: CCallStateInfo; API declaration: state: CCallState; Difference: state: CCallState; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: CCallStateInfo; API declaration: teleNumber: string; Difference: teleNumber: string; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: observer; API declaration: function onGetSimActiveState(slotId: number, callback: Callback<boolean>): void; Difference: function onGetSimActiveState(slotId: number, callback: Callback<boolean>): void; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: observer; API declaration: function offGetSimActiveState(callback?: Callback<boolean>): void; Difference: function offGetSimActiveState(callback?: Callback<boolean>): void; | api/@ohos.telephony.observer.d.ts |
| API added | NA | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, accountId: number, callback: AsyncCallback<void>): void; Difference: function importVCard(context: Context, filePath: string, accountId: number, callback: AsyncCallback<void>): void; | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, accountId?: number): Promise<void>; Difference: function importVCard(context: Context, filePath: string, accountId?: number): Promise<void>; | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, callback: AsyncCallback<void>): void; Difference: function importVCard(context: Context, filePath: string, callback: AsyncCallback<void>): void; | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, options: VCardBuilderOptions, callback: AsyncCallback<string>): void; Difference: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, options: VCardBuilderOptions, callback: AsyncCallback<string>): void; | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, options?: VCardBuilderOptions): Promise<string>; Difference: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, options?: VCardBuilderOptions): Promise<string>; | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, callback: AsyncCallback<string>): void; Difference: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, callback: AsyncCallback<string>): void; | api/@ohos.telephony.vcard.d.ts |
