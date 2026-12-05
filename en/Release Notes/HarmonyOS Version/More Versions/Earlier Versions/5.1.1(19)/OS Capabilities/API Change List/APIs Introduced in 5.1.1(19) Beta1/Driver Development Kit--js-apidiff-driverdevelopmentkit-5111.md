---
title: "Driver Development Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-driverdevelopmentkit-5111
fileName: js-apidiff-driverdevelopmentkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Driver Development Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: deviceManager; API declaration: function bindDevice(deviceId: number, onDisconnect: AsyncCallback<number>, callback: AsyncCallback<{ deviceId: number; remote: rpc.IRemoteObject; }>): void; Difference: NA | Class Name: deviceManager; API declaration: function bindDevice(deviceId: number, onDisconnect: AsyncCallback<number>, callback: AsyncCallback<{ deviceId: number; remote: rpc.IRemoteObject; }>): void; Difference: 19 | api/@ohos.driver.deviceManager.d.ts |
| API deprecated version changed | Class Name: deviceManager; API declaration: function bindDevice(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<{ deviceId: number; remote: rpc.IRemoteObject; }>; Difference: NA | Class Name: deviceManager; API declaration: function bindDevice(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<{ deviceId: number; remote: rpc.IRemoteObject; }>; Difference: 19 | api/@ohos.driver.deviceManager.d.ts |
| API deprecated version changed | Class Name: deviceManager; API declaration: function bindDeviceDriver(deviceId: number, onDisconnect: AsyncCallback<number>, callback: AsyncCallback<RemoteDeviceDriver>): void; Difference: NA | Class Name: deviceManager; API declaration: function bindDeviceDriver(deviceId: number, onDisconnect: AsyncCallback<number>, callback: AsyncCallback<RemoteDeviceDriver>): void; Difference: 19 | api/@ohos.driver.deviceManager.d.ts |
| API deprecated version changed | Class Name: deviceManager; API declaration: function bindDeviceDriver(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<RemoteDeviceDriver>; Difference: NA | Class Name: deviceManager; API declaration: function bindDeviceDriver(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<RemoteDeviceDriver>; Difference: 19 | api/@ohos.driver.deviceManager.d.ts |
| API deprecated version changed | Class Name: deviceManager; API declaration: function unbindDevice(deviceId: number, callback: AsyncCallback<number>): void; Difference: NA | Class Name: deviceManager; API declaration: function unbindDevice(deviceId: number, callback: AsyncCallback<number>): void; Difference: 19 | api/@ohos.driver.deviceManager.d.ts |
| API deprecated version changed | Class Name: deviceManager; API declaration: function unbindDevice(deviceId: number): Promise<number>; Difference: NA | Class Name: deviceManager; API declaration: function unbindDevice(deviceId: number): Promise<number>; Difference: 19 | api/@ohos.driver.deviceManager.d.ts |
| API added | NA | Class Name: deviceManager; API declaration: function bindDriverWithDeviceId(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<RemoteDeviceDriver>; Difference: function bindDriverWithDeviceId(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<RemoteDeviceDriver>; | api/@ohos.driver.deviceManager.d.ts |
| API added | NA | Class Name: deviceManager; API declaration: function unbindDriverWithDeviceId(deviceId: number): Promise<number>; Difference: function unbindDriverWithDeviceId(deviceId: number): Promise<number>; | api/@ohos.driver.deviceManager.d.ts |
