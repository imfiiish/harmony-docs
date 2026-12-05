---
title: "Service Support Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-servicesupportkit-7002
fileName: js-apidiff-servicesupportkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Service Support Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace deviceDetection Difference：declare namespace deviceDetection | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：deviceDetection； API declaration：function getDeviceComponentVerificationDetails(): Promise<DeviceComponentVerificationResult>; Difference：function getDeviceComponentVerificationDetails(): Promise<DeviceComponentVerificationResult>; | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：deviceDetection； API declaration：interface DeviceComponentVerificationResult Difference：interface DeviceComponentVerificationResult | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：DeviceComponentVerificationResult； API declaration：componentDetails: ComponentVerificationDetail[]; Difference：componentDetails: ComponentVerificationDetail[]; | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：deviceDetection； API declaration：interface ComponentVerificationDetail Difference：interface ComponentVerificationDetail | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ComponentVerificationDetail； API declaration：componentType: ComponentType; Difference：componentType: ComponentType; | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ComponentVerificationDetail； API declaration：resultType: ResultType; Difference：resultType: ResultType; | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：deviceDetection； API declaration：enum ComponentType Difference：enum ComponentType | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ComponentType； API declaration：MOTHERBOARD = 'MOTHERBOARD' Difference：MOTHERBOARD = 'MOTHERBOARD' | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ComponentType； API declaration：BATTERY = 'BATTERY' Difference：BATTERY = 'BATTERY' | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ComponentType； API declaration：SCREEN = 'SCREEN' Difference：SCREEN = 'SCREEN' | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：deviceDetection； API declaration：enum ResultType Difference：enum ResultType | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ResultType； API declaration：PASS = 0 Difference：PASS = 0 | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ResultType； API declaration：FAIL = 1 Difference：FAIL = 1 | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ResultType； API declaration：NO_DATA = 2 Difference：NO_DATA = 2 | api/@hms.hiviewdfx.deviceDetection.d.ts |
| API added | NA | Class Name：ResultType； API declaration：UNSURE = 3 Difference：UNSURE = 3 | api/@hms.hiviewdfx.deviceDetection.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.hiviewdfx.deviceDetection.d.ts Difference：ServiceSupportKit | api/@hms.hiviewdfx.deviceDetection.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：kits@kit.ServiceSupportKit.d.ts Difference：ServiceSupportKit | kits/@kit.ServiceSupportKit.d.ts |
