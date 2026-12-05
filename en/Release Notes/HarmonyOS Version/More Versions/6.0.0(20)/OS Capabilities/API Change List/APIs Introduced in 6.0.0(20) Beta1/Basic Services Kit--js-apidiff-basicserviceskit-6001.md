---
title: "Basic Services Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-basicserviceskit-6001
fileName: js-apidiff-basicserviceskit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:11"
---
# Basic Services Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: power; API declaration: function isActive(): boolean; Difference: 4900101 | Class Name: power; API declaration: function isActive(): boolean; Difference: NA | api/@ohos.power.d.ts |
| Error code deleted | Class Name: power; API declaration: function getPowerMode(): DevicePowerMode; Difference: 4900101 | Class Name: power; API declaration: function getPowerMode(): DevicePowerMode; Difference: NA | api/@ohos.power.d.ts |
| Error code deleted | Class Name: RunningLock; API declaration: hold(timeout: number): void; Difference: 4900101 | Class Name: RunningLock; API declaration: hold(timeout: number): void; Difference: NA | api/@ohos.runningLock.d.ts |
| Error code deleted | Class Name: RunningLock; API declaration: isHolding(): boolean; Difference: 4900101 | Class Name: RunningLock; API declaration: isHolding(): boolean; Difference: NA | api/@ohos.runningLock.d.ts |
| Error code deleted | Class Name: RunningLock; API declaration: unhold(): void; Difference: 4900101 | Class Name: RunningLock; API declaration: unhold(): void; Difference: NA | api/@ohos.runningLock.d.ts |
| Error code deleted | Class Name: runningLock; API declaration: function isSupported(type: RunningLockType): boolean; Difference: 4900101 | Class Name: runningLock; API declaration: function isSupported(type: RunningLockType): boolean; Difference: NA | api/@ohos.runningLock.d.ts |
| Error code deleted | Class Name: thermal; API declaration: function registerThermalLevelCallback(callback: Callback<ThermalLevel>): void; Difference: 4800101 | Class Name: thermal; API declaration: function registerThermalLevelCallback(callback: Callback<ThermalLevel>): void; Difference: NA | api/@ohos.thermal.d.ts |
| Error code deleted | Class Name: thermal; API declaration: function unregisterThermalLevelCallback(callback?: Callback<void>): void; Difference: 4800101 | Class Name: thermal; API declaration: function unregisterThermalLevelCallback(callback?: Callback<void>): void; Difference: NA | api/@ohos.thermal.d.ts |
| Error code deleted | Class Name: thermal; API declaration: function getLevel(): ThermalLevel; Difference: 4800101 | Class Name: thermal; API declaration: function getLevel(): ThermalLevel; Difference: NA | api/@ohos.thermal.d.ts |
| Error code changed | Class Name: commonEventManager; API declaration: function publish(event: string, callback: AsyncCallback<void>): void; Difference: 1500007,1500008,1500009,401 | Class Name: commonEventManager; API declaration: function publish(event: string, callback: AsyncCallback<void>): void; Difference: 1500003,1500007,1500008,1500009 | api/@ohos.commonEventManager.d.ts |
| Error code changed | Class Name: commonEventManager; API declaration: function publish(event: string, options: CommonEventPublishData, callback: AsyncCallback<void>): void; Difference: 1500007,1500008,1500009,401 | Class Name: commonEventManager; API declaration: function publish(event: string, options: CommonEventPublishData, callback: AsyncCallback<void>): void; Difference: 1500003,1500007,1500008,1500009 | api/@ohos.commonEventManager.d.ts |
| Error code changed | Class Name: commonEventManager; API declaration: function subscribe(subscriber: CommonEventSubscriber, callback: AsyncCallback<CommonEventData>): void; Difference: 1500007,1500008,401,801 | Class Name: commonEventManager; API declaration: function subscribe(subscriber: CommonEventSubscriber, callback: AsyncCallback<CommonEventData>): void; Difference: 1500007,1500008,1500010,801 | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: commonEventManager; API declaration: function subscribeToEvent(subscriber: CommonEventSubscriber, callback: Callback<CommonEventData>): Promise<void>; Difference: function subscribeToEvent(subscriber: CommonEventSubscriber, callback: Callback<CommonEventData>): Promise<void>; | api/@ohos.commonEventManager.d.ts |
| API added | NA | Class Name: deviceInfo; API declaration: enum DeviceTypes Difference: enum DeviceTypes | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: DeviceTypes; API declaration: TYPE_DEFAULT = 'default' Difference: TYPE_DEFAULT = 'default' | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: DeviceTypes; API declaration: TYPE_PHONE = 'phone' Difference: TYPE_PHONE = 'phone' | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: DeviceTypes; API declaration: TYPE_TABLET = 'tablet' Difference: TYPE_TABLET = 'tablet' | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: DeviceTypes; API declaration: TYPE_2IN1 = '2in1' Difference: TYPE_2IN1 = '2in1' | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: DeviceTypes; API declaration: TYPE_TV = 'tv' Difference: TYPE_TV = 'tv' | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: DeviceTypes; API declaration: TYPE_WEARABLE = 'wearable' Difference: TYPE_WEARABLE = 'wearable' | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: DeviceTypes; API declaration: TYPE_CAR = 'car' Difference: TYPE_CAR = 'car' | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: deviceInfo; API declaration: const sdkMinorApiVersion: number; Difference: const sdkMinorApiVersion: number; | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: deviceInfo; API declaration: const sdkPatchApiVersion: number; Difference: const sdkPatchApiVersion: number; | api/@ohos.deviceInfo.d.ts |
| API added | NA | Class Name: agent; API declaration: enum WaitingReason Difference: enum WaitingReason | api/@ohos.request.d.ts |
| API added | NA | Class Name: WaitingReason; API declaration: TASK_QUEUE_FULL = 0x00 Difference: TASK_QUEUE_FULL = 0x00 | api/@ohos.request.d.ts |
| API added | NA | Class Name: WaitingReason; API declaration: NETWORK_NOT_MATCH = 0x01 Difference: NETWORK_NOT_MATCH = 0x01 | api/@ohos.request.d.ts |
| API added | NA | Class Name: WaitingReason; API declaration: APP_BACKGROUND = 0x02 Difference: APP_BACKGROUND = 0x02 | api/@ohos.request.d.ts |
| API added | NA | Class Name: WaitingReason; API declaration: USER_INACTIVATED = 0x03 Difference: USER_INACTIVATED = 0x03 | api/@ohos.request.d.ts |
| API added | NA | Class Name: usbManager; API declaration: function resetUsbDevice(pipe: USBDevicePipe): boolean; Difference: function resetUsbDevice(pipe: USBDevicePipe): boolean; | api/@ohos.usbManager.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Task; API declaration: on(event: 'faultOccur', callback: Callback<Faults>): void; Difference: on(event: 'faultOccur', callback: Callback<Faults>): void; | api/@ohos.request.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Task; API declaration: off(event: 'faultOccur', callback?: Callback<Faults>): void; Difference: off(event: 'faultOccur', callback?: Callback<Faults>): void; | api/@ohos.request.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Task; API declaration: on(event: 'wait', callback: Callback<WaitingReason>): void; Difference: on(event: 'wait', callback: Callback<WaitingReason>): void; | api/@ohos.request.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Task; API declaration: off(event: 'wait', callback?: Callback<WaitingReason>): void; Difference: off(event: 'wait', callback?: Callback<WaitingReason>): void; | api/@ohos.request.d.ts |
