---
title: "Sensor Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-sensorservicekit-6101
fileName: js-apidiff-sensorservicekit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Sensor Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: sensor; API declaration: function on(type: SensorId.FUSION_PRESSURE, callback: Callback<FusionPressureResponse>, options?: Options): void; Difference: NA | Class Name: sensor; API declaration: function on(type: SensorId.FUSION_PRESSURE, callback: Callback<FusionPressureResponse>, options?: Options): void; Difference: 401 | api/@ohos.sensor.d.ts |
| Error code added | Class Name: sensor; API declaration: function off(type: SensorId.FUSION_PRESSURE, sensorInfoParam?: SensorInfoParam, callback?: Callback<FusionPressureResponse>): void; Difference: NA | Class Name: sensor; API declaration: function off(type: SensorId.FUSION_PRESSURE, sensorInfoParam?: SensorInfoParam, callback?: Callback<FusionPressureResponse>): void; Difference: 401 | api/@ohos.sensor.d.ts |
| API added | NA | Class Name: Sensor; API declaration: isMockSensor?: boolean; Difference: isMockSensor?: boolean; | api/@ohos.sensor.d.ts |
