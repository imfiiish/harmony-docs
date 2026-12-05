---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-audiokit-510
fileName: js-apidiff-audiokit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:11"
---
# Audio Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: AudioStreamManager; API declaration: off(type: 'audioRendererChange'): void; Difference: NA | Class Name: AudioStreamManager; API declaration: off(type: 'audioRendererChange', callback?: Callback<AudioRendererChangeInfoArray>): void; Difference: callback?: Callback<AudioRendererChangeInfoArray> | api/@ohos.multimedia.audio.d.ts |
| Function changed | Class Name: AudioStreamManager; API declaration: off(type: 'audioCapturerChange'): void; Difference: NA | Class Name: AudioStreamManager; API declaration: off(type: 'audioCapturerChange', callback?: Callback<AudioCapturerChangeInfoArray>): void; Difference: callback?: Callback<AudioCapturerChangeInfoArray> | api/@ohos.multimedia.audio.d.ts |
| Function changed | Class Name: AudioRenderer; API declaration: off(type: 'markReach'): void; Difference: NA | Class Name: AudioRenderer; API declaration: off(type: 'markReach', callback?: Callback<number>): void; Difference: callback?: Callback<number> | api/@ohos.multimedia.audio.d.ts |
| Function changed | Class Name: AudioRenderer; API declaration: off(type: 'periodReach'): void; Difference: NA | Class Name: AudioRenderer; API declaration: off(type: 'periodReach', callback?: Callback<number>): void; Difference: callback?: Callback<number> | api/@ohos.multimedia.audio.d.ts |
| Function changed | Class Name: AudioCapturer; API declaration: off(type: 'markReach'): void; Difference: NA | Class Name: AudioCapturer; API declaration: off(type: 'markReach', callback?: Callback<number>): void; Difference: callback?: Callback<number> | api/@ohos.multimedia.audio.d.ts |
| Function changed | Class Name: AudioCapturer; API declaration: off(type: 'periodReach'): void; Difference: NA | Class Name: AudioCapturer; API declaration: off(type: 'periodReach', callback?: Callback<number>): void; Difference: callback?: Callback<number> | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: DeviceType; API declaration: USB_DEVICE = 25 Difference: USB_DEVICE = 25 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: DeviceType; API declaration: REMOTE_DAUDIO = 29 Difference: REMOTE_DAUDIO = 29 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: interface AudioSpatializationManager Difference: interface AudioSpatializationManager | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioSpatializationManager; API declaration: isSpatializationEnabledForCurrentDevice(): boolean; Difference: isSpatializationEnabledForCurrentDevice(): boolean; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioSpatializationManager; API declaration: on(type: 'spatializationEnabledChangeForCurrentDevice', callback: Callback<boolean>): void; Difference: on(type: 'spatializationEnabledChangeForCurrentDevice', callback: Callback<boolean>): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioSpatializationManager; API declaration: off(type: 'spatializationEnabledChangeForCurrentDevice', callback?: Callback<boolean>): void; Difference: off(type: 'spatializationEnabledChangeForCurrentDevice', callback?: Callback<boolean>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioManager; API declaration: getSpatializationManager(): AudioSpatializationManager; Difference: getSpatializationManager(): AudioSpatializationManager; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioVolumeGroupManager; API declaration: off(type: 'ringerModeChange', callback?: Callback<AudioRingMode>): void; Difference: off(type: 'ringerModeChange', callback?: Callback<AudioRingMode>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioRenderer; API declaration: off(type: 'audioInterrupt', callback?: Callback<InterruptEvent>): void; Difference: off(type: 'audioInterrupt', callback?: Callback<InterruptEvent>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioRenderer; API declaration: off(type: 'stateChange', callback?: Callback<AudioState>): void; Difference: off(type: 'stateChange', callback?: Callback<AudioState>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioCapturer; API declaration: off(type: 'stateChange', callback?: Callback<AudioState>): void; Difference: off(type: 'stateChange', callback?: Callback<AudioState>): void; | api/@ohos.multimedia.audio.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AudioDeviceDescriptor; API declaration: readonly spatializationSupported?: boolean; Difference: readonly spatializationSupported?: boolean; | api/@ohos.multimedia.audio.d.ts |
