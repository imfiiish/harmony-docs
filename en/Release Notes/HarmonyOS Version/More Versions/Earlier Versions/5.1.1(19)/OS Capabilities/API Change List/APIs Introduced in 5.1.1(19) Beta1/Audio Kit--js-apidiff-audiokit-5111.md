---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-audiokit-5111
fileName: js-apidiff-audiokit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Audio Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: AudioStreamManager; API declaration: off(type: 'audioRendererChange', callback?: Callback<AudioRendererChangeInfoArray>): void; Difference: 401 | Class Name: AudioStreamManager; API declaration: off(type: 'audioRendererChange', callback?: Callback<AudioRendererChangeInfoArray>): void; Difference: NA | api/@ohos.multimedia.audio.d.ts |
| Error code deleted | Class Name: AudioStreamManager; API declaration: off(type: 'audioCapturerChange', callback?: Callback<AudioCapturerChangeInfoArray>): void; Difference: 401 | Class Name: AudioStreamManager; API declaration: off(type: 'audioCapturerChange', callback?: Callback<AudioCapturerChangeInfoArray>): void; Difference: NA | api/@ohos.multimedia.audio.d.ts |
| Error code deleted | Class Name: AudioVolumeGroupManager; API declaration: off(type: 'ringerModeChange', callback?: Callback<AudioRingMode>): void; Difference: 401 | Class Name: AudioVolumeGroupManager; API declaration: off(type: 'ringerModeChange', callback?: Callback<AudioRingMode>): void; Difference: NA | api/@ohos.multimedia.audio.d.ts |
| Error code deleted | Class Name: AudioSpatializationManager; API declaration: on(type: 'spatializationEnabledChangeForCurrentDevice', callback: Callback<boolean>): void; Difference: 401 | Class Name: AudioSpatializationManager; API declaration: on(type: 'spatializationEnabledChangeForCurrentDevice', callback: Callback<boolean>): void; Difference: NA | api/@ohos.multimedia.audio.d.ts |
| Error code deleted | Class Name: AudioSpatializationManager; API declaration: off(type: 'spatializationEnabledChangeForCurrentDevice', callback?: Callback<boolean>): void; Difference: 401 | Class Name: AudioSpatializationManager; API declaration: off(type: 'spatializationEnabledChangeForCurrentDevice', callback?: Callback<boolean>): void; Difference: NA | api/@ohos.multimedia.audio.d.ts |
| Error code deleted | Class Name: AudioRenderer; API declaration: off(type: 'audioInterrupt', callback?: Callback<InterruptEvent>): void; Difference: 401 | Class Name: AudioRenderer; API declaration: off(type: 'audioInterrupt', callback?: Callback<InterruptEvent>): void; Difference: NA | api/@ohos.multimedia.audio.d.ts |
| Error code deleted | Class Name: AudioRenderer; API declaration: off(type: 'stateChange', callback?: Callback<AudioState>): void; Difference: 401 | Class Name: AudioRenderer; API declaration: off(type: 'stateChange', callback?: Callback<AudioState>): void; Difference: NA | api/@ohos.multimedia.audio.d.ts |
| Error code deleted | Class Name: AudioCapturer; API declaration: off(type: 'stateChange', callback?: Callback<AudioState>): void; Difference: 401 | Class Name: AudioCapturer; API declaration: off(type: 'stateChange', callback?: Callback<AudioState>): void; Difference: NA | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: DeviceType; API declaration: HDMI = 27 Difference: HDMI = 27 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: DeviceType; API declaration: LINE_DIGITAL = 28 Difference: LINE_DIGITAL = 28 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: enum AudioVolumeMode Difference: enum AudioVolumeMode | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioVolumeMode; API declaration: SYSTEM_GLOBAL = 0 Difference: SYSTEM_GLOBAL = 0 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioVolumeMode; API declaration: APP_INDIVIDUAL = 1 Difference: APP_INDIVIDUAL = 1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: interface AudioTimestampInfo Difference: interface AudioTimestampInfo | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioTimestampInfo; API declaration: readonly framePos: number; Difference: readonly framePos: number; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioTimestampInfo; API declaration: readonly timestamp: number; Difference: readonly timestamp: number; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioVolumeManager; API declaration: getAppVolumePercentage(): Promise<number>; Difference: getAppVolumePercentage(): Promise<number>; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioVolumeManager; API declaration: setAppVolumePercentage(volume: number): Promise<void>; Difference: setAppVolumePercentage(volume: number): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioVolumeManager; API declaration: on(type: 'appVolumeChange', callback: Callback<VolumeEvent>): void; Difference: on(type: 'appVolumeChange', callback: Callback<VolumeEvent>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioVolumeManager; API declaration: off(type: 'appVolumeChange', callback?: Callback<VolumeEvent>): void; Difference: off(type: 'appVolumeChange', callback?: Callback<VolumeEvent>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioRenderer; API declaration: getAudioTimestampInfo(): Promise<AudioTimestampInfo>; Difference: getAudioTimestampInfo(): Promise<AudioTimestampInfo>; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioRenderer; API declaration: getAudioTimestampInfoSync(): AudioTimestampInfo; Difference: getAudioTimestampInfoSync(): AudioTimestampInfo; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioCapturer; API declaration: getAudioTimestampInfo(): Promise<AudioTimestampInfo>; Difference: getAudioTimestampInfo(): Promise<AudioTimestampInfo>; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioCapturer; API declaration: getAudioTimestampInfoSync(): AudioTimestampInfo; Difference: getAudioTimestampInfoSync(): AudioTimestampInfo; | api/@ohos.multimedia.audio.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AudioRendererInfo; API declaration: volumeMode?: AudioVolumeMode; Difference: volumeMode?: AudioVolumeMode; | api/@ohos.multimedia.audio.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: VolumeEvent; API declaration: volumeMode?: AudioVolumeMode; Difference: volumeMode?: AudioVolumeMode; | api/@ohos.multimedia.audio.d.ts |
