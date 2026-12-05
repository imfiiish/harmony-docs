---
title: "Media Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mediakit-6101
fileName: js-apidiff-mediakit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Media Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: AVMetadataExtractor; API declaration: fetchMetadata(callback: AsyncCallback<AVMetadata>): void; Difference: NA | Class Name: AVMetadataExtractor; API declaration: fetchMetadata(callback: AsyncCallback<AVMetadata>): void; Difference: 5411012 | api/@ohos.multimedia.media.d.ts |
| Error code added | Class Name: AVMetadataExtractor; API declaration: fetchMetadata(): Promise<AVMetadata>; Difference: NA | Class Name: AVMetadataExtractor; API declaration: fetchMetadata(): Promise<AVMetadata>; Difference: 5411012 | api/@ohos.multimedia.media.d.ts |
| Error code added | Class Name: AVMetadataExtractor; API declaration: fetchFrameByTime(timeUs: number, options: AVImageQueryOptions, param: PixelMapParams): Promise<image.PixelMap>; Difference: NA | Class Name: AVMetadataExtractor; API declaration: fetchFrameByTime(timeUs: number, options: AVImageQueryOptions, param: PixelMapParams): Promise<image.PixelMap>; Difference: 5411012 | api/@ohos.multimedia.media.d.ts |
| Error code added | Class Name: AVPlayer; API declaration: on(type: 'error', callback: ErrorCallback): void; Difference: NA | Class Name: AVPlayer; API declaration: on(type: 'error', callback: ErrorCallback): void; Difference: 5411012 | api/@ohos.multimedia.media.d.ts |
| Permission changed | Class Name: AVRecorder; API declaration: prepare(config: AVRecorderConfig): Promise<void>; Difference: ohos.permission.MICROPHONE | Class Name: AVRecorder; API declaration: prepare(config: AVRecorderConfig): Promise<void>; Difference: ohos.permission.MICROPHONE This permission is required only if audio recording is involved. | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: enum SoundInterruptMode Difference: enum SoundInterruptMode | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: SoundInterruptMode; API declaration: NO_INTERRUPT = 0 Difference: NO_INTERRUPT = 0 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: SoundInterruptMode; API declaration: SAME_SOUND_INTERRUPT = 1 Difference: SAME_SOUND_INTERRUPT = 1 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVMetadataExtractor; API declaration: fetchFramesByTimes(timesUs: number[], queryOption: AVImageQueryOptions, param: PixelMapParams, callback: OnFrameFetched): void; Difference: fetchFramesByTimes(timesUs: number[], queryOption: AVImageQueryOptions, param: PixelMapParams, callback: OnFrameFetched): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVMetadataExtractor; API declaration: cancelAllFetchFrames(): void; Difference: cancelAllFetchFrames(): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVMetadata; API declaration: description?: string; Difference: description?: string; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: enum FetchResult Difference: enum FetchResult | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: FetchResult; API declaration: FETCH_FAILED = 0 Difference: FETCH_FAILED = 0 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: FetchResult; API declaration: FETCH_SUCCEEDED = 1 Difference: FETCH_SUCCEEDED = 1 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: FetchResult; API declaration: FETCH_CANCELED = 2 Difference: FETCH_CANCELED = 2 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: interface FrameInfo Difference: interface FrameInfo | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: FrameInfo; API declaration: requestedTimeUs: number; Difference: requestedTimeUs: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: FrameInfo; API declaration: actualTimeUs?: number; Difference: actualTimeUs?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: FrameInfo; API declaration: image?: image.PixelMap; Difference: image?: image.PixelMap; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: FrameInfo; API declaration: result: FetchResult; Difference: result: FetchResult; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: type OnFrameFetched = (frameInfo: FrameInfo, err?: BusinessError<void>) => void; Difference: type OnFrameFetched = (frameInfo: FrameInfo, err?: BusinessError<void>) => void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVErrorCode; API declaration: AVERR_IO_CLEARTEXT_NOT_PERMITTED = 5411012 Difference: AVERR_IO_CLEARTEXT_NOT_PERMITTED = 5411012 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: enum AVMetricsEventType Difference: enum AVMetricsEventType | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVMetricsEventType; API declaration: AV_METRICS_EVENT_STALLING = 1 Difference: AV_METRICS_EVENT_STALLING = 1 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: interface AVMetricsEvent Difference: interface AVMetricsEvent | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVMetricsEvent; API declaration: event: AVMetricsEventType; Difference: event: AVMetricsEventType; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVMetricsEvent; API declaration: timeStamp: number; Difference: timeStamp: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVMetricsEvent; API declaration: playbackPosition: number; Difference: playbackPosition: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVMetricsEvent; API declaration: details: Record<string, Object>; Difference: details: Record<string, Object>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVPlayer; API declaration: getPlaybackStatisticMetrics(): Promise<PlaybackMetrics>; Difference: getPlaybackStatisticMetrics(): Promise<PlaybackMetrics>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVPlayer; API declaration: getCurrentPresentationTimestamp(): number; Difference: getCurrentPresentationTimestamp(): number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVPlayer; API declaration: getPlaybackRate(): Promise<number>; Difference: getPlaybackRate(): Promise<number>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVPlayer; API declaration: onMetricsEvent(callback: Callback<Array<AVMetricsEvent>>): void; Difference: onMetricsEvent(callback: Callback<Array<AVMetricsEvent>>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVPlayer; API declaration: offMetricsEvent(callback?: Callback<Array<AVMetricsEvent>>): void; Difference: offMetricsEvent(callback?: Callback<Array<AVMetricsEvent>>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: enum PlaybackMetricsKey Difference: enum PlaybackMetricsKey | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: PREPARE_DURATION = 'prepare_duration' Difference: PREPARE_DURATION = 'prepare_duration' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: RESOURCE_CONNECTION_DURATION = 'resource_connection_duration' Difference: RESOURCE_CONNECTION_DURATION = 'resource_connection_duration' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: FIRST_FRAME_DECAPSULATION_DURATION = 'first_frame_decapsulation_duration' Difference: FIRST_FRAME_DECAPSULATION_DURATION = 'first_frame_decapsulation_duration' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: TOTAL_PLAYING_TIME = 'total_playback_time' Difference: TOTAL_PLAYING_TIME = 'total_playback_time' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: DOWNLOAD_REQUESTS_COUNT = 'loading_requests_count' Difference: DOWNLOAD_REQUESTS_COUNT = 'loading_requests_count' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: TOTAL_DOWNLOAD_TIME = 'total_loading_time' Difference: TOTAL_DOWNLOAD_TIME = 'total_loading_time' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: TOTAL_DOWNLOAD_SIZE = 'total_loading_bytes' Difference: TOTAL_DOWNLOAD_SIZE = 'total_loading_bytes' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: STALLING_COUNT = 'stalling_count' Difference: STALLING_COUNT = 'stalling_count' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: PlaybackMetricsKey; API declaration: TOTAL_STALLING_TIME = 'total_stalling_time' Difference: TOTAL_STALLING_TIME = 'total_stalling_time' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: media; API declaration: type PlaybackMetrics = Record<PlaybackMetricsKey, Object>; Difference: type PlaybackMetrics = Record<PlaybackMetricsKey, Object>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaSource; API declaration: enableOfflineCache(enable: boolean): void; Difference: enableOfflineCache(enable: boolean): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaDescriptionKey; API declaration: MD_KEY_MIME_TYPE = 'mime_type' Difference: MD_KEY_MIME_TYPE = 'mime_type' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaDescriptionKey; API declaration: MD_KEY_REFERENCE_TRACK_IDS = 'ref_track_ids' Difference: MD_KEY_REFERENCE_TRACK_IDS = 'ref_track_ids' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: MediaDescriptionKey; API declaration: MD_KEY_TRACK_REFERENCE_TYPE = 'track_ref_type' Difference: MD_KEY_TRACK_REFERENCE_TYPE = 'track_ref_type' | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: AVScreenCaptureStrategy; API declaration: privacyMaskMode?: number; Difference: privacyMaskMode?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name: SoundPool; API declaration: setInterruptMode(interruptMode: media.SoundInterruptMode): void; Difference: setInterruptMode(interruptMode: media.SoundInterruptMode): void; | api/multimedia/soundPool.d.ts |
