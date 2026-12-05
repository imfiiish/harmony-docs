---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-audiokit-6002
fileName: js-apidiff-audiokit-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:18"
---
# Audio Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：audio； API声明：function createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>; 差异内容：function createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>; | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：audio； API声明：enum AudioLoopbackMode 差异内容：enum AudioLoopbackMode | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopbackMode； API声明：HARDWARE = 0 差异内容：HARDWARE = 0 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：audio； API声明：enum AudioLoopbackStatus 差异内容：enum AudioLoopbackStatus | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopbackStatus； API声明：UNAVAILABLE_DEVICE = -2 差异内容：UNAVAILABLE_DEVICE = -2 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopbackStatus； API声明：UNAVAILABLE_SCENE = -1 差异内容：UNAVAILABLE_SCENE = -1 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopbackStatus； API声明：AVAILABLE_IDLE = 0 差异内容：AVAILABLE_IDLE = 0 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopbackStatus； API声明：AVAILABLE_RUNNING = 1 差异内容：AVAILABLE_RUNNING = 1 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：DeviceType； API声明：NEARLINK = 31 差异内容：NEARLINK = 31 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：audio； API声明：interface AudioLoopback 差异内容：interface AudioLoopback | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopback； API声明：getStatus(): Promise<AudioLoopbackStatus>; 差异内容：getStatus(): Promise<AudioLoopbackStatus>; | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopback； API声明：setVolume(volume: number): Promise<void>; 差异内容：setVolume(volume: number): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopback； API声明：on(type: 'statusChange', callback: Callback<AudioLoopbackStatus>): void; 差异内容：on(type: 'statusChange', callback: Callback<AudioLoopbackStatus>): void; | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopback； API声明：off(type: 'statusChange', callback?: Callback<AudioLoopbackStatus>): void; 差异内容：off(type: 'statusChange', callback?: Callback<AudioLoopbackStatus>): void; | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioLoopback； API声明：enable(enable: boolean): Promise<boolean>; 差异内容：enable(enable: boolean): Promise<boolean>; | api/@ohos.multimedia.audio.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：AudioStreamManager； API声明：isRecordingAvailable(capturerInfo: AudioCapturerInfo): boolean; 差异内容：isRecordingAvailable(capturerInfo: AudioCapturerInfo): boolean; | api/@ohos.multimedia.audio.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：AudioStreamManager； API声明：isAudioLoopbackSupported(mode: AudioLoopbackMode): boolean; 差异内容：isAudioLoopbackSupported(mode: AudioLoopbackMode): boolean; | api/@ohos.multimedia.audio.d.ts |
