---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-audiokit-7001
fileName: js-apidiff-audiokit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Audio Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Property changed | Class Name：AudioStreamInfo； API declaration：samplingRate: AudioSamplingRate; Difference：AudioSamplingRate | Class Name：AudioStreamInfo； API declaration：samplingRate: AudioSamplingRate \| number; Difference：AudioSamplingRate,number | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioSamplingRate； API declaration：SAMPLE_RATE_384000 = 384000 Difference：SAMPLE_RATE_384000 = 384000 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioStreamManager； API declaration：isFastPlaybackSupported(streamInfo: AudioStreamInfo, usage: StreamUsage): boolean; Difference：isFastPlaybackSupported(streamInfo: AudioStreamInfo, usage: StreamUsage): boolean; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioStreamManager； API declaration：isOffloadPlaybackSupported(streamInfo: AudioStreamInfo, usage: StreamUsage): boolean; Difference：isOffloadPlaybackSupported(streamInfo: AudioStreamInfo, usage: StreamUsage): boolean; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioStreamManager； API declaration：isDirectPlaybackSupported(streamInfo: AudioStreamInfo, usage: StreamUsage): boolean; Difference：isDirectPlaybackSupported(streamInfo: AudioStreamInfo, usage: StreamUsage): boolean; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioStreamManager； API declaration：isFastRecordingSupported(streamInfo: AudioStreamInfo, source: SourceType): boolean; Difference：isFastRecordingSupported(streamInfo: AudioStreamInfo, source: SourceType): boolean; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioStreamManager； API declaration：isMultichannelPlaybackSupported(streamInfo: AudioStreamInfo, usage: StreamUsage): boolean; Difference：isMultichannelPlaybackSupported(streamInfo: AudioStreamInfo, usage: StreamUsage): boolean; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：CurrentOutputDeviceChangedEvent； API declaration：preDevices?: AudioDeviceDescriptors; Difference：preDevices?: AudioDeviceDescriptors; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioSessionManager； API declaration：setMediaOutputDevice(deviceType: DeviceType): Promise<void>; Difference：setMediaOutputDevice(deviceType: DeviceType): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioStreamDeviceChangeInfo； API declaration：preDevices?: AudioDeviceDescriptors; Difference：preDevices?: AudioDeviceDescriptors; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：audio； API declaration：interface AudioDevicePair Difference：interface AudioDevicePair | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDevicePair； API declaration：inputDevice: AudioDeviceDescriptor; Difference：inputDevice: AudioDeviceDescriptor; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioDevicePair； API declaration：outputDevice: AudioDeviceDescriptor; Difference：outputDevice: AudioDeviceDescriptor; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioLoopback； API declaration：getVolume(): number; Difference：getVolume(): number; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioLoopback； API declaration：getSupportedDevicePairs(): Array<AudioDevicePair>; Difference：getSupportedDevicePairs(): Array<AudioDevicePair>; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name：AudioLoopback； API declaration：getPreferredDevicePair(): AudioDevicePair \| null; Difference：getPreferredDevicePair(): AudioDevicePair \| null; | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioManager； API declaration：getSessionManager(): AudioSessionManager; Difference：NA | Class Name：AudioManager； API declaration：getSessionManager(): AudioSessionManager; Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：audio； API declaration：enum AudioConcurrencyMode Difference：NA | Class Name：audio； API declaration：enum AudioConcurrencyMode Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioConcurrencyMode； API declaration：CONCURRENCY_DEFAULT = 0 Difference：NA | Class Name：AudioConcurrencyMode； API declaration：CONCURRENCY_DEFAULT = 0 Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioConcurrencyMode； API declaration：CONCURRENCY_MIX_WITH_OTHERS = 1 Difference：NA | Class Name：AudioConcurrencyMode； API declaration：CONCURRENCY_MIX_WITH_OTHERS = 1 Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioConcurrencyMode； API declaration：CONCURRENCY_DUCK_OTHERS = 2 Difference：NA | Class Name：AudioConcurrencyMode； API declaration：CONCURRENCY_DUCK_OTHERS = 2 Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioConcurrencyMode； API declaration：CONCURRENCY_PAUSE_OTHERS = 3 Difference：NA | Class Name：AudioConcurrencyMode； API declaration：CONCURRENCY_PAUSE_OTHERS = 3 Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：audio； API declaration：interface AudioSessionStrategy Difference：NA | Class Name：audio； API declaration：interface AudioSessionStrategy Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioSessionStrategy； API declaration：concurrencyMode: AudioConcurrencyMode; Difference：NA | Class Name：AudioSessionStrategy； API declaration：concurrencyMode: AudioConcurrencyMode; Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：audio； API declaration：interface AudioSessionManager Difference：NA | Class Name：audio； API declaration：interface AudioSessionManager Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioSessionManager； API declaration：activateAudioSession(strategy: AudioSessionStrategy): Promise<void>; Difference：NA | Class Name：AudioSessionManager； API declaration：activateAudioSession(strategy: AudioSessionStrategy): Promise<void>; Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioSessionManager； API declaration：deactivateAudioSession(): Promise<void>; Difference：NA | Class Name：AudioSessionManager； API declaration：deactivateAudioSession(): Promise<void>; Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioSessionManager； API declaration：isAudioSessionActivated(): boolean; Difference：NA | Class Name：AudioSessionManager； API declaration：isAudioSessionActivated(): boolean; Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioSessionManager； API declaration：on(type: 'audioSessionDeactivated', callback: Callback<AudioSessionDeactivatedEvent>): void; Difference：NA | Class Name：AudioSessionManager； API declaration：on(type: 'audioSessionDeactivated', callback: Callback<AudioSessionDeactivatedEvent>): void; Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name：AudioSessionManager； API declaration：off(type: 'audioSessionDeactivated', callback?: Callback<AudioSessionDeactivatedEvent>): void; Difference：NA | Class Name：AudioSessionManager； API declaration：off(type: 'audioSessionDeactivated', callback?: Callback<AudioSessionDeactivatedEvent>): void; Difference：atomicservice | api/@ohos.multimedia.audio.d.ts |
