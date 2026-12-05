---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-6002
fileName: js-apidiff-basicserviceskit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:11"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: global; API declaration: export interface DeviceResponse Difference: NA | Class Name: global; API declaration: export interface DeviceResponse Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: brand: string; Difference: NA | Class Name: DeviceResponse; API declaration: brand: string; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: manufacturer: string; Difference: NA | Class Name: DeviceResponse; API declaration: manufacturer: string; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: model: string; Difference: NA | Class Name: DeviceResponse; API declaration: model: string; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: product: string; Difference: NA | Class Name: DeviceResponse; API declaration: product: string; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: language: string; Difference: NA | Class Name: DeviceResponse; API declaration: language: string; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: region: string; Difference: NA | Class Name: DeviceResponse; API declaration: region: string; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: windowWidth: number; Difference: NA | Class Name: DeviceResponse; API declaration: windowWidth: number; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: windowHeight: number; Difference: NA | Class Name: DeviceResponse; API declaration: windowHeight: number; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: screenDensity: number; Difference: NA | Class Name: DeviceResponse; API declaration: screenDensity: number; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: screenShape: 'rect' \| 'circle'; Difference: NA | Class Name: DeviceResponse; API declaration: screenShape: 'rect' \| 'circle'; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: apiVersion: number; Difference: NA | Class Name: DeviceResponse; API declaration: apiVersion: number; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: DeviceResponse; API declaration: deviceType: string; Difference: NA | Class Name: DeviceResponse; API declaration: deviceType: string; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: global; API declaration: export interface GetDeviceOptions Difference: NA | Class Name: global; API declaration: export interface GetDeviceOptions Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: GetDeviceOptions; API declaration: success?: (data: DeviceResponse) => void; Difference: NA | Class Name: GetDeviceOptions; API declaration: success?: (data: DeviceResponse) => void; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: GetDeviceOptions; API declaration: fail?: (data: any, code: number) => void; Difference: NA | Class Name: GetDeviceOptions; API declaration: fail?: (data: any, code: number) => void; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: GetDeviceOptions; API declaration: complete?: () => void; Difference: NA | Class Name: GetDeviceOptions; API declaration: complete?: () => void; Difference: 6 | api/@system.device.d.ts |
| API deprecated version changed | Class Name: global; API declaration: export default class Device Difference: NA | Class Name: global; API declaration: export default class Device Difference: 6 | api/@system.device.d.ts |
| API added | NA | Class Name: Support; API declaration: COMMON_EVENT_KIOSK_MODE_ON = 'usual.event.KIOSK_MODE_ON' Difference: COMMON_EVENT_KIOSK_MODE_ON = 'usual.event.KIOSK_MODE_ON' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: Support; API declaration: COMMON_EVENT_KIOSK_MODE_OFF = 'usual.event.KIOSK_MODE_OFF' Difference: COMMON_EVENT_KIOSK_MODE_OFF = 'usual.event.KIOSK_MODE_OFF' | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: agent; API declaration: interface MinSpeed Difference: interface MinSpeed | api/@ohos.request.d.ts |
| API added | NA | Class Name: MinSpeed; API declaration: speed: number; Difference: speed: number; | api/@ohos.request.d.ts |
| API added | NA | Class Name: MinSpeed; API declaration: duration: number; Difference: duration: number; | api/@ohos.request.d.ts |
| API added | NA | Class Name: agent; API declaration: interface Timeout Difference: interface Timeout | api/@ohos.request.d.ts |
| API added | NA | Class Name: Timeout; API declaration: connectionTimeout?: number; Difference: connectionTimeout?: number; | api/@ohos.request.d.ts |
| API added | NA | Class Name: Timeout; API declaration: totalTimeout?: number; Difference: totalTimeout?: number; | api/@ohos.request.d.ts |
| API added | NA | Class Name: Faults; API declaration: LOW_SPEED = 0x90 Difference: LOW_SPEED = 0x90 | api/@ohos.request.d.ts |
| API deleted | Class Name: deviceInfo; API declaration: const sdkMinorApiVersion: number; Difference: const sdkMinorApiVersion: number; | NA | api/@ohos.deviceInfo.d.ts |
| API deleted | Class Name: deviceInfo; API declaration: const sdkPatchApiVersion: number; Difference: const sdkPatchApiVersion: number; | NA | api/@ohos.deviceInfo.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Config; API declaration: minSpeed?: MinSpeed; Difference: minSpeed?: MinSpeed; | api/@ohos.request.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Config; API declaration: timeout?: Timeout; Difference: timeout?: Timeout; | api/@ohos.request.d.ts |
