---
title: "Game Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-gameservicekit-b105
fileName: js-apidiff-gameservicekit-b105
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.1(13) > OS平台能力 > API变更清单 > HarmonyOS 5.0.1(13) Beta3引入的API"
updated: "2026-11-30 09:44:37"
---
# Game Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：gamePerformance； API声明：function on(type: 'deviceStateChanged', callback: Callback<DeviceInfo>, scope: Array<DeviceInfoType>): void; 差异内容：function on(type: 'deviceStateChanged', callback: Callback<DeviceInfo>, scope: Array<DeviceInfoType>): void; | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：gamePerformance； API声明： interface ThermalInfo 差异内容： interface ThermalInfo | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：ThermalInfo； API声明：thermalMargin?: number; 差异内容：thermalMargin?: number; | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：ThermalInfo； API声明：thermalTrend?: number; 差异内容：thermalTrend?: number; | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：DeviceInfo； API声明：thermalInfo?: ThermalInfo; 差异内容：thermalInfo?: ThermalInfo; | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：gamePerformance； API声明： enum DeviceInfoType 差异内容： enum DeviceInfoType | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：DeviceInfoType； API声明：THERMAL = 1 差异内容：THERMAL = 1 | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：DeviceInfoType； API声明：GPU = 2 差异内容：GPU = 2 | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：gamePerformance； API声明： interface DeviceInfoParameter 差异内容： interface DeviceInfoParameter | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：DeviceInfoParameter； API声明：deviceInfoType: DeviceInfoType; 差异内容：deviceInfoType: DeviceInfoType; | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：DeviceInfoParameter； API声明：parameters?: Record<string, string>; 差异内容：parameters?: Record<string, string>; | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：gamePerformance； API声明： enum DeviceInfoParameterKey 差异内容： enum DeviceInfoParameterKey | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：DeviceInfoParameterKey； API声明：THERMAL_TEMP_LEVEL = 'tempLevel' 差异内容：THERMAL_TEMP_LEVEL = 'tempLevel' | api/@hms.core.gameservice.gameperformance.d.ts |
| 新增API | NA | 类名：gamePerformance； API声明：function getDeviceInfoByScope(scope: Array<DeviceInfoParameter>): Promise<DeviceInfo>; 差异内容：function getDeviceInfoByScope(scope: Array<DeviceInfoParameter>): Promise<DeviceInfo>; | api/@hms.core.gameservice.gameperformance.d.ts |
