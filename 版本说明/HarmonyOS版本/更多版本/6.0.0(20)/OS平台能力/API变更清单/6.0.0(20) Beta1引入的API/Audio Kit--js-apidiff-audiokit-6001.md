---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-audiokit-6001
fileName: js-apidiff-audiokit-6001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta1引入的API"
updated: "2026-11-30 09:44:18"
---
# Audio Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：InterruptHint； API声明：INTERRUPT_HINT_MUTE = 6 差异内容：INTERRUPT_HINT_MUTE = 6 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：InterruptHint； API声明：INTERRUPT_HINT_UNMUTE = 7 差异内容：INTERRUPT_HINT_UNMUTE = 7 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：SourceType； API声明：SOURCE_TYPE_LIVE = 17 差异内容：SOURCE_TYPE_LIVE = 17 | api/@ohos.multimedia.audio.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：AudioManager； API声明：on(type: 'audioSceneChange', callback: Callback<AudioScene>): void; 差异内容：on(type: 'audioSceneChange', callback: Callback<AudioScene>): void; | api/@ohos.multimedia.audio.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：AudioManager； API声明：off(type: 'audioSceneChange', callback?: Callback<AudioScene>): void; 差异内容：off(type: 'audioSceneChange', callback?: Callback<AudioScene>): void; | api/@ohos.multimedia.audio.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：AudioStreamManager； API声明：isAcousticEchoCancelerSupported(sourceType: SourceType): boolean; 差异内容：isAcousticEchoCancelerSupported(sourceType: SourceType): boolean; | api/@ohos.multimedia.audio.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：AudioCapturer； API声明：setWillMuteWhenInterrupted(muteWhenInterrupted: boolean): Promise<void>; 差异内容：setWillMuteWhenInterrupted(muteWhenInterrupted: boolean): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
