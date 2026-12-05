---
title: "Media Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mediakit-7002
fileName: js-apidiff-mediakit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Media Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：AVPlayer； API declaration：on(type: 'error', callback: ErrorCallback): void; Difference：NA | Class Name：AVPlayer； API declaration：on(type: 'error', callback: ErrorCallback): void; Difference：5400103 | api/@ohos.multimedia.media.d.ts |
| Permission changed | Class Name：AVRecorder； API declaration：prepare(config: AVRecorderConfig): Promise<void>; Difference：ohos.permission.MICROPHONE This permission is required only if audio recording is involved. | Class Name：AVRecorder； API declaration：prepare(config: AVRecorderConfig): Promise<void>; Difference：ohos.permission.MICROPHONE This permission is required only if audio recording is involved. [since 12] | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：function createAVAdsController(player: AVPlayer): Promise<AVAdsController \| undefined>; Difference：function createAVAdsController(player: AVPlayer): Promise<AVAdsController \| undefined>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：type OnAdsEventLoadingErrorHandle = (adsId: string, reason: BusinessError) => void; Difference：type OnAdsEventLoadingErrorHandle = (adsId: string, reason: BusinessError) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：type OnAdsEventAdsStartedHandle = (adsId: string, duration: number) => void; Difference：type OnAdsEventAdsStartedHandle = (adsId: string, duration: number) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：interface AVAdsController Difference：interface AVAdsController | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：addAdsMediaSource(src: MediaSource, start: number): Promise<string>; Difference：addAdsMediaSource(src: MediaSource, start: number): Promise<string>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：removeAdsMediaSource(id: string): void; Difference：removeAdsMediaSource(id: string): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：skipCurrentAdsMediaSource(): void; Difference：skipCurrentAdsMediaSource(): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：disableAllAdsMediaSource(): void; Difference：disableAllAdsMediaSource(): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：release(): void; Difference：release(): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：onAdsEventListenerLoadingError(callback: OnAdsEventLoadingErrorHandle): void; Difference：onAdsEventListenerLoadingError(callback: OnAdsEventLoadingErrorHandle): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：onAdsListenerAdsStarted(callback: OnAdsEventAdsStartedHandle): void; Difference：onAdsListenerAdsStarted(callback: OnAdsEventAdsStartedHandle): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：onAdsListenerAdsSkipped(callback: Callback<string>): void; Difference：onAdsListenerAdsSkipped(callback: Callback<string>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：onAdsListenerAdsCompleted(callback: Callback<string>): void; Difference：onAdsListenerAdsCompleted(callback: Callback<string>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：offAdsEventListenerLoadingError(callback?: OnAdsEventLoadingErrorHandle): void; Difference：offAdsEventListenerLoadingError(callback?: OnAdsEventLoadingErrorHandle): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：offAdsListenerAdsStarted(callback?: OnAdsEventAdsStartedHandle): void; Difference：offAdsListenerAdsStarted(callback?: OnAdsEventAdsStartedHandle): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：offAdsListenerAdsSkipped(callback?: Callback<string>): void; Difference：offAdsListenerAdsSkipped(callback?: Callback<string>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVAdsController； API declaration：offAdsListenerAdsCompleted(callback?: Callback<string>): void; Difference：offAdsListenerAdsCompleted(callback?: Callback<string>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetricsEventType； API declaration：AV_METRICS_EVENT_LIP_ASYNC = 2 Difference：AV_METRICS_EVENT_LIP_ASYNC = 2 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetricsEventType； API declaration：AV_METRICS_EVENT_LOADINGRATE_CHANGE = 3 Difference：AV_METRICS_EVENT_LOADINGRATE_CHANGE = 3 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetricsEventType； API declaration：AV_METRICS_EVENT_LOADING_ERROR = 4 Difference：AV_METRICS_EVENT_LOADING_ERROR = 4 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetricsEventType； API declaration：AV_METRICS_EVENT_CONTENT_CHANGED = 5 Difference：AV_METRICS_EVENT_CONTENT_CHANGED = 5 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetricsEventType； API declaration：AV_METRICS_EVENT_CONTENT_DISCONTINUITY = 6 Difference：AV_METRICS_EVENT_CONTENT_DISCONTINUITY = 6 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetricsEventType； API declaration：AV_METRICS_EVENT_AUDIO_ABNORMAL = 7 Difference：AV_METRICS_EVENT_AUDIO_ABNORMAL = 7 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：getCurrentTrack(trackType: MediaType): Promise<number>; Difference：getCurrentTrack(trackType: MediaType): Promise<number>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：privacyType?: audio.AudioPrivacyType; Difference：privacyType?: audio.AudioPrivacyType; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PlaybackMetricsKey； API declaration：LIP_ASYNC_COUNT = 'lip_async_count' Difference：LIP_ASYNC_COUNT = 'lip_async_count' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PlaybackMetricsKey； API declaration：TOTAL_LIP_ASYNC_TIME = 'total_lip_async_time' Difference：TOTAL_LIP_ASYNC_TIME = 'total_lip_async_time' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVRecorder； API declaration：addWatermark(watermark: image.PixelMap, config: WatermarkConfiguration): Promise<number>; Difference：addWatermark(watermark: image.PixelMap, config: WatermarkConfiguration): Promise<number>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：CodecMimeType； API declaration：AUDIO_RAW = 'audio/raw' Difference：AUDIO_RAW = 'audio/raw' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureRecorder； API declaration：addWatermark(watermark: image.PixelMap, config: WatermarkConfiguration): Promise<number>; Difference：addWatermark(watermark: image.PixelMap, config: WatermarkConfiguration): Promise<number>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureRecorder； API declaration：setContentAutoRotation(enable: boolean): Promise<void>; Difference：setContentAutoRotation(enable: boolean): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVTranscoderConfig； API declaration：audioCodecV2?: CodecMimeType; Difference：audioCodecV2?: CodecMimeType; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVTranscoder； API declaration：addWatermark(watermark: image.PixelMap, config: WatermarkConfiguration): Promise<number>; Difference：addWatermark(watermark: image.PixelMap, config: WatermarkConfiguration): Promise<number>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：interface WatermarkConfiguration Difference：interface WatermarkConfiguration | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：WatermarkConfiguration； API declaration：top: number; Difference：top: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：WatermarkConfiguration； API declaration：left: number; Difference：left: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：WatermarkConfiguration； API declaration：width?: number; Difference：width?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：WatermarkConfiguration； API declaration：height?: number; Difference：height?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：function createMediaSourceWithDirectory(path: string): Promise<MediaSource \| undefined>; Difference：function createMediaSourceWithDirectory(path: string): Promise<MediaSource \| undefined>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：function createAVDownloaderManager(): Promise<AVDownloaderManager>; Difference：function createAVDownloaderManager(): Promise<AVDownloaderManager>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：type AVDownloadTaskState = 'init' \| 'queued' \| 'running' \| 'completed' \| 'paused' \| 'removing' \| 'error'; Difference：type AVDownloadTaskState = 'init' \| 'queued' \| 'running' \| 'completed' \| 'paused' \| 'removing' \| 'error'; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：type OnAVDownloadTaskStateHandle = (taskId: string, state: AVDownloadTaskState) => void; Difference：type OnAVDownloadTaskStateHandle = (taskId: string, state: AVDownloadTaskState) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：type OnAVDownloadProgressChangeHandle = (taskId: string, progress: number) => void; Difference：type OnAVDownloadProgressChangeHandle = (taskId: string, progress: number) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：interface AVDownloaderManager Difference：interface AVDownloaderManager | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：allowsCellularAccess(value: boolean): void; Difference：allowsCellularAccess(value: boolean): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：setRequestTimeout(expired: number): void; Difference：setRequestTimeout(expired: number): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：addAVDownloadTask(source: MediaSource): string; Difference：addAVDownloadTask(source: MediaSource): string; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：removeDownloadTask(taskId?: string): void; Difference：removeDownloadTask(taskId?: string): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：pauseDownloadTask(taskId?: string): void; Difference：pauseDownloadTask(taskId?: string): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：resumeDownloadTask(taskId?: string): void; Difference：resumeDownloadTask(taskId?: string): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：getDownloadTasks(): Array<string>; Difference：getDownloadTasks(): Array<string>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：getTaskCacheDirectory(taskId: string): string; Difference：getTaskCacheDirectory(taskId: string): string; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：getTaskStatus(taskId: string): AVDownloadTaskState; Difference：getTaskStatus(taskId: string): AVDownloadTaskState; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：getTaskProgress(taskId: string): number; Difference：getTaskProgress(taskId: string): number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：onStatusChange(callback: OnAVDownloadTaskStateHandle): void; Difference：onStatusChange(callback: OnAVDownloadTaskStateHandle): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：onProgressChange(callback: OnAVDownloadProgressChangeHandle): void; Difference：onProgressChange(callback: OnAVDownloadProgressChangeHandle): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：offStatusChange(callback?: OnAVDownloadTaskStateHandle): void; Difference：offStatusChange(callback?: OnAVDownloadTaskStateHandle): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：offProgressChange(callback?: OnAVDownloadProgressChangeHandle): void; Difference：offProgressChange(callback?: OnAVDownloadProgressChangeHandle): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVDownloaderManager； API declaration：release(): void; Difference：release(): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PlayParameters； API declaration：pitch?: number; Difference：pitch?: number; | api/multimedia/soundPool.d.ts |
