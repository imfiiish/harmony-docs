---
title: "Media Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mediakit-510
fileName: js-apidiff-mediakit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Media Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: AVErrorCode; API declaration: AVERR_SEEK_CONTINUOUS_UNSUPPORTED = 5410002 Difference: AVERR_SEEK_CONTINUOUS_UNSUPPORTED = 5410002 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVErrorCode; API declaration: AVERR_SUPER_RESOLUTION_UNSUPPORTED = 5410003 Difference: AVERR_SUPER_RESOLUTION_UNSUPPORTED = 5410003 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVErrorCode; API declaration: AVERR_SUPER_RESOLUTION_NOT_ENABLED = 5410004 Difference: AVERR_SUPER_RESOLUTION_NOT_ENABLED = 5410004 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: type OnSuperResolutionChanged = (enabled: boolean) => void; Difference: type OnSuperResolutionChanged = (enabled: boolean) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: interface SeiMessage Difference: interface SeiMessage | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: SeiMessage; API declaration: payloadType: number; Difference: payloadType: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: SeiMessage; API declaration: payload: ArrayBuffer; Difference: payload: ArrayBuffer; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: type OnSeiMessageHandle = (messages: Array<SeiMessage>, playbackPosition?: number) => void; Difference: type OnSeiMessageHandle = (messages: Array<SeiMessage>, playbackPosition?: number) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: type SourceOpenCallback = (request: MediaSourceLoadingRequest) => number; Difference: type SourceOpenCallback = (request: MediaSourceLoadingRequest) => number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: type SourceReadCallback = (uuid: number, requestedOffset: number, requestedLength: number) => void; Difference: type SourceReadCallback = (uuid: number, requestedOffset: number, requestedLength: number) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: type SourceCloseCallback = (uuid: number) => void; Difference: type SourceCloseCallback = (uuid: number) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: interface MediaSourceLoader Difference: interface MediaSourceLoader | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSourceLoader; API declaration: open: SourceOpenCallback; Difference: open: SourceOpenCallback; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSourceLoader; API declaration: read: SourceReadCallback; Difference: read: SourceReadCallback; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSourceLoader; API declaration: close: SourceCloseCallback; Difference: close: SourceCloseCallback; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: enum LoadingRequestError Difference: enum LoadingRequestError | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: LoadingRequestError; API declaration: LOADING_ERROR_SUCCESS = 0 Difference: LOADING_ERROR_SUCCESS = 0 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: LoadingRequestError; API declaration: LOADING_ERROR_NOT_READY = 1 Difference: LOADING_ERROR_NOT_READY = 1 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: LoadingRequestError; API declaration: LOADING_ERROR_NO_RESOURCE = 2 Difference: LOADING_ERROR_NO_RESOURCE = 2 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: LoadingRequestError; API declaration: LOADING_ERROR_INVAID_HANDLE = 3 Difference: LOADING_ERROR_INVAID_HANDLE = 3 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: LoadingRequestError; API declaration: LOADING_ERROR_ACCESS_DENIED = 4 Difference: LOADING_ERROR_ACCESS_DENIED = 4 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: LoadingRequestError; API declaration: LOADING_ERROR_ACCESS_TIMEOUT = 5 Difference: LOADING_ERROR_ACCESS_TIMEOUT = 5 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: LoadingRequestError; API declaration: LOADING_ERROR_AUTHORIZE_FAILED = 6 Difference: LOADING_ERROR_AUTHORIZE_FAILED = 6 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: interface MediaSourceLoadingRequest Difference: interface MediaSourceLoadingRequest | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSourceLoadingRequest; API declaration: url: string; Difference: url: string; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSourceLoadingRequest; API declaration: header?: Record<string, string>; Difference: header?: Record<string, string>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSourceLoadingRequest; API declaration: respondData(uuid: number, offset: number, buffer: ArrayBuffer): number; Difference: respondData(uuid: number, offset: number, buffer: ArrayBuffer): number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSourceLoadingRequest; API declaration: respondHeader(uuid: number, header?: Record<string, string>, redirectUrl?: string): void; Difference: respondHeader(uuid: number, header?: Record<string, string>, redirectUrl?: string): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSourceLoadingRequest; API declaration: finishLoading(uuid: number, state: LoadingRequestError): void; Difference: finishLoading(uuid: number, state: LoadingRequestError): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: ContainerFormatType; API declaration: CFT_AMR = 'amr' Difference: CFT_AMR = 'amr' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: SeekMode; API declaration: SEEK_CONTINUOUS = 3 Difference: SEEK_CONTINUOUS = 3 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: CodecMimeType; API declaration: AUDIO_AMR_NB = 'audio/3gpp' Difference: AUDIO_AMR_NB = 'audio/3gpp' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: CodecMimeType; API declaration: AUDIO_AMR_WB = 'audio/amr-wb' Difference: AUDIO_AMR_WB = 'audio/amr-wb' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: enum AVScreenCaptureFillMode Difference: enum AVScreenCaptureFillMode | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVScreenCaptureFillMode; API declaration: PRESERVE_ASPECT_RATIO = 0 Difference: PRESERVE_ASPECT_RATIO = 0 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVScreenCaptureFillMode; API declaration: SCALE_TO_FILL = 1 Difference: SCALE_TO_FILL = 1 | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: setPlaybackRange(startTimeMs: number, endTimeMs: number, mode?: SeekMode): Promise<void>; Difference: setPlaybackRange(startTimeMs: number, endTimeMs: number, mode?: SeekMode): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: isSeekContinuousSupported(): boolean; Difference: isSeekContinuousSupported(): boolean; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: getPlaybackPosition(): number; Difference: getPlaybackPosition(): number; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: setSuperResolution(enabled: boolean): Promise<void>; Difference: setSuperResolution(enabled: boolean): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: setVideoWindowSize(width: number, height: number): Promise<void>; Difference: setVideoWindowSize(width: number, height: number): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: on(type: 'seiMessageReceived', payloadTypes: Array<number>, callback: OnSeiMessageHandle): void; Difference: on(type: 'seiMessageReceived', payloadTypes: Array<number>, callback: OnSeiMessageHandle): void; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: off(type: 'seiMessageReceived', payloadTypes?: Array<number>, callback?: OnSeiMessageHandle): void; Difference: off(type: 'seiMessageReceived', payloadTypes?: Array<number>, callback?: OnSeiMessageHandle): void; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: on(type: 'superResolutionChanged', callback: OnSuperResolutionChanged): void; Difference: on(type: 'superResolutionChanged', callback: OnSuperResolutionChanged): void; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVPlayer; API declaration: off(type: 'superResolutionChanged', callback?: OnSuperResolutionChanged): void; Difference: off(type: 'superResolutionChanged', callback?: OnSuperResolutionChanged): void; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: MediaSource; API declaration: setMediaResourceLoaderDelegate(resourceLoader: MediaSourceLoader): void; Difference: setMediaResourceLoaderDelegate(resourceLoader: MediaSourceLoader): void; | api/@ohos.multimedia.media.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SoundPool; API declaration: on(type: 'playFinishedWithStreamId', callback: Callback<number>): void; Difference: on(type: 'playFinishedWithStreamId', callback: Callback<number>): void; | api/multimedia/soundPool.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: SoundPool; API declaration: off(type: 'playFinishedWithStreamId'): void; Difference: off(type: 'playFinishedWithStreamId'): void; | api/multimedia/soundPool.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PlaybackStrategy; API declaration: preferredBufferDurationForPlaying?: number; Difference: preferredBufferDurationForPlaying?: number; | api/@ohos.multimedia.media.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PlaybackStrategy; API declaration: enableSuperResolution?: boolean; Difference: enableSuperResolution?: boolean; | api/@ohos.multimedia.media.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: PlaybackStrategy; API declaration: thresholdForAutoQuickPlay?: number; Difference: thresholdForAutoQuickPlay?: number; | api/@ohos.multimedia.media.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AVRecorderConfig; API declaration: maxDuration?: number; Difference: maxDuration?: number; | api/@ohos.multimedia.media.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AVScreenCaptureRecordConfig; API declaration: fillMode?: AVScreenCaptureFillMode; Difference: fillMode?: AVScreenCaptureFillMode; | api/@ohos.multimedia.media.d.ts |
