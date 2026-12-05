---
title: "AVSession Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-avsessionkit-7002
fileName: js-apidiff-avsessionkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# AVSession Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：AVSession； API declaration：setSupportedPlaySpeeds(speeds: Array<number>): Promise<void>; Difference：setSupportedPlaySpeeds(speeds: Array<number>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSession； API declaration：setSupportedLoopModes(loopModes: Array<LoopMode>): Promise<void>; Difference：setSupportedLoopModes(loopModes: Array<LoopMode>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSession； API declaration：setMediaCenterControlType(type: Array<AVMediaCenterControlType>): Promise<void>; Difference：setMediaCenterControlType(type: Array<AVMediaCenterControlType>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：ExtraKey； API declaration：REQUIRE_ABILITY_LIST = 'requireAbilityList' Difference：REQUIRE_ABILITY_LIST = 'requireAbilityList' | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：ExtraKey； API declaration：SUPPORT_URL_CASTING = 'url-cast' Difference：SUPPORT_URL_CASTING = 'url-cast' | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：DeviceType； API declaration：DEVICE_TYPE_CAR = 4 Difference：DEVICE_TYPE_CAR = 4 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：DeviceType； API declaration：DEVICE_TYPE_PAD = 6 Difference：DEVICE_TYPE_PAD = 6 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：DeviceType； API declaration：DEVICE_TYPE_DEFAULT_CAST_PLUS_STREAM = 7 Difference：DEVICE_TYPE_DEFAULT_CAST_PLUS_STREAM = 7 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：DeviceType； API declaration：DEVICE_TYPE_2IN1 = 8 Difference：DEVICE_TYPE_2IN1 = 8 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：DeviceType； API declaration：DEVICE_TYPE_HIPLAY = 15 Difference：DEVICE_TYPE_HIPLAY = 15 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：getSupportedPlaySpeeds(): Promise<Array<number>>; Difference：getSupportedPlaySpeeds(): Promise<Array<number>>; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：getSupportedLoopModes(): Promise<Array<LoopMode>>; Difference：getSupportedLoopModes(): Promise<Array<LoopMode>>; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：getMediaCenterControlType(): Promise<Array<AVMediaCenterControlType>>; Difference：getMediaCenterControlType(): Promise<Array<AVMediaCenterControlType>>; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：onMediaCenterControlTypeChanged(callback: Callback<Array<AVMediaCenterControlType>>): void; Difference：onMediaCenterControlTypeChanged(callback: Callback<Array<AVMediaCenterControlType>>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：offMediaCenterControlTypeChanged(callback?: Callback<Array<AVMediaCenterControlType>>): void; Difference：offMediaCenterControlTypeChanged(callback?: Callback<Array<AVMediaCenterControlType>>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：onSupportedPlaySpeedsChange(callback: Callback<Array<number>>): void; Difference：onSupportedPlaySpeedsChange(callback: Callback<Array<number>>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：offSupportedPlaySpeedsChange(callback?: Callback<Array<number>>): void; Difference：offSupportedPlaySpeedsChange(callback?: Callback<Array<number>>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：onSupportedLoopModesChange(callback: Callback<Array<LoopMode>>): void; Difference：onSupportedLoopModesChange(callback: Callback<Array<LoopMode>>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：AVSessionController； API declaration：offSupportedLoopModesChange(callback?: Callback<Array<LoopMode>>): void; Difference：offSupportedLoopModesChange(callback?: Callback<Array<LoopMode>>): void; | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name：avSession； API declaration：type AVMediaCenterControlType = 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite'; Difference：type AVMediaCenterControlType = 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite'; | api/@ohos.multimedia.avsession.d.ts |
