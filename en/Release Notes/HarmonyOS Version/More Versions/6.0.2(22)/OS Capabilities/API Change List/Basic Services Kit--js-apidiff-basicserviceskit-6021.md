---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-6021
fileName: js-apidiff-basicserviceskit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name: settings; API declaration: function setValueSync(dataAbilityHelper: DataAbilityHelper, name: string, value: string): boolean; Difference: ohos.permission.MANAGE_SECURE_SETTINGS | Class Name: settings; API declaration: function setValueSync(dataAbilityHelper: DataAbilityHelper, name: string, value: string): boolean; Difference: ohos.permission.MANAGE_SETTINGS | api/@ohos.settings.d.ts |
| API added | NA | Class Name: emitter; API declaration: export class Emitter Difference: export class Emitter | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: on(eventId: string, callback: Callback<EventData>): void; Difference: on(eventId: string, callback: Callback<EventData>): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: on<T>(eventId: string, callback: Callback<GenericEventData<T>>): void; Difference: on<T>(eventId: string, callback: Callback<GenericEventData<T>>): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: once(eventId: string, callback: Callback<EventData>): void; Difference: once(eventId: string, callback: Callback<EventData>): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: once<T>(eventId: string, callback: Callback<GenericEventData<T>>): void; Difference: once<T>(eventId: string, callback: Callback<GenericEventData<T>>): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: off(eventId: string): void; Difference: off(eventId: string): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: off(eventId: string, callback: Callback<EventData>): void; Difference: off(eventId: string, callback: Callback<EventData>): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: off<T>(eventId: string, callback: Callback<GenericEventData<T>>): void; Difference: off<T>(eventId: string, callback: Callback<GenericEventData<T>>): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: emit(eventId: string, data?: EventData): void; Difference: emit(eventId: string, data?: EventData): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: emit<T>(eventId: string, data?: GenericEventData<T>): void; Difference: emit<T>(eventId: string, data?: GenericEventData<T>): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: emit(eventId: string, options: Options, data?: EventData): void; Difference: emit(eventId: string, options: Options, data?: EventData): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: emit<T>(eventId: string, options: Options, data?: GenericEventData<T>): void; Difference: emit<T>(eventId: string, options: Options, data?: GenericEventData<T>): void; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: Emitter; API declaration: getListenerCount(eventId: string): number; Difference: getListenerCount(eventId: string): number; | api/@ohos.events.emitter.d.ts |
| API added | NA | Class Name: pasteboard; API declaration: type UpdateCallback = () => void; Difference: type UpdateCallback = () => void; | api/@ohos.pasteboard.d.ts |
| API added | NA | Class Name: SystemPasteboard; API declaration: onRemoteUpdate(callback: UpdateCallback): void; Difference: onRemoteUpdate(callback: UpdateCallback): void; | api/@ohos.pasteboard.d.ts |
| API added | NA | Class Name: SystemPasteboard; API declaration: offRemoteUpdate(callback?: UpdateCallback): void; Difference: offRemoteUpdate(callback?: UpdateCallback): void; | api/@ohos.pasteboard.d.ts |
| API added | NA | Class Name: Notification; API declaration: wantAgent?: WantAgent; Difference: wantAgent?: WantAgent; | api/@ohos.request.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.annotation.d.ets Difference: BasicServicesKit | api/@ohos.annotation.d.ets |
