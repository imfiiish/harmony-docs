---
title: "Audio Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-audiokit-6111
fileName: js-apidiff-audiokit-6111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.1(24) > OS平台能力 > API变更清单 > 6.1.1(24) Beta1引入的API"
updated: "2026-11-30 09:44:17"
---
# Audio Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：AudioSessionStateChangeHint； API声明：AUDIO_SESSION_STATE_CHANGE_HINT_MUTE = 8 差异内容：AUDIO_SESSION_STATE_CHANGE_HINT_MUTE = 8 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioSessionStateChangeHint； API声明：AUDIO_SESSION_STATE_CHANGE_HINT_UNMUTE = 9 差异内容：AUDIO_SESSION_STATE_CHANGE_HINT_UNMUTE = 9 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：audio； API声明：enum AudioSessionBehaviorFlags 差异内容：enum AudioSessionBehaviorFlags | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioSessionBehaviorFlags； API声明：DEFAULT_BEHAVIOR = 0x00000000 差异内容：DEFAULT_BEHAVIOR = 0x00000000 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioSessionBehaviorFlags； API声明：MUTE_WHEN_INTERRUPTED = 0x00000002 差异内容：MUTE_WHEN_INTERRUPTED = 0x00000002 | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioSessionManager； API声明：setAudioSessionBehavior(behavior: number): void; 差异内容：setAudioSessionBehavior(behavior: number): void; | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioRenderer； API声明：setIndependentAudioSessionStrategy(strategy: AudioSessionStrategy, behavior: number): void; 差异内容：setIndependentAudioSessionStrategy(strategy: AudioSessionStrategy, behavior: number): void; | api/@ohos.multimedia.audio.d.ts |
| 新增API | NA | 类名：AudioCapturer； API声明：setIndependentAudioSessionStrategy(strategy: AudioSessionStrategy, behavior: number): void; 差异内容：setIndependentAudioSessionStrategy(strategy: AudioSessionStrategy, behavior: number): void; | api/@ohos.multimedia.audio.d.ts |
