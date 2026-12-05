---
title: "Media Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mediakit-6021
fileName: js-apidiff-mediakit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Media Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: media; API declaration: enum PickerMode Difference: enum PickerMode | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PickerMode; API declaration: WINDOW_ONLY = 0 Difference: WINDOW_ONLY = 0 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PickerMode; API declaration: SCREEN_ONLY = 1 Difference: SCREEN_ONLY = 1 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PickerMode; API declaration: SCREEN_AND_WINDOW = 2 Difference: SCREEN_AND_WINDOW = 2 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: enum AacProfile Difference: enum AacProfile | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AacProfile; API declaration: AAC_LC = 0 Difference: AAC_LC = 0 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AacProfile; API declaration: AAC_HE = 1 Difference: AAC_HE = 1 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AacProfile; API declaration: AAC_HE_V2 = 2 Difference: AAC_HE_V2 = 2 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVRecorderProfile; API declaration: aacProfile?: AacProfile; Difference: aacProfile?: AacProfile; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVScreenCaptureRecorder; API declaration: setPickerMode(pickerMode: PickerMode): Promise<void>; Difference: setPickerMode(pickerMode: PickerMode): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVScreenCaptureRecorder; API declaration: excludePickerWindows(excludedWindows: Array<number>): Promise<void>; Difference: excludePickerWindows(excludedWindows: Array<number>): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVScreenCaptureRecorder; API declaration: presentPicker(): Promise<void>; Difference: presentPicker(): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: media; API declaration: function createAVTranscoder(): Promise<AVTranscoder>; Difference: NA | Class Name: media; API declaration: function createAVTranscoder(): Promise<AVTranscoder>; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: ContainerFormatType; API declaration: CFT_MPEG_4 = 'mp4' Difference: NA | Class Name: ContainerFormatType; API declaration: CFT_MPEG_4 = 'mp4' Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: CodecMimeType; API declaration: VIDEO_AVC = 'video/avc' Difference: NA | Class Name: CodecMimeType; API declaration: VIDEO_AVC = 'video/avc' Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: CodecMimeType; API declaration: VIDEO_HEVC = 'video/hevc' Difference: NA | Class Name: CodecMimeType; API declaration: VIDEO_HEVC = 'video/hevc' Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: media; API declaration: interface AVTranscoderConfig Difference: NA | Class Name: media; API declaration: interface AVTranscoderConfig Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoderConfig; API declaration: audioBitrate?: number; Difference: NA | Class Name: AVTranscoderConfig; API declaration: audioBitrate?: number; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoderConfig; API declaration: audioCodec?: CodecMimeType; Difference: NA | Class Name: AVTranscoderConfig; API declaration: audioCodec?: CodecMimeType; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoderConfig; API declaration: fileFormat: ContainerFormatType; Difference: NA | Class Name: AVTranscoderConfig; API declaration: fileFormat: ContainerFormatType; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoderConfig; API declaration: videoBitrate?: number; Difference: NA | Class Name: AVTranscoderConfig; API declaration: videoBitrate?: number; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoderConfig; API declaration: videoCodec?: CodecMimeType; Difference: NA | Class Name: AVTranscoderConfig; API declaration: videoCodec?: CodecMimeType; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoderConfig; API declaration: videoFrameWidth?: number; Difference: NA | Class Name: AVTranscoderConfig; API declaration: videoFrameWidth?: number; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoderConfig; API declaration: videoFrameHeight?: number; Difference: NA | Class Name: AVTranscoderConfig; API declaration: videoFrameHeight?: number; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoderConfig; API declaration: enableBFrame?: boolean; Difference: NA | Class Name: AVTranscoderConfig; API declaration: enableBFrame?: boolean; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: media; API declaration: interface AVTranscoder Difference: NA | Class Name: media; API declaration: interface AVTranscoder Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: fdSrc: AVFileDescriptor; Difference: NA | Class Name: AVTranscoder; API declaration: fdSrc: AVFileDescriptor; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: fdDst: number; Difference: NA | Class Name: AVTranscoder; API declaration: fdDst: number; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: prepare(config: AVTranscoderConfig): Promise<void>; Difference: NA | Class Name: AVTranscoder; API declaration: prepare(config: AVTranscoderConfig): Promise<void>; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: start(): Promise<void>; Difference: NA | Class Name: AVTranscoder; API declaration: start(): Promise<void>; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: pause(): Promise<void>; Difference: NA | Class Name: AVTranscoder; API declaration: pause(): Promise<void>; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: resume(): Promise<void>; Difference: NA | Class Name: AVTranscoder; API declaration: resume(): Promise<void>; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: cancel(): Promise<void>; Difference: NA | Class Name: AVTranscoder; API declaration: cancel(): Promise<void>; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: release(): Promise<void>; Difference: NA | Class Name: AVTranscoder; API declaration: release(): Promise<void>; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: on(type: 'complete', callback: Callback<void>): void; Difference: NA | Class Name: AVTranscoder; API declaration: on(type: 'complete', callback: Callback<void>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: on(type: 'error', callback: ErrorCallback): void; Difference: NA | Class Name: AVTranscoder; API declaration: on(type: 'error', callback: ErrorCallback): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: on(type: 'progressUpdate', callback: Callback<number>): void; Difference: NA | Class Name: AVTranscoder; API declaration: on(type: 'progressUpdate', callback: Callback<number>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: off(type: 'complete', callback?: Callback<void>): void; Difference: NA | Class Name: AVTranscoder; API declaration: off(type: 'complete', callback?: Callback<void>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: off(type: 'error', callback?: ErrorCallback): void; Difference: NA | Class Name: AVTranscoder; API declaration: off(type: 'error', callback?: ErrorCallback): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVTranscoder; API declaration: off(type: 'progressUpdate', callback?: Callback<number>): void; Difference: NA | Class Name: AVTranscoder; API declaration: off(type: 'progressUpdate', callback?: Callback<number>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
