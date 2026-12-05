---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-audiokit-7002
fileName: js-apidiff-audiokit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Audio Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name：audio； API declaration：function createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>; Difference：201,801 | Class Name：audio； API declaration：function createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>; Difference：NA | api/@ohos.multimedia.audio.d.ts |
| Permission changed | Class Name：audio； API declaration：function createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>; Difference：ohos.permission.MICROPHONE | Class Name：audio； API declaration：function createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>; Difference：NA | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：audio； API declaration：type DeviceTypeArray = Array<DeviceType>; Difference：type DeviceTypeArray = Array<DeviceType>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioManager； API declaration：getDeviceEnhanceManager(): AudioDeviceEnhanceManager; Difference：getDeviceEnhanceManager(): AudioDeviceEnhanceManager; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioManager； API declaration：getDebuggingManager(): AudioDebuggingManager; Difference：getDebuggingManager(): AudioDebuggingManager; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioManager； API declaration：getRecordingManager(): AudioRecordingManager; Difference：getRecordingManager(): AudioRecordingManager; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioRoutingManager； API declaration：declareDeviceTypesCompatibility(deviceTypes: DeviceTypeArray): void; Difference：declareDeviceTypesCompatibility(deviceTypes: DeviceTypeArray): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioSessionBehaviorFlags； API declaration：PAUSE_WHEN_INTERRUPTED = 0x00000004 Difference：PAUSE_WHEN_INTERRUPTED = 0x00000004 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：audio； API declaration：interface SystemRecordControllerConfig Difference：interface SystemRecordControllerConfig | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：SystemRecordControllerConfig； API declaration：sourceType: SourceType; Difference：sourceType: SourceType; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：audio； API declaration：interface AudioDeviceEnhanceManager Difference：interface AudioDeviceEnhanceManager | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDeviceEnhanceManager； API declaration：isEnhancedRoutingSupported(): boolean; Difference：isEnhancedRoutingSupported(): boolean; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDeviceEnhanceManager； API declaration：selectOutputDevice(outputDevice: AudioDeviceDescriptor): Promise<void>; Difference：selectOutputDevice(outputDevice: AudioDeviceDescriptor): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDeviceEnhanceManager； API declaration：selectInputDevice(inputDevice: AudioDeviceDescriptor): Promise<void>; Difference：selectInputDevice(inputDevice: AudioDeviceDescriptor): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDeviceEnhanceManager； API declaration：selectOutputDeviceForAudioRenderer(renderer: AudioRenderer, outputDevice: AudioDeviceDescriptor): Promise<void>; Difference：selectOutputDeviceForAudioRenderer(renderer: AudioRenderer, outputDevice: AudioDeviceDescriptor): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDeviceEnhanceManager； API declaration：selectInputDeviceForAudioCapturer(capturer: AudioCapturer, inputDevice: AudioDeviceDescriptor): Promise<void>; Difference：selectInputDeviceForAudioCapturer(capturer: AudioCapturer, inputDevice: AudioDeviceDescriptor): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：audio； API declaration：interface AudioRecordingManager Difference：interface AudioRecordingManager | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioRecordingManager； API declaration：enableSystemRecordController(show: boolean, config: SystemRecordControllerConfig): Promise<void>; Difference：enableSystemRecordController(show: boolean, config: SystemRecordControllerConfig): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：audio； API declaration：interface AudioDebuggingManager Difference：interface AudioDebuggingManager | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDebuggingManager； API declaration：printAppInfo(fd: number): void; Difference：printAppInfo(fd: number): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDebuggingManager； API declaration：printRendererInfo(renderer: AudioRenderer, fd: number): void; Difference：printRendererInfo(renderer: AudioRenderer, fd: number): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDebuggingManager； API declaration：printCapturerInfo(capturer: AudioCapturer, fd: number): void; Difference：printCapturerInfo(capturer: AudioCapturer, fd: number): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDebuggingManager； API declaration：printLoopbackInfo(loopback: AudioLoopback, fd: number): void; Difference：printLoopbackInfo(loopback: AudioLoopback, fd: number): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDebuggingManager； API declaration：printSessionInfo(session: AudioSessionManager, fd: number): void; Difference：printSessionInfo(session: AudioSessionManager, fd: number): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：audio； API declaration：enum AudioPlaybackCaptureMode Difference：enum AudioPlaybackCaptureMode | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioPlaybackCaptureMode； API declaration：MODE_DEFAULT = 0x0 Difference：MODE_DEFAULT = 0x0 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioPlaybackCaptureMode； API declaration：MODE_MEDIA = 0x1 Difference：MODE_MEDIA = 0x1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioPlaybackCaptureMode； API declaration：MODE_EXCLUDING_SELF = 0x8000 Difference：MODE_EXCLUDING_SELF = 0x8000 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：audio； API declaration：enum PlaybackCaptureStartState Difference：enum PlaybackCaptureStartState | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：PlaybackCaptureStartState； API declaration：STATE_SUCCESS = 0 Difference：STATE_SUCCESS = 0 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：PlaybackCaptureStartState； API declaration：STATE_FAILED = 1 Difference：STATE_FAILED = 1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：PlaybackCaptureStartState； API declaration：STATE_NOT_AUTHORIZED = 2 Difference：STATE_NOT_AUTHORIZED = 2 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioCapturerOptions； API declaration：playbackCaptureMode?: AudioPlaybackCaptureMode; Difference：playbackCaptureMode?: AudioPlaybackCaptureMode; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioCapturer； API declaration：requestPlaybackCaptureStart(callback: Callback<PlaybackCaptureStartState>): void; Difference：requestPlaybackCaptureStart(callback: Callback<PlaybackCaptureStartState>): void; | api/@ohos.multimedia.audio.d.ts |
