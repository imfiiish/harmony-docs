---
title: "Sensor Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-sensorservicekit-6021
fileName: js-apidiff-sensorservicekit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Sensor Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: SensorId; API declaration: FUSION_PRESSURE = 283 Difference: FUSION_PRESSURE = 283 | api/@ohos.sensor.d.ts |
| API added | NA | Class Name: sensor; API declaration: function on(type: SensorId.FUSION_PRESSURE, callback: Callback<FusionPressureResponse>, options?: Options): void; Difference: function on(type: SensorId.FUSION_PRESSURE, callback: Callback<FusionPressureResponse>, options?: Options): void; | api/@ohos.sensor.d.ts |
| API added | NA | Class Name: sensor; API declaration: function off(type: SensorId.FUSION_PRESSURE, sensorInfoParam?: SensorInfoParam, callback?: Callback<FusionPressureResponse>): void; Difference: function off(type: SensorId.FUSION_PRESSURE, sensorInfoParam?: SensorInfoParam, callback?: Callback<FusionPressureResponse>): void; | api/@ohos.sensor.d.ts |
| API added | NA | Class Name: sensor; API declaration: interface FusionPressureResponse Difference: interface FusionPressureResponse | api/@ohos.sensor.d.ts |
| API added | NA | Class Name: FusionPressureResponse; API declaration: fusionPressure: number; Difference: fusionPressure: number; | api/@ohos.sensor.d.ts |
