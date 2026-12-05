---
title: "Driver Development Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-driverdevelopmentkit-b035
fileName: js-apidiff-driverdevelopmentkit-b035
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta3引入的API"
updated: "2026-11-30 09:44:37"
---
# Driver Development Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：deviceManager； API声明：function queryDevices(busType?: number): Array<Readonly<Device>>; 差异内容：22900001,401 | 类名：deviceManager； API声明：function queryDevices(busType?: number): Array<Readonly<Device>>; 差异内容：201,22900001,401 | api/@ohos.driver.deviceManager.d.ts |
| 错误码变更 | 类名：deviceManager； API声明：function bindDevice(deviceId: number, onDisconnect: AsyncCallback<number>, callback: AsyncCallback<{ deviceId: number; remote: rpc.IRemoteObject; }>): void; 差异内容：22900001,401 | 类名：deviceManager； API声明：function bindDevice(deviceId: number, onDisconnect: AsyncCallback<number>, callback: AsyncCallback<{ deviceId: number; remote: rpc.IRemoteObject; }>): void; 差异内容：201,22900001,401 | api/@ohos.driver.deviceManager.d.ts |
| 错误码变更 | 类名：deviceManager； API声明：function bindDevice(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<{ deviceId: number; remote: rpc.IRemoteObject; }>; 差异内容：22900001,401 | 类名：deviceManager； API声明：function bindDevice(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<{ deviceId: number; remote: rpc.IRemoteObject; }>; 差异内容：201,22900001,401 | api/@ohos.driver.deviceManager.d.ts |
| 错误码变更 | 类名：deviceManager； API声明：function bindDeviceDriver(deviceId: number, onDisconnect: AsyncCallback<number>, callback: AsyncCallback<RemoteDeviceDriver>): void; 差异内容：22900001,401 | 类名：deviceManager； API声明：function bindDeviceDriver(deviceId: number, onDisconnect: AsyncCallback<number>, callback: AsyncCallback<RemoteDeviceDriver>): void; 差异内容：201,22900001,401 | api/@ohos.driver.deviceManager.d.ts |
| 错误码变更 | 类名：deviceManager； API声明：function bindDeviceDriver(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<RemoteDeviceDriver>; 差异内容：22900001,401 | 类名：deviceManager； API声明：function bindDeviceDriver(deviceId: number, onDisconnect: AsyncCallback<number>): Promise<RemoteDeviceDriver>; 差异内容：201,22900001,401 | api/@ohos.driver.deviceManager.d.ts |
| 错误码变更 | 类名：deviceManager； API声明：function unbindDevice(deviceId: number, callback: AsyncCallback<number>): void; 差异内容：22900001,401 | 类名：deviceManager； API声明：function unbindDevice(deviceId: number, callback: AsyncCallback<number>): void; 差异内容：201,22900001,401 | api/@ohos.driver.deviceManager.d.ts |
| 错误码变更 | 类名：deviceManager； API声明：function unbindDevice(deviceId: number): Promise<number>; 差异内容：22900001,401 | 类名：deviceManager； API声明：function unbindDevice(deviceId: number): Promise<number>; 差异内容：201,22900001,401 | api/@ohos.driver.deviceManager.d.ts |
