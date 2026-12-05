---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-audiokit-6001
fileName: js-apidiff-audiokit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:11"
---
# Audio Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: InterruptHint; API declaration: INTERRUPT_HINT_MUTE = 6 Difference: INTERRUPT_HINT_MUTE = 6 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: InterruptHint; API declaration: INTERRUPT_HINT_UNMUTE = 7 Difference: INTERRUPT_HINT_UNMUTE = 7 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: SourceType; API declaration: SOURCE_TYPE_LIVE = 17 Difference: SOURCE_TYPE_LIVE = 17 | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioManager; API declaration: on(type: 'audioSceneChange', callback: Callback<AudioScene>): void; Difference: on(type: 'audioSceneChange', callback: Callback<AudioScene>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioManager; API declaration: off(type: 'audioSceneChange', callback?: Callback<AudioScene>): void; Difference: off(type: 'audioSceneChange', callback?: Callback<AudioScene>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioStreamManager; API declaration: isAcousticEchoCancelerSupported(sourceType: SourceType): boolean; Difference: isAcousticEchoCancelerSupported(sourceType: SourceType): boolean; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioCapturer; API declaration: setWillMuteWhenInterrupted(muteWhenInterrupted: boolean): Promise<void>; Difference: setWillMuteWhenInterrupted(muteWhenInterrupted: boolean): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
