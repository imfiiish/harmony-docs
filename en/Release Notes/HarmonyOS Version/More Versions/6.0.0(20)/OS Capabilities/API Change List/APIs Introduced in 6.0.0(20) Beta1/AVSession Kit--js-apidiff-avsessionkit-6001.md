---
title: "AVSession Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-avsessionkit-6001
fileName: js-apidiff-avsessionkit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:11"
---
# AVSession Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: AVSession; API declaration: on(type: 'playFromAssetId', callback: (assetId: number) => void): void; Difference: NA | Class Name: AVSession; API declaration: on(type: 'playFromAssetId', callback: (assetId: number) => void): void; Difference: 20 | api/@ohos.multimedia.avsession.d.ts |
| API deprecated version changed | Class Name: AVSession; API declaration: off(type: 'playFromAssetId', callback?: (assetId: number) => void): void; Difference: NA | Class Name: AVSession; API declaration: off(type: 'playFromAssetId', callback?: (assetId: number) => void): void; Difference: 20 | api/@ohos.multimedia.avsession.d.ts |
| Custom type changed | Class Name: avSession; API declaration: type AVControlCommandType = 'play' \| 'pause' \| 'stop' \| 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'seek' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite' \| 'playFromAssetId' \| 'answer' \| 'hangUp' \| 'toggleCallMute' \| 'setTargetLoopMode'; Difference: 'play' \| 'pause' \| 'stop' \| 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'seek' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite' \| 'playFromAssetId' \| 'answer' \| 'hangUp' \| 'toggleCallMute' \| 'setTargetLoopMode' | Class Name: avSession; API declaration: type AVControlCommandType = 'play' \| 'pause' \| 'stop' \| 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'seek' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite' \| 'playFromAssetId' \| 'playWithAssetId' \| 'answer' \| 'hangUp' \| 'toggleCallMute' \| 'setTargetLoopMode'; Difference: 'play' \| 'pause' \| 'stop' \| 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'seek' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite' \| 'playFromAssetId' \| 'playWithAssetId' \| 'answer' \| 'hangUp' \| 'toggleCallMute' \| 'setTargetLoopMode' | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: global; API declaration: export declare struct AVInputCastPicker Difference: export declare struct AVInputCastPicker | api/@ohos.multimedia.avInputCastPicker.d.ets |
| API added | NA | Class Name: AVInputCastPicker; API declaration: @Prop customPicker?: CustomBuilder; Difference: @Prop customPicker?: CustomBuilder; | api/@ohos.multimedia.avInputCastPicker.d.ets |
| API added | NA | Class Name: AVInputCastPicker; API declaration: onStateChange?: OnPickerStateCallback; Difference: onStateChange?: OnPickerStateCallback; | api/@ohos.multimedia.avInputCastPicker.d.ets |
| API added | NA | Class Name: global; API declaration: export type OnPickerStateCallback = (state: AVCastPickerState) => void; Difference: export type OnPickerStateCallback = (state: AVCastPickerState) => void; | api/@ohos.multimedia.avInputCastPicker.d.ets |
| API added | NA | Class Name: ProtocolType; API declaration: TYPE_CAST_PLUS_AUDIO = 8 Difference: TYPE_CAST_PLUS_AUDIO = 8 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: interface AudioCapabilities Difference: interface AudioCapabilities | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: AudioCapabilities; API declaration: readonly streamInfos: Array<audio.AudioStreamInfo>; Difference: readonly streamInfos: Array<audio.AudioStreamInfo>; | api/@ohos.multimedia.avsession.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.multimedia.avInputCastPicker.d.ets Difference: AVSessionKit | api/@ohos.multimedia.avInputCastPicker.d.ets |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSession; API declaration: on(type: 'playWithAssetId', callback: Callback<string>): void; Difference: on(type: 'playWithAssetId', callback: Callback<string>): void; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSession; API declaration: off(type: 'playWithAssetId', callback?: Callback<string>): void; Difference: off(type: 'playWithAssetId', callback?: Callback<string>): void; | api/@ohos.multimedia.avsession.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AVMediaDescription; API declaration: pcmSrc?: boolean; Difference: pcmSrc?: boolean; | api/@ohos.multimedia.avsession.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: DeviceInfo; API declaration: audioCapabilities?: AudioCapabilities; Difference: audioCapabilities?: AudioCapabilities; | api/@ohos.multimedia.avsession.d.ts |
