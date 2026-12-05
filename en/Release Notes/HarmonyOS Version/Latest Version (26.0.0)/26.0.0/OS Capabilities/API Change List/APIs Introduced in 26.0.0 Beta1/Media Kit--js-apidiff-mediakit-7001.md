---
title: "Media Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mediakit-7001
fileName: js-apidiff-mediakit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Media Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：media； API declaration：function createMediaSourceWithFd(fdSrc: AVFileDescriptor): MediaSource \| undefined; Difference：function createMediaSourceWithFd(fdSrc: AVFileDescriptor): MediaSource \| undefined; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：function createMediaSourceWithDataSource(dataSrc: AVDataSrcDescriptor): MediaSource \| undefined; Difference：function createMediaSourceWithDataSource(dataSrc: AVDataSrcDescriptor): MediaSource \| undefined; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：interface AVTimedMetaData Difference：interface AVTimedMetaData | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVTimedMetaData； API declaration：id?: string; Difference：id?: string; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVTimedMetaData； API declaration：classify?: string; Difference：classify?: string; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVTimedMetaData； API declaration：start: number; Difference：start: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVTimedMetaData； API declaration：duration: number; Difference：duration: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVTimedMetaData； API declaration：contents: Record<string, object>; Difference：contents: Record<string, object>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetadataExtractor； API declaration：fetchMetadataWithTimeout(timeoutMs: number): Promise<AVMetadata \| undefined>; Difference：fetchMetadataWithTimeout(timeoutMs: number): Promise<AVMetadata \| undefined>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetadataExtractor； API declaration：fetchFrameByTimeWithTimeout(timeUs: number, options: AVImageQueryOptions, param: PixelMapParams, timeoutMs: number): Promise<image.PixelMap \| undefined>; Difference：fetchFrameByTimeWithTimeout(timeUs: number, options: AVImageQueryOptions, param: PixelMapParams, timeoutMs: number): Promise<image.PixelMap \| undefined>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetadataExtractor； API declaration：fetchFramesByTimesWithTimeout(timesUs: number[], queryOption: AVImageQueryOptions, param: PixelMapParams, timeoutMs: number, callback: OnFrameFetched): void; Difference：fetchFramesByTimesWithTimeout(timesUs: number[], queryOption: AVImageQueryOptions, param: PixelMapParams, timeoutMs: number, callback: OnFrameFetched): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVMetadata； API declaration：encoder?: string; Difference：encoder?: string; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：interface VideoSize Difference：interface VideoSize | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：VideoSize； API declaration：width?: number; Difference：width?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：VideoSize； API declaration：height?: number; Difference：height?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：interface TrackSelectionFilter Difference：interface TrackSelectionFilter | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：maxVideoBitrate?: number; Difference：maxVideoBitrate?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：minVideoBitrate?: number; Difference：minVideoBitrate?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：maxVideoFrameRate?: number; Difference：maxVideoFrameRate?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：minVideoFrameRate?: number; Difference：minVideoFrameRate?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：maxVideoResolution?: VideoSize; Difference：maxVideoResolution?: VideoSize; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：minVideoResolution?: VideoSize; Difference：minVideoResolution?: VideoSize; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：preferredVideoMimeTypes?: Array<string>; Difference：preferredVideoMimeTypes?: Array<string>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：maxAudioBitrate?: number; Difference：maxAudioBitrate?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：minAudioBitrate?: number; Difference：minAudioBitrate?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：maxAudioChannels?: number; Difference：maxAudioChannels?: number; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：preferredAudioMimeTypes?: Array<string>; Difference：preferredAudioMimeTypes?: Array<string>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：preferredAudioLanguages?: Array<string>; Difference：preferredAudioLanguages?: Array<string>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：TrackSelectionFilter； API declaration：preferredSubtitleLanguages?: Array<string>; Difference：preferredSubtitleLanguages?: Array<string>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：getTrackSelectionFilter(): Promise<TrackSelectionFilter>; Difference：getTrackSelectionFilter(): Promise<TrackSelectionFilter>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：setTrackSelectionFilter(filter: TrackSelectionFilter): Promise<void>; Difference：setTrackSelectionFilter(filter: TrackSelectionFilter): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：getLoadedTimeRanges(): Promise<Array<Range>>; Difference：getLoadedTimeRanges(): Promise<Array<Range>>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：getSeekableTimeRanges(): Promise<Array<Range>>; Difference：getSeekableTimeRanges(): Promise<Array<Range>>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：seekToDefaultPosition(): void; Difference：seekToDefaultPosition(): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：advanceToNextMediaSource(): Promise<void>; Difference：advanceToNextMediaSource(): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：advanceToPrevMediaSource(): Promise<void>; Difference：advanceToPrevMediaSource(): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：getCurrentMediaSource(): MediaSource \| undefined; Difference：getCurrentMediaSource(): MediaSource \| undefined; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：addPlaybackMediaSource(src: MediaSource, id?: string): Promise<string>; Difference：addPlaybackMediaSource(src: MediaSource, id?: string): Promise<string>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：removePlaybackMediaSource(id: string): Promise<void>; Difference：removePlaybackMediaSource(id: string): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：clearPlaybackList(): Promise<void>; Difference：clearPlaybackList(): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：advanceToMediaSource(id: string): Promise<void>; Difference：advanceToMediaSource(id: string): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：getMediaSources(): Array<MediaSource \| undefined>; Difference：getMediaSources(): Array<MediaSource \| undefined>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：playlistLoopMode?: PlaylistLoopMode; Difference：playlistLoopMode?: PlaylistLoopMode; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：onPlaybackContentChanged(callback: Callback<string>): void; Difference：onPlaybackContentChanged(callback: Callback<string>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：offPlaybackContentChanged(callback?: Callback<string>): void; Difference：offPlaybackContentChanged(callback?: Callback<string>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：onTimedMetaData(callback: Callback<AVTimedMetaData>): void; Difference：onTimedMetaData(callback: Callback<AVTimedMetaData>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVPlayer； API declaration：offTimedMetaData(callback?: Callback<AVTimedMetaData>): void; Difference：offTimedMetaData(callback?: Callback<AVTimedMetaData>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：media； API declaration：enum PlaylistLoopMode Difference：enum PlaylistLoopMode | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PlaylistLoopMode； API declaration：PLAYLIST_LOOP_MODE_ALL = 1 Difference：PLAYLIST_LOOP_MODE_ALL = 1 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PlaylistLoopMode； API declaration：PLAYLIST_LOOP_MODE_ONE = 2 Difference：PLAYLIST_LOOP_MODE_ONE = 2 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PlaylistLoopMode； API declaration：PLAYLIST_LOOP_MODE_SHUFFLE = 3 Difference：PLAYLIST_LOOP_MODE_SHUFFLE = 3 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PlaylistLoopMode； API declaration：PLAYLIST_LOOP_MODE_NONE = 4 Difference：PLAYLIST_LOOP_MODE_NONE = 4 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：MediaSource； API declaration：getID(): string; Difference：getID(): string; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVRecorder； API declaration：setMetadata(metadata: Record<string, string>): void; Difference：setMetadata(metadata: Record<string, string>): void; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PickerMode； API declaration：APP_ONLY = 3 Difference：APP_ONLY = 3 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PickerMode； API declaration：WINDOW_AND_APP = 4 Difference：WINDOW_AND_APP = 4 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PickerMode； API declaration：SCREEN_AND_APP = 5 Difference：SCREEN_AND_APP = 5 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：PickerMode； API declaration：SCREEN_WINDOW_AND_APP = 6 Difference：SCREEN_WINDOW_AND_APP = 6 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureStateCode； API declaration：SCREENCAPTURE_STATE_PAUSED_BY_USER = 11 Difference：SCREENCAPTURE_STATE_PAUSED_BY_USER = 11 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureStateCode； API declaration：SCREENCAPTURE_STATE_RESUMED_BY_USER = 12 Difference：SCREENCAPTURE_STATE_RESUMED_BY_USER = 12 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureStateCode； API declaration：SCREENCAPTURE_STATE_PAUSED_BY_APP = 13 Difference：SCREENCAPTURE_STATE_PAUSED_BY_APP = 13 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureStateCode； API declaration：SCREENCAPTURE_STATE_RESUMED_BY_APP = 14 Difference：SCREENCAPTURE_STATE_RESUMED_BY_APP = 14 | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureStrategy； API declaration：enablePause?: boolean; Difference：enablePause?: boolean; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureRecorder； API declaration：pauseRecording(): Promise<void>; Difference：pauseRecording(): Promise<void>; | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：AVScreenCaptureRecorder； API declaration：resumeRecording(): Promise<void>; Difference：resumeRecording(): Promise<void>; | api/@ohos.multimedia.media.d.ts |
