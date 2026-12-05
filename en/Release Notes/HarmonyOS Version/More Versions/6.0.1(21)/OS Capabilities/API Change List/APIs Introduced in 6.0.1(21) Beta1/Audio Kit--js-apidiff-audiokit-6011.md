---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-audiokit-6011
fileName: js-apidiff-audiokit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:10"
---
# Audio Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: audio; API declaration: enum AudioLoopbackReverbPreset Difference: enum AudioLoopbackReverbPreset | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackReverbPreset; API declaration: ORIGINAL = 1 Difference: ORIGINAL = 1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackReverbPreset; API declaration: KTV = 2 Difference: KTV = 2 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackReverbPreset; API declaration: THEATER = 3 Difference: THEATER = 3 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackReverbPreset; API declaration: CONCERT = 4 Difference: CONCERT = 4 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: enum AudioLoopbackEqualizerPreset Difference: enum AudioLoopbackEqualizerPreset | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackEqualizerPreset; API declaration: FLAT = 1 Difference: FLAT = 1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackEqualizerPreset; API declaration: FULL = 2 Difference: FULL = 2 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioLoopbackEqualizerPreset; API declaration: BRIGHT = 3 Difference: BRIGHT = 3 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: AudioPrivacyType; API declaration: PRIVACY_TYPE_SHARED = 2 Difference: PRIVACY_TYPE_SHARED = 2 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: enum BluetoothAndNearlinkPreferredRecordCategory Difference: enum BluetoothAndNearlinkPreferredRecordCategory | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: BluetoothAndNearlinkPreferredRecordCategory; API declaration: PREFERRED_NONE = 0 Difference: PREFERRED_NONE = 0 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: BluetoothAndNearlinkPreferredRecordCategory; API declaration: PREFERRED_DEFAULT = 1 Difference: PREFERRED_DEFAULT = 1 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: BluetoothAndNearlinkPreferredRecordCategory; API declaration: PREFERRED_LOW_LATENCY = 2 Difference: PREFERRED_LOW_LATENCY = 2 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: BluetoothAndNearlinkPreferredRecordCategory; API declaration: PREFERRED_HIGH_QUALITY = 3 Difference: PREFERRED_HIGH_QUALITY = 3 | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: audio; API declaration: interface CurrentInputDeviceChangedEvent Difference: interface CurrentInputDeviceChangedEvent | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: CurrentInputDeviceChangedEvent; API declaration: devices: AudioDeviceDescriptors; Difference: devices: AudioDeviceDescriptors; | api/@ohos.multimedia.audio.d.ts |
| API added | NA | Class Name: CurrentInputDeviceChangedEvent; API declaration: changeReason: AudioStreamDeviceChangeReason; Difference: changeReason: AudioStreamDeviceChangeReason; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioStreamManager; API declaration: isIntelligentNoiseReductionEnabledForCurrentDevice(sourceType: SourceType): boolean; Difference: isIntelligentNoiseReductionEnabledForCurrentDevice(sourceType: SourceType): boolean; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: getAvailableDevices(deviceUsage: DeviceUsage): AudioDeviceDescriptors; Difference: getAvailableDevices(deviceUsage: DeviceUsage): AudioDeviceDescriptors; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: on(type: 'availableDeviceChange', deviceUsage: DeviceUsage, callback: Callback<DeviceChangeAction>): void; Difference: on(type: 'availableDeviceChange', deviceUsage: DeviceUsage, callback: Callback<DeviceChangeAction>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: off(type: 'availableDeviceChange', callback?: Callback<DeviceChangeAction>): void; Difference: off(type: 'availableDeviceChange', callback?: Callback<DeviceChangeAction>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: selectMediaInputDevice(inputAudioDevice: AudioDeviceDescriptor): Promise<void>; Difference: selectMediaInputDevice(inputAudioDevice: AudioDeviceDescriptor): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: getSelectedMediaInputDevice(): AudioDeviceDescriptor; Difference: getSelectedMediaInputDevice(): AudioDeviceDescriptor; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: clearSelectedMediaInputDevice(): Promise<void>; Difference: clearSelectedMediaInputDevice(): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: setBluetoothAndNearlinkPreferredRecordCategory(category: BluetoothAndNearlinkPreferredRecordCategory): Promise<void>; Difference: setBluetoothAndNearlinkPreferredRecordCategory(category: BluetoothAndNearlinkPreferredRecordCategory): Promise<void>; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: getBluetoothAndNearlinkPreferredRecordCategory(): BluetoothAndNearlinkPreferredRecordCategory; Difference: getBluetoothAndNearlinkPreferredRecordCategory(): BluetoothAndNearlinkPreferredRecordCategory; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: on(type: 'currentInputDeviceChanged', callback: Callback<CurrentInputDeviceChangedEvent>): void; Difference: on(type: 'currentInputDeviceChanged', callback: Callback<CurrentInputDeviceChangedEvent>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioSessionManager; API declaration: off(type: 'currentInputDeviceChanged', callback?: Callback<CurrentInputDeviceChangedEvent>): void; Difference: off(type: 'currentInputDeviceChanged', callback?: Callback<CurrentInputDeviceChangedEvent>): void; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioLoopback; API declaration: setReverbPreset(preset: AudioLoopbackReverbPreset): boolean; Difference: setReverbPreset(preset: AudioLoopbackReverbPreset): boolean; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioLoopback; API declaration: getReverbPreset(): AudioLoopbackReverbPreset; Difference: getReverbPreset(): AudioLoopbackReverbPreset; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioLoopback; API declaration: setEqualizerPreset(preset: AudioLoopbackEqualizerPreset): boolean; Difference: setEqualizerPreset(preset: AudioLoopbackEqualizerPreset): boolean; | api/@ohos.multimedia.audio.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AudioLoopback; API declaration: getEqualizerPreset(): AudioLoopbackEqualizerPreset; Difference: getEqualizerPreset(): AudioLoopbackEqualizerPreset; | api/@ohos.multimedia.audio.d.ts |
