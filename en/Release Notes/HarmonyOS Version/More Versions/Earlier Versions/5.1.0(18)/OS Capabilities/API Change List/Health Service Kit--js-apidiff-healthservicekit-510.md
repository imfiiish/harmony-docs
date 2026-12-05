---
title: "Health Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-healthservicekit-510
fileName: js-apidiff-healthservicekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Health Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: healthStore; API declaration: function syncAll(): Promise<void>; Difference: function syncAll(): Promise<void>; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthStore; API declaration: function on(type: 'serviceDie', callback: Callback<void>): void; Difference: function on(type: 'serviceDie', callback: Callback<void>): void; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthStore; API declaration: function off(type: 'serviceDie', callback?: Callback<void>): void; Difference: function off(type: 'serviceDie', callback?: Callback<void>): void; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthDataTypes; API declaration: const HEART_RATE_VARIABILITY: healthStore.DataType; Difference: const HEART_RATE_VARIABILITY: healthStore.DataType; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthDataTypes; API declaration: const EMOTION: healthStore.DataType; Difference: const EMOTION: healthStore.DataType; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: type HeartRateVariability = { /** * heart rate variability, value must be (0, 200]. * * @type { number } * @syscap SystemCapability.Health.HealthStore * @since 5.1.0(18) */ heartRateVariabilityRMSSD: number; }; Difference: type HeartRateVariability = { /** * heart rate variability, value must be (0, 200]. * * @type { number } * @syscap SystemCapability.Health.HealthStore * @since 5.1.0(18) */ heartRateVariabilityRMSSD: number; }; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthFields; API declaration: type Emotion = { /** * current emotional state, value must be [0, 100). * * @type { number } * @syscap SystemCapability.Health.HealthStore * @since 5.1.0(18) */ emotionStatus: number; }; Difference: type Emotion = { /** * current emotional state, value must be [0, 100). * * @type { number } * @syscap SystemCapability.Health.HealthStore * @since 5.1.0(18) */ emotionStatus: number; }; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthModels; API declaration: type HeartRateVariability = healthStore.SamplePoint<healthFields.HeartRateVariability>; Difference: type HeartRateVariability = healthStore.SamplePoint<healthFields.HeartRateVariability>; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthModels; API declaration: type Emotion = healthStore.SamplePoint<healthFields.Emotion>; Difference: type Emotion = healthStore.SamplePoint<healthFields.Emotion>; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: samplePointHelper; API declaration: namespace heartRateVariability Difference: namespace heartRateVariability | api/@hms.health.store.d.ts |
| API added | NA | Class Name: heartRateVariability; API declaration: const DATA_TYPE: healthStore.DataType; Difference: const DATA_TYPE: healthStore.DataType; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: heartRateVariability; API declaration: type Model = healthModels.HeartRateVariability; Difference: type Model = healthModels.HeartRateVariability; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: heartRateVariability; API declaration: type Fields = healthFields.HeartRateVariability; Difference: type Fields = healthFields.HeartRateVariability; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: samplePointHelper; API declaration: namespace emotion Difference: namespace emotion | api/@hms.health.store.d.ts |
| API added | NA | Class Name: emotion; API declaration: const DATA_TYPE: healthStore.DataType; Difference: const DATA_TYPE: healthStore.DataType; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: emotion; API declaration: type Model = healthModels.Emotion; Difference: type Model = healthModels.Emotion; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: emotion; API declaration: type Fields = healthFields.Emotion; Difference: type Fields = healthFields.Emotion; | api/@hms.health.store.d.ts |
| API added | NA | Class Name: healthService; API declaration: interface SampleEvent Difference: interface SampleEvent | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleEvent; API declaration: eventId: number; Difference: eventId: number; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleEvent; API declaration: eventLevel: number; Difference: eventLevel: number; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleEvent; API declaration: eventData: string; Difference: eventData: string; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleEvent; API declaration: srcPkgName?: string; Difference: srcPkgName?: string; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleEvent; API declaration: destPkgName?: string; Difference: destPkgName?: string; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: healthService; API declaration: interface SampleReal Difference: interface SampleReal | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleReal; API declaration: dataType: healthStore.DataType; Difference: dataType: healthStore.DataType; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleReal; API declaration: time: number; Difference: time: number; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleReal; API declaration: fields: Pick<K, keyof K>; Difference: fields: Pick<K, keyof K>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: SampleReal; API declaration: deviceUniqueId?: string; Difference: deviceUniqueId?: string; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: type ConfigType = number \| string \| boolean; Difference: type ConfigType = number \| string \| boolean; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: interface WorkoutConfig Difference: interface WorkoutConfig | api/@hms.health.service.d.ts |
| API added | NA | Class Name: WorkoutConfig; API declaration: linkageType: LinkageType; Difference: linkageType: LinkageType; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: WorkoutConfig; API declaration: sportType: number; Difference: sportType: number; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: WorkoutConfig; API declaration: activityGoals?: Goal[]; Difference: activityGoals?: Goal[]; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: WorkoutConfig; API declaration: extensionConfig?: Record<string, ConfigType>; Difference: extensionConfig?: Record<string, ConfigType>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: interface Goal Difference: interface Goal | api/@hms.health.service.d.ts |
| API added | NA | Class Name: Goal; API declaration: type: number; Difference: type: number; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: Goal; API declaration: value: number; Difference: value: number; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function config(workoutConfig: WorkoutConfig): Promise<void>; Difference: function config(workoutConfig: WorkoutConfig): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function start(): Promise<StartResult>; Difference: function start(): Promise<StartResult>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function pause(): Promise<void>; Difference: function pause(): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function resume(): Promise<void>; Difference: function resume(): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function stop(): Promise<void>; Difference: function stop(): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function onData(dataType: undefined, listener: Callback<SampleReal[]>): Promise<void>; Difference: function onData(dataType: undefined, listener: Callback<SampleReal[]>): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function onData(dataType: healthStore.DataType, listener: Callback<SampleReal[]>): Promise<void>; Difference: function onData(dataType: healthStore.DataType, listener: Callback<SampleReal[]>): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function offData(dataType: undefined, listener: Callback<SampleReal[]>): Promise<void>; Difference: function offData(dataType: undefined, listener: Callback<SampleReal[]>): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function offData(dataType: healthStore.DataType, listener: Callback<SampleReal[]>): Promise<void>; Difference: function offData(dataType: healthStore.DataType, listener: Callback<SampleReal[]>): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function sendData(sampleReal: SampleReal[]): Promise<void>; Difference: function sendData(sampleReal: SampleReal[]): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function onEvent(event: " ", listener: Callback<SampleEvent>): Promise<void>; Difference: function onEvent(event: " ", listener: Callback<SampleEvent>): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function offEvent(event: " ", listener: Callback<SampleEvent>): Promise<void>; Difference: function offEvent(event: " ", listener: Callback<SampleEvent>): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: function sendEvent(event: SampleEvent): Promise<void>; Difference: function sendEvent(event: SampleEvent): Promise<void>; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: enum StartCode Difference: enum StartCode | api/@hms.health.service.d.ts |
| API added | NA | Class Name: StartCode; API declaration: SUCCESS = 0 Difference: SUCCESS = 0 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: StartCode; API declaration: WORKOUT_WORKING = 1 Difference: WORKOUT_WORKING = 1 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: StartCode; API declaration: NO_SUPPORTED_DEVICE = 2 Difference: NO_SUPPORTED_DEVICE = 2 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: StartCode; API declaration: DEVICE_BUSY = 3 Difference: DEVICE_BUSY = 3 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: interface StartResult Difference: interface StartResult | api/@hms.health.service.d.ts |
| API added | NA | Class Name: StartResult; API declaration: startCode: StartCode; Difference: startCode: StartCode; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: StartResult; API declaration: deviceState: DeviceState[]; Difference: deviceState: DeviceState[]; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: interface DeviceState Difference: interface DeviceState | api/@hms.health.service.d.ts |
| API added | NA | Class Name: DeviceState; API declaration: deviceId: string; Difference: deviceId: string; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: DeviceState; API declaration: deviceName?: string; Difference: deviceName?: string; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: DeviceState; API declaration: state: number; Difference: state: number; | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: enum LinkageType Difference: enum LinkageType | api/@hms.health.service.d.ts |
| API added | NA | Class Name: LinkageType; API declaration: COURSE_LINK = 0 Difference: COURSE_LINK = 0 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: LinkageType; API declaration: ACTIVITY_LINK = 1 Difference: ACTIVITY_LINK = 1 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: workout; API declaration: enum TargetType Difference: enum TargetType | api/@hms.health.service.d.ts |
| API added | NA | Class Name: TargetType; API declaration: NONE = 0 Difference: NONE = 0 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: TargetType; API declaration: DISTANCE = 1 Difference: DISTANCE = 1 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: TargetType; API declaration: CALORIE = 2 Difference: CALORIE = 2 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: TargetType; API declaration: TIME = 3 Difference: TIME = 3 | api/@hms.health.service.d.ts |
| API added | NA | Class Name: TargetType; API declaration: SKIPPING_TIMES = 4 Difference: SKIPPING_TIMES = 4 | api/@hms.health.service.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AuthorizationRequest; API declaration: scopes?: string[]; Difference: scopes?: string[]; | api/@hms.health.store.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AuthorizationResponse; API declaration: scopes?: string[]; Difference: scopes?: string[]; | api/@hms.health.store.d.ts |
