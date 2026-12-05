---
title: "Mechanic Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mechanickit-6003
fileName: js-apidiff-mechanickit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Mechanic Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace mechanicManager Difference: declare namespace mechanicManager | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: function on(type: 'attachStateChange', callback: Callback<AttachStateChangeInfo>): void; Difference: function on(type: 'attachStateChange', callback: Callback<AttachStateChangeInfo>): void; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: function off(type: 'attachStateChange', callback?: Callback<AttachStateChangeInfo>): void; Difference: function off(type: 'attachStateChange', callback?: Callback<AttachStateChangeInfo>): void; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: function getAttachedMechDevices(): MechInfo[]; Difference: function getAttachedMechDevices(): MechInfo[]; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: function setCameraTrackingEnabled(isEnabled: boolean): void; Difference: function setCameraTrackingEnabled(isEnabled: boolean): void; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: function getCameraTrackingEnabled(): boolean; Difference: function getCameraTrackingEnabled(): boolean; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: function on(type: 'trackingStateChange', callback: Callback<TrackingEventInfo>): void; Difference: function on(type: 'trackingStateChange', callback: Callback<TrackingEventInfo>): void; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: function off(type: 'trackingStateChange', callback?: Callback<TrackingEventInfo>): void; Difference: function off(type: 'trackingStateChange', callback?: Callback<TrackingEventInfo>): void; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: function getCameraTrackingLayout(): CameraTrackingLayout; Difference: function getCameraTrackingLayout(): CameraTrackingLayout; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: export interface MechInfo Difference: export interface MechInfo | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: MechInfo; API declaration: mechId: number; Difference: mechId: number; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: MechInfo; API declaration: mechDeviceType: MechDeviceType; Difference: mechDeviceType: MechDeviceType; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: MechInfo; API declaration: mechName: string; Difference: mechName: string; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: export interface TrackingEventInfo Difference: export interface TrackingEventInfo | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: TrackingEventInfo; API declaration: event: TrackingEvent; Difference: event: TrackingEvent; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: export interface AttachStateChangeInfo Difference: export interface AttachStateChangeInfo | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: AttachStateChangeInfo; API declaration: state: AttachState; Difference: state: AttachState; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: AttachStateChangeInfo; API declaration: mechInfo: MechInfo; Difference: mechInfo: MechInfo; | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: export enum TrackingEvent Difference: export enum TrackingEvent | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: TrackingEvent; API declaration: CAMERA_TRACKING_USER_ENABLED = 0 Difference: CAMERA_TRACKING_USER_ENABLED = 0 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: TrackingEvent; API declaration: CAMERA_TRACKING_USER_DISABLED = 1 Difference: CAMERA_TRACKING_USER_DISABLED = 1 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: TrackingEvent; API declaration: CAMERA_TRACKING_LAYOUT_CHANGED = 2 Difference: CAMERA_TRACKING_LAYOUT_CHANGED = 2 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: export enum MechDeviceType Difference: export enum MechDeviceType | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: MechDeviceType; API declaration: GIMBAL_DEVICE = 0 Difference: GIMBAL_DEVICE = 0 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: export enum AttachState Difference: export enum AttachState | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: AttachState; API declaration: ATTACHED = 0 Difference: ATTACHED = 0 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: AttachState; API declaration: DETACHED = 1 Difference: DETACHED = 1 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: mechanicManager; API declaration: export enum CameraTrackingLayout Difference: export enum CameraTrackingLayout | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: CameraTrackingLayout; API declaration: DEFAULT = 0 Difference: DEFAULT = 0 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: CameraTrackingLayout; API declaration: LEFT = 1 Difference: LEFT = 1 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: CameraTrackingLayout; API declaration: MIDDLE = 2 Difference: MIDDLE = 2 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| API added | NA | Class Name: CameraTrackingLayout; API declaration: RIGHT = 3 Difference: RIGHT = 3 | api/@ohos.distributedHardware.mechanicManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.distributedHardware.mechanicManager.d.ts Difference: MechanicKit | api/@ohos.distributedHardware.mechanicManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: kits@kit.MechanicKit.d.ts Difference: MechanicKit | kits/@kit.MechanicKit.d.ts |
