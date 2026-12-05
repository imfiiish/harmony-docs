---
title: "Media Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mediakit-6002
fileName: js-apidiff-mediakit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:12"
---
# Media Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export enum ErrorType Difference: export enum ErrorType | api/multimedia/soundPool.d.ts |
| API added | NA | Class Name: ErrorType; API declaration: LOAD_ERROR = 1 Difference: LOAD_ERROR = 1 | api/multimedia/soundPool.d.ts |
| API added | NA | Class Name: ErrorType; API declaration: PLAY_ERROR = 2 Difference: PLAY_ERROR = 2 | api/multimedia/soundPool.d.ts |
| API added | NA | Class Name: global; API declaration: export interface ErrorInfo Difference: export interface ErrorInfo | api/multimedia/soundPool.d.ts |
| API added | NA | Class Name: ErrorInfo; API declaration: errorCode: T; Difference: errorCode: T; | api/multimedia/soundPool.d.ts |
| API added | NA | Class Name: ErrorInfo; API declaration: errorType?: ErrorType; Difference: errorType?: ErrorType; | api/multimedia/soundPool.d.ts |
| API added | NA | Class Name: ErrorInfo; API declaration: soundId?: number; Difference: soundId?: number; | api/multimedia/soundPool.d.ts |
| API added | NA | Class Name: ErrorInfo; API declaration: streamId?: number; Difference: streamId?: number; | api/multimedia/soundPool.d.ts |
| API added | NA | Class Name: VideoScaleType; API declaration: VIDEO_SCALE_TYPE_SCALED_ASPECT = 2 Difference: VIDEO_SCALE_TYPE_SCALED_ASPECT = 2 | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVPlayer; API declaration: off(type: 'volumeChange', callback?: Callback<number>): void; Difference: NA | Class Name: AVPlayer; API declaration: off(type: 'volumeChange', callback?: Callback<number>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVPlayer; API declaration: off(type: 'endOfStream', callback?: Callback<void>): void; Difference: NA | Class Name: AVPlayer; API declaration: off(type: 'endOfStream', callback?: Callback<void>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVPlayer; API declaration: off(type: 'speedDone', callback?: Callback<number>): void; Difference: NA | Class Name: AVPlayer; API declaration: off(type: 'speedDone', callback?: Callback<number>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVPlayer; API declaration: off(type: 'bitrateDone', callback?: Callback<number>): void; Difference: NA | Class Name: AVPlayer; API declaration: off(type: 'bitrateDone', callback?: Callback<number>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVPlayer; API declaration: off(type: 'durationUpdate', callback?: Callback<number>): void; Difference: NA | Class Name: AVPlayer; API declaration: off(type: 'durationUpdate', callback?: Callback<number>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| API updated to support for atomic services | Class Name: AVPlayer; API declaration: off(type: 'startRenderFrame', callback?: Callback<void>): void; Difference: NA | Class Name: AVPlayer; API declaration: off(type: 'startRenderFrame', callback?: Callback<void>): void; Difference: atomicservice | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SoundPool; API declaration: on(type: 'errorOccurred', callback: Callback<ErrorInfo>): void; Difference: on(type: 'errorOccurred', callback: Callback<ErrorInfo>): void; | api/multimedia/soundPool.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SoundPool; API declaration: off(type: 'errorOccurred', callback?: Callback<ErrorInfo>): void; Difference: off(type: 'errorOccurred', callback?: Callback<ErrorInfo>): void; | api/multimedia/soundPool.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVMetadataExtractor; API declaration: setUrlSource(url: string, headers?: Record<string, string>): void; Difference: setUrlSource(url: string, headers?: Record<string, string>): void; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVMetadataExtractor; API declaration: fetchFrameByTime(timeUs: number, options: AVImageQueryOptions, param: PixelMapParams): Promise<image.PixelMap>; Difference: fetchFrameByTime(timeUs: number, options: AVImageQueryOptions, param: PixelMapParams): Promise<image.PixelMap>; | api/@ohos.multimedia.media.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AVRecorderProfile; API declaration: enableBFrame?: boolean; Difference: enableBFrame?: boolean; | api/@ohos.multimedia.media.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AVScreenCaptureStrategy; API declaration: enableBFrame?: boolean; Difference: enableBFrame?: boolean; | api/@ohos.multimedia.media.d.ts |
| Export symbol added | Class Name: global; API declaration: export enum ErrorType Difference: NA | Class Name: global; API declaration: Difference: export enum ErrorType | api/multimedia/soundPool.d.ts |
| Export symbol added | Class Name: global; API declaration: export interface ErrorInfo Difference: NA | Class Name: global; API declaration: Difference: export interface ErrorInfo | api/multimedia/soundPool.d.ts |
