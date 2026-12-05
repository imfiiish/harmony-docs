---
title: "Sensor Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-sensorservicekit-6101
fileName: js-apidiff-sensorservicekit-6101
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.0(23) > OS平台能力 > API变更清单 > 6.1.0(23) Beta1引入的变更"
updated: "2026-11-30 09:44:22"
---
# Sensor Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：sensor； API声明：function on(type: SensorId.FUSION_PRESSURE, callback: Callback<FusionPressureResponse>, options?: Options): void; 差异内容：NA | 类名：sensor； API声明：function on(type: SensorId.FUSION_PRESSURE, callback: Callback<FusionPressureResponse>, options?: Options): void; 差异内容：401 | api/@ohos.sensor.d.ts |
| 新增错误码 | 类名：sensor； API声明：function off(type: SensorId.FUSION_PRESSURE, sensorInfoParam?: SensorInfoParam, callback?: Callback<FusionPressureResponse>): void; 差异内容：NA | 类名：sensor； API声明：function off(type: SensorId.FUSION_PRESSURE, sensorInfoParam?: SensorInfoParam, callback?: Callback<FusionPressureResponse>): void; 差异内容：401 | api/@ohos.sensor.d.ts |
| 新增API | NA | 类名：Sensor； API声明：isMockSensor?: boolean; 差异内容：isMockSensor?: boolean; | api/@ohos.sensor.d.ts |
