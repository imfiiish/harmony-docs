---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-camerakit-6003
fileName: js-apidiff-camerakit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:11"
---
# Camera Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: camera; API declaration: enum SystemPressureLevel Difference: enum SystemPressureLevel | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SystemPressureLevel; API declaration: SYSTEM_PRESSURE_NORMAL = 0 Difference: SYSTEM_PRESSURE_NORMAL = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SystemPressureLevel; API declaration: SYSTEM_PRESSURE_MILD = 1 Difference: SYSTEM_PRESSURE_MILD = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SystemPressureLevel; API declaration: SYSTEM_PRESSURE_SEVERE = 2 Difference: SYSTEM_PRESSURE_SEVERE = 2 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SystemPressureLevel; API declaration: SYSTEM_PRESSURE_CRITICAL = 3 Difference: SYSTEM_PRESSURE_CRITICAL = 3 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: SystemPressureLevel; API declaration: SYSTEM_PRESSURE_SHUTDOWN = 4 Difference: SYSTEM_PRESSURE_SHUTDOWN = 4 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ControlCenterStatusInfo Difference: interface ControlCenterStatusInfo | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ControlCenterStatusInfo; API declaration: readonly effectType: ControlCenterEffectType; Difference: readonly effectType: ControlCenterEffectType; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ControlCenterStatusInfo; API declaration: readonly isActive: boolean; Difference: readonly isActive: boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: enum ControlCenterEffectType Difference: enum ControlCenterEffectType | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ControlCenterEffectType; API declaration: BEAUTY = 0 Difference: BEAUTY = 0 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ControlCenterEffectType; API declaration: PORTRAIT = 1 Difference: PORTRAIT = 1 | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ControlCenterQuery Difference: interface ControlCenterQuery | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ControlCenterQuery; API declaration: isControlCenterSupported(): boolean; Difference: isControlCenterSupported(): boolean; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ControlCenterQuery; API declaration: getSupportedEffectTypes(): Array<ControlCenterEffectType>; Difference: getSupportedEffectTypes(): Array<ControlCenterEffectType>; | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: camera; API declaration: interface ControlCenter Difference: interface ControlCenter | api/@ohos.multimedia.camera.d.ts |
| API added | NA | Class Name: ControlCenter; API declaration: enableControlCenter(enabled: boolean): void; Difference: enableControlCenter(enabled: boolean): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoSession; API declaration: on(type: 'systemPressureLevelChange', callback: AsyncCallback<SystemPressureLevel>): void; Difference: on(type: 'systemPressureLevelChange', callback: AsyncCallback<SystemPressureLevel>): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoSession; API declaration: off(type: 'systemPressureLevelChange', callback?: AsyncCallback<SystemPressureLevel>): void; Difference: off(type: 'systemPressureLevelChange', callback?: AsyncCallback<SystemPressureLevel>): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: VideoSession; API declaration: on(type: 'systemPressureLevelChange', callback: AsyncCallback<SystemPressureLevel>): void; Difference: on(type: 'systemPressureLevelChange', callback: AsyncCallback<SystemPressureLevel>): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: VideoSession; API declaration: off(type: 'systemPressureLevelChange', callback?: AsyncCallback<SystemPressureLevel>): void; Difference: off(type: 'systemPressureLevelChange', callback?: AsyncCallback<SystemPressureLevel>): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: VideoSession; API declaration: on(type: 'controlCenterEffectStatusChange', callback: AsyncCallback<ControlCenterStatusInfo>): void; Difference: on(type: 'controlCenterEffectStatusChange', callback: AsyncCallback<ControlCenterStatusInfo>): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: VideoSession; API declaration: off(type: 'controlCenterEffectStatusChange', callback?: AsyncCallback<ControlCenterStatusInfo>): void; Difference: off(type: 'controlCenterEffectStatusChange', callback?: AsyncCallback<ControlCenterStatusInfo>): void; | api/@ohos.multimedia.camera.d.ts |
