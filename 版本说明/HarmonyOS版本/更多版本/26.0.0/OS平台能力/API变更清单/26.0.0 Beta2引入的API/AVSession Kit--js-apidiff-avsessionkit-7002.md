---
title: "AVSession Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-avsessionkit-7002
fileName: js-apidiff-avsessionkit-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:19"
---
# AVSession Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：AVSession； API声明：setSupportedPlaySpeeds(speeds: Array<number>): Promise<void>; 差异内容：setSupportedPlaySpeeds(speeds: Array<number>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSession； API声明：setSupportedLoopModes(loopModes: Array<LoopMode>): Promise<void>; 差异内容：setSupportedLoopModes(loopModes: Array<LoopMode>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSession； API声明：setMediaCenterControlType(type: Array<AVMediaCenterControlType>): Promise<void>; 差异内容：setMediaCenterControlType(type: Array<AVMediaCenterControlType>): Promise<void>; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：ExtraKey； API声明：REQUIRE_ABILITY_LIST = 'requireAbilityList' 差异内容：REQUIRE_ABILITY_LIST = 'requireAbilityList' | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：ExtraKey； API声明：SUPPORT_URL_CASTING = 'url-cast' 差异内容：SUPPORT_URL_CASTING = 'url-cast' | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：DeviceType； API声明：DEVICE_TYPE_CAR = 4 差异内容：DEVICE_TYPE_CAR = 4 | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：DeviceType； API声明：DEVICE_TYPE_PAD = 6 差异内容：DEVICE_TYPE_PAD = 6 | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：DeviceType； API声明：DEVICE_TYPE_DEFAULT_CAST_PLUS_STREAM = 7 差异内容：DEVICE_TYPE_DEFAULT_CAST_PLUS_STREAM = 7 | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：DeviceType； API声明：DEVICE_TYPE_2IN1 = 8 差异内容：DEVICE_TYPE_2IN1 = 8 | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：DeviceType； API声明：DEVICE_TYPE_HIPLAY = 15 差异内容：DEVICE_TYPE_HIPLAY = 15 | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：getSupportedPlaySpeeds(): Promise<Array<number>>; 差异内容：getSupportedPlaySpeeds(): Promise<Array<number>>; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：getSupportedLoopModes(): Promise<Array<LoopMode>>; 差异内容：getSupportedLoopModes(): Promise<Array<LoopMode>>; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：getMediaCenterControlType(): Promise<Array<AVMediaCenterControlType>>; 差异内容：getMediaCenterControlType(): Promise<Array<AVMediaCenterControlType>>; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：onMediaCenterControlTypeChanged(callback: Callback<Array<AVMediaCenterControlType>>): void; 差异内容：onMediaCenterControlTypeChanged(callback: Callback<Array<AVMediaCenterControlType>>): void; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：offMediaCenterControlTypeChanged(callback?: Callback<Array<AVMediaCenterControlType>>): void; 差异内容：offMediaCenterControlTypeChanged(callback?: Callback<Array<AVMediaCenterControlType>>): void; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：onSupportedPlaySpeedsChange(callback: Callback<Array<number>>): void; 差异内容：onSupportedPlaySpeedsChange(callback: Callback<Array<number>>): void; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：offSupportedPlaySpeedsChange(callback?: Callback<Array<number>>): void; 差异内容：offSupportedPlaySpeedsChange(callback?: Callback<Array<number>>): void; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：onSupportedLoopModesChange(callback: Callback<Array<LoopMode>>): void; 差异内容：onSupportedLoopModesChange(callback: Callback<Array<LoopMode>>): void; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：AVSessionController； API声明：offSupportedLoopModesChange(callback?: Callback<Array<LoopMode>>): void; 差异内容：offSupportedLoopModesChange(callback?: Callback<Array<LoopMode>>): void; | api/@ohos.multimedia.avsession.d.ts |
| 新增API | NA | 类名：avSession； API声明：type AVMediaCenterControlType = 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite'; 差异内容：type AVMediaCenterControlType = 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite'; | api/@ohos.multimedia.avsession.d.ts |
