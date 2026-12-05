---
title: "Media Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mediakit-7003
fileName: js-apidiff-mediakit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:05"
---
# Media Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name：AVScreenCaptureRecorder； API declaration：setContentAutoRotation(enable: boolean): Promise<void>; Difference：801 | Class Name：AVScreenCaptureRecorder； API declaration：setContentAutoRotation(enable: boolean): Promise<void>; Difference：NA | api/@ohos.multimedia.media.d.ts |
| Function changed | Class Name：AVDownloaderManager； API declaration：setRequestTimeout(expired: number): void; Difference：expired: number | Class Name：AVDownloaderManager； API declaration：setRequestTimeout(timeout: number): void; Difference：timeout: number | api/@ohos.multimedia.media.d.ts |
| API added | NA | Class Name：global； API declaration：declare namespace videoProcessing Difference：declare namespace videoProcessing | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：videoProcessing； API declaration：interface VideoProcessorAiHdrStatus Difference：interface VideoProcessorAiHdrStatus | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：VideoProcessorAiHdrStatus； API declaration：enabled?: boolean; Difference：enabled?: boolean; | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：videoProcessing； API declaration：interface VideoProcessorStatus Difference：interface VideoProcessorStatus | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：VideoProcessorStatus； API declaration：aiHdr?: VideoProcessorAiHdrStatus; Difference：aiHdr?: VideoProcessorAiHdrStatus; | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：videoProcessing； API declaration：type VideoProcessorStatusCallback = (status: VideoProcessorStatus) => void; Difference：type VideoProcessorStatusCallback = (status: VideoProcessorStatus) => void; | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：videoProcessing； API declaration：interface VideoProcessor Difference：interface VideoProcessor | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：VideoProcessor； API declaration：getStatus(): Promise<VideoProcessorStatus \| undefined>; Difference：getStatus(): Promise<VideoProcessorStatus \| undefined>; | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：VideoProcessor； API declaration：onStatusChange(callback: VideoProcessorStatusCallback): void; Difference：onStatusChange(callback: VideoProcessorStatusCallback): void; | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：VideoProcessor； API declaration：offStatusChange(callback?: VideoProcessorStatusCallback): void; Difference：offStatusChange(callback?: VideoProcessorStatusCallback): void; | api/@ohos.multimedia.videoProcessing.d.ts |
| API added | NA | Class Name：videoProcessing； API declaration：function createVideoProcessor(): VideoProcessor; Difference：function createVideoProcessor(): VideoProcessor; | api/@ohos.multimedia.videoProcessing.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@ohos.multimedia.videoProcessing.d.ts Difference：MediaKit | api/@ohos.multimedia.videoProcessing.d.ts |
