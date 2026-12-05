---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-audiokit-6101
fileName: js-apidiff-audiokit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:11"
---
# Audio Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace systemSoundManager Difference: declare namespace systemSoundManager | api/@ohos.multimedia.systemSoundManager.d.ts |
| API added | NA | Class Name: systemSoundManager; API declaration: enum SystemSoundType Difference: enum SystemSoundType | api/@ohos.multimedia.systemSoundManager.d.ts |
| API added | NA | Class Name: SystemSoundType; API declaration: PHOTO_SHUTTER = 0 Difference: PHOTO_SHUTTER = 0 | api/@ohos.multimedia.systemSoundManager.d.ts |
| API added | NA | Class Name: SystemSoundType; API declaration: VIDEO_RECORDING_BEGIN = 1 Difference: VIDEO_RECORDING_BEGIN = 1 | api/@ohos.multimedia.systemSoundManager.d.ts |
| API added | NA | Class Name: SystemSoundType; API declaration: VIDEO_RECORDING_END = 2 Difference: VIDEO_RECORDING_END = 2 | api/@ohos.multimedia.systemSoundManager.d.ts |
| API added | NA | Class Name: systemSoundManager; API declaration: function createSystemSoundPlayer(): Promise<SystemSoundPlayer \| null>; Difference: function createSystemSoundPlayer(): Promise<SystemSoundPlayer \| null>; | api/@ohos.multimedia.systemSoundManager.d.ts |
| API added | NA | Class Name: systemSoundManager; API declaration: type SystemSoundPlayer = _SystemSoundPlayer; Difference: type SystemSoundPlayer = _SystemSoundPlayer; | api/@ohos.multimedia.systemSoundManager.d.ts |
| API added | NA | Class Name: global; API declaration: export interface SystemSoundPlayer Difference: export interface SystemSoundPlayer | api/multimedia/SystemSoundPlayer.d.ts |
| API added | NA | Class Name: SystemSoundPlayer; API declaration: load(soundType: systemSoundManager.SystemSoundType): Promise<void>; Difference: load(soundType: systemSoundManager.SystemSoundType): Promise<void>; | api/multimedia/SystemSoundPlayer.d.ts |
| API added | NA | Class Name: SystemSoundPlayer; API declaration: play(soundType: systemSoundManager.SystemSoundType): Promise<void>; Difference: play(soundType: systemSoundManager.SystemSoundType): Promise<void>; | api/multimedia/SystemSoundPlayer.d.ts |
| API added | NA | Class Name: SystemSoundPlayer; API declaration: unload(soundType: systemSoundManager.SystemSoundType): Promise<void>; Difference: unload(soundType: systemSoundManager.SystemSoundType): Promise<void>; | api/multimedia/SystemSoundPlayer.d.ts |
| API added | NA | Class Name: SystemSoundPlayer; API declaration: release(): Promise<void>; Difference: release(): Promise<void>; | api/multimedia/SystemSoundPlayer.d.ts |
| API added | NA | Class Name: AudioSessionStateChangeHint; API declaration: AUDIO_SESSION_STATE_CHANGE_HINT_MUTE_SUGGESTION = 6 Difference: AUDIO_SESSION_STATE_CHANGE_HINT_MUTE_SUGGESTION = 6 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioSessionStateChangeHint; API declaration: AUDIO_SESSION_STATE_CHANGE_HINT_UNMUTE_SUGGESTION = 7 Difference: AUDIO_SESSION_STATE_CHANGE_HINT_UNMUTE_SUGGESTION = 7 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioSessionManager; API declaration: enableMuteSuggestionWhenMixWithOthers(enable: boolean): void; Difference: enableMuteSuggestionWhenMixWithOthers(enable: boolean): void; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioSessionManager; API declaration: isOtherMediaPlaying(): boolean; Difference: isOtherMediaPlaying(): boolean; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: StreamVolumeEvent; API declaration: previousVolume?: number; Difference: previousVolume?: number; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: enum AudioLatencyType Difference: enum AudioLatencyType | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLatencyType; API declaration: LATENCY_TYPE_ALL = 0 Difference: LATENCY_TYPE_ALL = 0 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLatencyType; API declaration: LATENCY_TYPE_SOFTWARE = 1 Difference: LATENCY_TYPE_SOFTWARE = 1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLatencyType; API declaration: LATENCY_TYPE_HARDWARE = 2 Difference: LATENCY_TYPE_HARDWARE = 2 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioRenderer; API declaration: getLatency(type: AudioLatencyType): number; Difference: getLatency(type: AudioLatencyType): number; | api/@ohos.multimedia.audio.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.multimedia.systemSoundManager.d.ts Difference: AudioKit | api/@ohos.multimedia.systemSoundManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\multimedia\SystemSoundPlayer.d.ts Difference: AudioKit | api/multimedia/SystemSoundPlayer.d.ts |
| API updated to support for atomic services | Class Name: audio; API declaration: function getAudioManager(): AudioManager; Difference: NA | Class Name: audio; API declaration: function getAudioManager(): AudioManager; Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: audio; API declaration: interface AudioManager Difference: NA | Class Name: audio; API declaration: interface AudioManager Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: AudioManager; API declaration: getVolumeManager(): AudioVolumeManager; Difference: NA | Class Name: AudioManager; API declaration: getVolumeManager(): AudioVolumeManager; Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: audio; API declaration: interface AudioVolumeManager Difference: NA | Class Name: audio; API declaration: interface AudioVolumeManager Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: AudioVolumeManager; API declaration: getVolumeGroupManagerSync(groupId: number): AudioVolumeGroupManager; Difference: NA | Class Name: AudioVolumeManager; API declaration: getVolumeGroupManagerSync(groupId: number): AudioVolumeGroupManager; Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: AudioVolumeManager; API declaration: getAppVolumePercentage(): Promise<number>; Difference: NA | Class Name: AudioVolumeManager; API declaration: getAppVolumePercentage(): Promise<number>; Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: AudioVolumeManager; API declaration: setAppVolumePercentage(volume: number): Promise<void>; Difference: NA | Class Name: AudioVolumeManager; API declaration: setAppVolumePercentage(volume: number): Promise<void>; Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: AudioVolumeManager; API declaration: getVolumeByStream(streamUsage: StreamUsage): number; Difference: NA | Class Name: AudioVolumeManager; API declaration: getVolumeByStream(streamUsage: StreamUsage): number; Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: AudioVolumeManager; API declaration: getMinVolumeByStream(streamUsage: StreamUsage): number; Difference: NA | Class Name: AudioVolumeManager; API declaration: getMinVolumeByStream(streamUsage: StreamUsage): number; Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
| API updated to support for atomic services | Class Name: AudioVolumeManager; API declaration: getMaxVolumeByStream(streamUsage: StreamUsage): number; Difference: NA | Class Name: AudioVolumeManager; API declaration: getMaxVolumeByStream(streamUsage: StreamUsage): number; Difference: atomicservice | api/@ohos.multimedia.audio.d.ts |
