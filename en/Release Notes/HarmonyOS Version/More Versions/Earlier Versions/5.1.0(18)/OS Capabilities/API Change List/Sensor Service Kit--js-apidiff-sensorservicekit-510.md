---
title: "Sensor Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-sensorservicekit-510
fileName: js-apidiff-sensorservicekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Sensor Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Custom type changed | Class Name: vibrator; API declaration: type VibrateEffect = VibrateTime \| VibratePreset \| VibrateFromFile; Difference: VibrateTime \| VibratePreset \| VibrateFromFile | Class Name: vibrator; API declaration: type VibrateEffect = VibrateTime \| VibratePreset \| VibrateFromFile \| VibrateFromPattern; Difference: VibrateTime \| VibratePreset \| VibrateFromFile \| VibrateFromPattern | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: HapticFeedback; API declaration: EFFECT_NOTICE_SUCCESS = 'haptic.notice.success' Difference: EFFECT_NOTICE_SUCCESS = 'haptic.notice.success' | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: HapticFeedback; API declaration: EFFECT_NOTICE_FAILURE = 'haptic.notice.fail' Difference: EFFECT_NOTICE_FAILURE = 'haptic.notice.fail' | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: HapticFeedback; API declaration: EFFECT_NOTICE_WARNING = 'haptic.notice.warning' Difference: EFFECT_NOTICE_WARNING = 'haptic.notice.warning' | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: vibrator; API declaration: enum VibratorEventType Difference: enum VibratorEventType | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEventType; API declaration: CONTINUOUS = 0 Difference: CONTINUOUS = 0 | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEventType; API declaration: TRANSIENT = 1 Difference: TRANSIENT = 1 | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: vibrator; API declaration: interface VibratorCurvePoint Difference: interface VibratorCurvePoint | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorCurvePoint; API declaration: time: number; Difference: time: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorCurvePoint; API declaration: intensity?: number; Difference: intensity?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorCurvePoint; API declaration: frequency?: number; Difference: frequency?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: vibrator; API declaration: interface VibratorEvent Difference: interface VibratorEvent | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEvent; API declaration: eventType: VibratorEventType; Difference: eventType: VibratorEventType; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEvent; API declaration: time: number; Difference: time: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEvent; API declaration: duration?: number; Difference: duration?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEvent; API declaration: intensity?: number; Difference: intensity?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEvent; API declaration: frequency?: number; Difference: frequency?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEvent; API declaration: index?: number; Difference: index?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorEvent; API declaration: points?: Array<VibratorCurvePoint>; Difference: points?: Array<VibratorCurvePoint>; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: vibrator; API declaration: interface VibratorPattern Difference: interface VibratorPattern | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorPattern; API declaration: time: number; Difference: time: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorPattern; API declaration: events: Array<VibratorEvent>; Difference: events: Array<VibratorEvent>; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: vibrator; API declaration: interface ContinuousParam Difference: interface ContinuousParam | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: ContinuousParam; API declaration: intensity?: number; Difference: intensity?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: ContinuousParam; API declaration: frequency?: number; Difference: frequency?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: ContinuousParam; API declaration: points?: VibratorCurvePoint[]; Difference: points?: VibratorCurvePoint[]; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: ContinuousParam; API declaration: index?: number; Difference: index?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: vibrator; API declaration: interface TransientParam Difference: interface TransientParam | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: TransientParam; API declaration: intensity?: number; Difference: intensity?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: TransientParam; API declaration: frequency?: number; Difference: frequency?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: TransientParam; API declaration: index?: number; Difference: index?: number; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: vibrator; API declaration: class VibratorPatternBuilder Difference: class VibratorPatternBuilder | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorPatternBuilder; API declaration: addContinuousEvent(time: number, duration: number, options?: ContinuousParam): VibratorPatternBuilder; Difference: addContinuousEvent(time: number, duration: number, options?: ContinuousParam): VibratorPatternBuilder; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorPatternBuilder; API declaration: addTransientEvent(time: number, options?: TransientParam): VibratorPatternBuilder; Difference: addTransientEvent(time: number, options?: TransientParam): VibratorPatternBuilder; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibratorPatternBuilder; API declaration: build(): VibratorPattern; Difference: build(): VibratorPattern; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: vibrator; API declaration: interface VibrateFromPattern Difference: interface VibrateFromPattern | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibrateFromPattern; API declaration: type: 'pattern'; Difference: type: 'pattern'; | api/@ohos.vibrator.d.ts |
| API added | NA | Class Name: VibrateFromPattern; API declaration: pattern: VibratorPattern; Difference: pattern: VibratorPattern; | api/@ohos.vibrator.d.ts |
