---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-connectivitykit-504
fileName: js-apidiff-connectivitykit-504
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.4(16) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:17"
---
# Connectivity Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明： declare namespace opp 差异内容： declare namespace opp | api/@ohos.bluetooth.opp.d.ts |
| 新增API | NA | 类名：opp； API声明：function createOppServerProfile(): OppServerProfile; 差异内容：function createOppServerProfile(): OppServerProfile; | api/@ohos.bluetooth.opp.d.ts |
| 新增API | NA | 类名：opp； API声明： interface OppServerProfile 差异内容： interface OppServerProfile | api/@ohos.bluetooth.opp.d.ts |
| 新增API | NA | 类名：connection； API声明：function getRemoteDeviceName(deviceId: string, alias?: boolean): string; 差异内容：function getRemoteDeviceName(deviceId: string, alias?: boolean): string; | api/@ohos.bluetooth.connection.d.ts |
| 新增API | NA | 类名：connection； API声明：function connectAllowedProfiles(deviceId: string, callback: AsyncCallback<void>): void; 差异内容：function connectAllowedProfiles(deviceId: string, callback: AsyncCallback<void>): void; | api/@ohos.bluetooth.connection.d.ts |
| 新增API | NA | 类名：connection； API声明：function connectAllowedProfiles(deviceId: string): Promise<void>; 差异内容：function connectAllowedProfiles(deviceId: string): Promise<void>; | api/@ohos.bluetooth.connection.d.ts |
| 新增API | NA | 类名：access； API声明：function addPersistentDeviceId(deviceId: string): Promise<void>; 差异内容：function addPersistentDeviceId(deviceId: string): Promise<void>; | api/@ohos.bluetooth.access.d.ts |
| 新增API | NA | 类名：access； API声明：function deletePersistentDeviceId(deviceId: string): Promise<void>; 差异内容：function deletePersistentDeviceId(deviceId: string): Promise<void>; | api/@ohos.bluetooth.access.d.ts |
| 新增API | NA | 类名：access； API声明：function getPersistentDeviceIds(): string[]; 差异内容：function getPersistentDeviceIds(): string[]; | api/@ohos.bluetooth.access.d.ts |
| 新增API | NA | 类名：access； API声明：function isValidRandomDeviceId(deviceId: string): boolean; 差异内容：function isValidRandomDeviceId(deviceId: string): boolean; | api/@ohos.bluetooth.access.d.ts |
| kit变更 | NA | ConnectivityKit | api/@ohos.bluetooth.opp.d.ts |
