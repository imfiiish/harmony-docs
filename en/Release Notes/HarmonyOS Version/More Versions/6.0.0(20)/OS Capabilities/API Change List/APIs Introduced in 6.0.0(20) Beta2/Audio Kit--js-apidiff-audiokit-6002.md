---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-audiokit-6002
fileName: js-apidiff-audiokit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:11"
---
# Audio Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: audio; API declaration: function createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>; Difference: function createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: enum AudioLoopbackMode Difference: enum AudioLoopbackMode | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackMode; API declaration: HARDWARE = 0 Difference: HARDWARE = 0 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: enum AudioLoopbackStatus Difference: enum AudioLoopbackStatus | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackStatus; API declaration: UNAVAILABLE_DEVICE = -2 Difference: UNAVAILABLE_DEVICE = -2 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackStatus; API declaration: UNAVAILABLE_SCENE = -1 Difference: UNAVAILABLE_SCENE = -1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackStatus; API declaration: AVAILABLE_IDLE = 0 Difference: AVAILABLE_IDLE = 0 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackStatus; API declaration: AVAILABLE_RUNNING = 1 Difference: AVAILABLE_RUNNING = 1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: DeviceType; API declaration: NEARLINK = 31 Difference: NEARLINK = 31 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: interface AudioLoopback Difference: interface AudioLoopback | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopback; API declaration: getStatus(): Promise<AudioLoopbackStatus>; Difference: getStatus(): Promise<AudioLoopbackStatus>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopback; API declaration: setVolume(volume: number): Promise<void>; Difference: setVolume(volume: number): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopback; API declaration: on(type: 'statusChange', callback: Callback<AudioLoopbackStatus>): void; Difference: on(type: 'statusChange', callback: Callback<AudioLoopbackStatus>): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopback; API declaration: off(type: 'statusChange', callback?: Callback<AudioLoopbackStatus>): void; Difference: off(type: 'statusChange', callback?: Callback<AudioLoopbackStatus>): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopback; API declaration: enable(enable: boolean): Promise<boolean>; Difference: enable(enable: boolean): Promise<boolean>; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioStreamManager; API declaration: isRecordingAvailable(capturerInfo: AudioCapturerInfo): boolean; Difference: isRecordingAvailable(capturerInfo: AudioCapturerInfo): boolean; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioStreamManager; API declaration: isAudioLoopbackSupported(mode: AudioLoopbackMode): boolean; Difference: isAudioLoopbackSupported(mode: AudioLoopbackMode): boolean; | api/@ohos.multimedia.audio.d.ts |
