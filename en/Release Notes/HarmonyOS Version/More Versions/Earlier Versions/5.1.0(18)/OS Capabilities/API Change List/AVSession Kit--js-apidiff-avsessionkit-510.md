---
title: "AVSession Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-avsessionkit-510
fileName: js-apidiff-avsessionkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:11"
---
# AVSession Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Custom type changed | Class Name: avSession; API declaration: type AVControlCommandType = 'play' \| 'pause' \| 'stop' \| 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'seek' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite' \| 'playFromAssetId' \| 'answer' \| 'hangUp' \| 'toggleCallMute'; Difference: 'play' \| 'pause' \| 'stop' \| 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'seek' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite' \| 'playFromAssetId' \| 'answer' \| 'hangUp' \| 'toggleCallMute' | Class Name: avSession; API declaration: type AVControlCommandType = 'play' \| 'pause' \| 'stop' \| 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'seek' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite' \| 'playFromAssetId' \| 'answer' \| 'hangUp' \| 'toggleCallMute' \| 'setTargetLoopMode'; Difference: 'play' \| 'pause' \| 'stop' \| 'playNext' \| 'playPrevious' \| 'fastForward' \| 'rewind' \| 'seek' \| 'setSpeed' \| 'setLoopMode' \| 'toggleFavorite' \| 'playFromAssetId' \| 'answer' \| 'hangUp' \| 'toggleCallMute' \| 'setTargetLoopMode' | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: type ExtraInfo = { [key: string]: Object; }; Difference: type ExtraInfo = { [key: string]: Object; }; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSession; API declaration: on(type: 'setTargetLoopMode', callback: Callback<LoopMode>): void; Difference: on(type: 'setTargetLoopMode', callback: Callback<LoopMode>): void; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSession; API declaration: off(type: 'setTargetLoopMode', callback?: Callback<LoopMode>): void; Difference: off(type: 'setTargetLoopMode', callback?: Callback<LoopMode>): void; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVSessionController; API declaration: getExtrasWithEvent(extraEvent: string): Promise<ExtraInfo>; Difference: getExtrasWithEvent(extraEvent: string): Promise<ExtraInfo>; | api/@ohos.multimedia.avsession.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AVMetadata; API declaration: readonly bundleIcon?: image.PixelMap; Difference: readonly bundleIcon?: image.PixelMap; | api/@ohos.multimedia.avsession.d.ts |
