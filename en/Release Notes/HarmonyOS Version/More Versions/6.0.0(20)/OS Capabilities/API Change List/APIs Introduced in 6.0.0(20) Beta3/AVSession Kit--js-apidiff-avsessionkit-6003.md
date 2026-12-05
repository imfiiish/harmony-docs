---
title: "AVSession Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-avsessionkit-6003
fileName: js-apidiff-avsessionkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:11"
---
# AVSession Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API updated to support for atomic services | Class Name: AVMediaDescription; API declaration: pcmSrc?: boolean; Difference: NA | Class Name: AVMediaDescription; API declaration: pcmSrc?: boolean; Difference: atomicservice | api/@ohos.multimedia.avsession.d.ts |
| API updated to support for atomic services | Class Name: DeviceInfo; API declaration: audioCapabilities?: AudioCapabilities; Difference: NA | Class Name: DeviceInfo; API declaration: audioCapabilities?: AudioCapabilities; Difference: atomicservice | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSession; API declaration: on(type: 'customDataChange', callback: Callback<Record<string, Object>>): void; Difference: on(type: 'customDataChange', callback: Callback<Record<string, Object>>): void; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSession; API declaration: off(type: 'customDataChange', callback?: Callback<Record<string, Object>>): void; Difference: off(type: 'customDataChange', callback?: Callback<Record<string, Object>>): void; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSession; API declaration: sendCustomData(data: Record<string, Object>): Promise<void>; Difference: sendCustomData(data: Record<string, Object>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVCastController; API declaration: sendCustomData(data: Record<string, Object>): Promise<void>; Difference: sendCustomData(data: Record<string, Object>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVCastController; API declaration: on(type: 'customDataChange', callback: Callback<Record<string, Object>>): void; Difference: on(type: 'customDataChange', callback: Callback<Record<string, Object>>): void; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVCastController; API declaration: off(type: 'customDataChange', callback?: Callback<Record<string, Object>>): void; Difference: off(type: 'customDataChange', callback?: Callback<Record<string, Object>>): void; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSessionController; API declaration: sendCustomData(data: Record<string, Object>): Promise<void>; Difference: sendCustomData(data: Record<string, Object>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSessionController; API declaration: on(type: 'customDataChange', callback: Callback<Record<string, Object>>): void; Difference: on(type: 'customDataChange', callback: Callback<Record<string, Object>>): void; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSessionController; API declaration: off(type: 'customDataChange', callback?: Callback<Record<string, Object>>): void; Difference: off(type: 'customDataChange', callback?: Callback<Record<string, Object>>): void; | api/@ohos.multimedia.avsession.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AVMediaDescription; API declaration: launchClientData?: string; Difference: launchClientData?: string; | api/@ohos.multimedia.avsession.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: DeviceInfo; API declaration: supportedPullClients?: Array<number>; Difference: supportedPullClients?: Array<number>; | api/@ohos.multimedia.avsession.d.ts |
