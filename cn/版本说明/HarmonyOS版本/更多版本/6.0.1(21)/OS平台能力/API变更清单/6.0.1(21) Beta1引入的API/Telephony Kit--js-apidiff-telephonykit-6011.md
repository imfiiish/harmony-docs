---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-telephonykit-6011
fileName: js-apidiff-telephonykit-6011
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.1(21) > OS平台能力 > API变更清单 > 6.0.1(21) Beta1引入的API"
updated: "2026-11-30 09:44:21"
---
# Telephony Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：call； API声明：export enum TelCallState 差异内容：export enum TelCallState | api/@ohos.telephony.call.d.ts |
| 新增API | NA | 类名：TelCallState； API声明：TEL_CALL_STATE_UNKNOWN = -1 差异内容：TEL_CALL_STATE_UNKNOWN = -1 | api/@ohos.telephony.call.d.ts |
| 新增API | NA | 类名：TelCallState； API声明：TEL_CALL_STATE_IDLE = 0 差异内容：TEL_CALL_STATE_IDLE = 0 | api/@ohos.telephony.call.d.ts |
| 新增API | NA | 类名：TelCallState； API声明：TEL_CALL_STATE_RINGING = 1 差异内容：TEL_CALL_STATE_RINGING = 1 | api/@ohos.telephony.call.d.ts |
| 新增API | NA | 类名：TelCallState； API声明：TEL_CALL_STATE_OFFHOOK = 2 差异内容：TEL_CALL_STATE_OFFHOOK = 2 | api/@ohos.telephony.call.d.ts |
| 新增API | NA | 类名：TelCallState； API声明：TEL_CALL_STATE_ANSWERED = 3 差异内容：TEL_CALL_STATE_ANSWERED = 3 | api/@ohos.telephony.call.d.ts |
| 新增API | NA | 类名：TelCallState； API声明：TEL_CALL_STATE_CONNECTED = 4 差异内容：TEL_CALL_STATE_CONNECTED = 4 | api/@ohos.telephony.call.d.ts |
| 新增API | NA | 类名：observer； API声明：type TelCallState = call.TelCallState; 差异内容：type TelCallState = call.TelCallState; | api/@ohos.telephony.observer.d.ts |
| 新增API | NA | 类名：observer； API声明：function on(type: 'callStateChangeEx', callback: Callback<TelCallState>, options?: ObserverOptions): void; 差异内容：function on(type: 'callStateChangeEx', callback: Callback<TelCallState>, options?: ObserverOptions): void; | api/@ohos.telephony.observer.d.ts |
| 新增API | NA | 类名：observer； API声明：function off(type: 'callStateChangeEx', callback?: Callback<TelCallState>): void; 差异内容：function off(type: 'callStateChangeEx', callback?: Callback<TelCallState>): void; | api/@ohos.telephony.observer.d.ts |
