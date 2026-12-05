---
title: "Sensor Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-sensorservicekit-6021
fileName: js-apidiff-sensorservicekit-6021
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.2(22) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:09"
---
# Sensor Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：SensorId； API声明：FUSION_PRESSURE = 283 差异内容：FUSION_PRESSURE = 283 | api/@ohos.sensor.d.ts |
| 新增API | NA | 类名：sensor； API声明：function on(type: SensorId.FUSION_PRESSURE, callback: Callback<FusionPressureResponse>, options?: Options): void; 差异内容：function on(type: SensorId.FUSION_PRESSURE, callback: Callback<FusionPressureResponse>, options?: Options): void; | api/@ohos.sensor.d.ts |
| 新增API | NA | 类名：sensor； API声明：function off(type: SensorId.FUSION_PRESSURE, sensorInfoParam?: SensorInfoParam, callback?: Callback<FusionPressureResponse>): void; 差异内容：function off(type: SensorId.FUSION_PRESSURE, sensorInfoParam?: SensorInfoParam, callback?: Callback<FusionPressureResponse>): void; | api/@ohos.sensor.d.ts |
| 新增API | NA | 类名：sensor； API声明：interface FusionPressureResponse 差异内容：interface FusionPressureResponse | api/@ohos.sensor.d.ts |
| 新增API | NA | 类名：FusionPressureResponse； API声明：fusionPressure: number; 差异内容：fusionPressure: number; | api/@ohos.sensor.d.ts |
