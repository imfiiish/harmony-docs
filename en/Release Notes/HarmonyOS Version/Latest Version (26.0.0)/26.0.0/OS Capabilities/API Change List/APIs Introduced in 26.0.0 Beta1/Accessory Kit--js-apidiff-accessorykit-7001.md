---
title: "Accessory Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-accessorykit-7001
fileName: js-apidiff-accessorykit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:04"
---
# Accessory Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace accessoryAccessManager Difference：declare namespace accessoryAccessManager | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：enum DiscoveryType Difference：enum DiscoveryType | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：DiscoveryType； API declaration：PARTNER_BLE_CONNECT = 0 Difference：PARTNER_BLE_CONNECT = 0 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：enum ServiceName Difference：enum ServiceName | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ServiceName； API declaration：PARTNER_APP_ACCESSORY_COLLABORATION = 'P_AppAccessoryCollaboration' Difference：PARTNER_APP_ACCESSORY_COLLABORATION = 'P_AppAccessoryCollaboration' | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ServiceName； API declaration：PARTNER_SHARE_SERVICE = 'P_ShareService' Difference：PARTNER_SHARE_SERVICE = 'P_ShareService' | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ServiceName； API declaration：PARTNER_DISTRIBUTED_CAMERA_SERVICE = 'P_DCameraService' Difference：PARTNER_DISTRIBUTED_CAMERA_SERVICE = 'P_DCameraService' | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：enum WakeupType Difference：enum WakeupType | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：WakeupType； API declaration：START_ABILITY_BY_CALL = 0 Difference：START_ABILITY_BY_CALL = 0 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface StringResourceInfo Difference：interface StringResourceInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：StringResourceInfo； API declaration：moduleName: string; Difference：moduleName: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：StringResourceInfo； API declaration：stringResourceId: number; Difference：stringResourceId: number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：StringResourceInfo； API declaration：bundleName?: string; Difference：bundleName?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface WakeupInfo Difference：interface WakeupInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：WakeupInfo； API declaration：wakeupType: WakeupType; Difference：wakeupType: WakeupType; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：WakeupInfo； API declaration：bundleName: string; Difference：bundleName: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：WakeupInfo； API declaration：abilityName: string; Difference：abilityName: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：WakeupInfo； API declaration：briefDesc: StringResourceInfo; Difference：briefDesc: StringResourceInfo; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface ServiceInfo Difference：interface ServiceInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ServiceInfo； API declaration：serviceName: ServiceName; Difference：serviceName: ServiceName; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ServiceInfo； API declaration：parameters?: Record<string, Object>; Difference：parameters?: Record<string, Object>; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface PickerItemInfo Difference：interface PickerItemInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：discoveryType: DiscoveryType; Difference：discoveryType: DiscoveryType; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：displayName: string; Difference：displayName: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：displayImage: image.PixelMap; Difference：displayImage: image.PixelMap; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：requestAttachServiceInfo: Array<ServiceInfo>; Difference：requestAttachServiceInfo: Array<ServiceInfo>; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：hasScreen?: boolean; Difference：hasScreen?: boolean; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：bleAddress?: string; Difference：bleAddress?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：bleMtuSize?: number; Difference：bleMtuSize?: number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：productId?: string; Difference：productId?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：PickerItemInfo； API declaration：subProductId?: string; Difference：subProductId?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface AccessoryInfo Difference：interface AccessoryInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessoryInfo； API declaration：displayName: string; Difference：displayName: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessoryInfo； API declaration：accessoryId?: string; Difference：accessoryId?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessoryInfo； API declaration：bleAddress?: string; Difference：bleAddress?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessoryInfo； API declaration：productId?: string; Difference：productId?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：enum AccessEvent Difference：enum AccessEvent | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEvent； API declaration：PICKER_PRESENT = 0 Difference：PICKER_PRESENT = 0 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEvent； API declaration：PICKER_DISMISS = 1 Difference：PICKER_DISMISS = 1 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEvent； API declaration：PICKER_END_SUCC = 2 Difference：PICKER_END_SUCC = 2 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEvent； API declaration：PICKER_END_FAIL = 3 Difference：PICKER_END_FAIL = 3 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEvent； API declaration：SERVICE_ATTACHING = 300 Difference：SERVICE_ATTACHING = 300 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEvent； API declaration：SERVICE_ATTACH_SUCC = 301 Difference：SERVICE_ATTACH_SUCC = 301 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEvent； API declaration：SERVICE_ATTACH_FAIL = 302 Difference：SERVICE_ATTACH_FAIL = 302 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface AttachServiceInfo Difference：interface AttachServiceInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AttachServiceInfo； API declaration：attachId: number; Difference：attachId: number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AttachServiceInfo； API declaration：accessoryInfo: AccessoryInfo; Difference：accessoryInfo: AccessoryInfo; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AttachServiceInfo； API declaration：serviceInfo: ServiceInfo; Difference：serviceInfo: ServiceInfo; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface AccessEventInfo Difference：interface AccessEventInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEventInfo； API declaration：accessEvent: AccessEvent; Difference：accessEvent: AccessEvent; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEventInfo； API declaration：attachServiceInfo?: AttachServiceInfo; Difference：attachServiceInfo?: AttachServiceInfo; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEventInfo； API declaration：errorCode?: number; Difference：errorCode?: number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessEventInfo； API declaration：errorDesc?: string; Difference：errorDesc?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：enum DetachServiceEvent Difference：enum DetachServiceEvent | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：DetachServiceEvent； API declaration：SERVICE_DETACH_SUCC = 0 Difference：SERVICE_DETACH_SUCC = 0 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：DetachServiceEvent； API declaration：SERVICE_DETACH_FAIL = 1 Difference：SERVICE_DETACH_FAIL = 1 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：class AccessManager Difference：class AccessManager | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessManager； API declaration：showAccessPicker(items: Array<PickerItemInfo>, callback: Callback<AccessEventInfo>): number; Difference：showAccessPicker(items: Array<PickerItemInfo>, callback: Callback<AccessEventInfo>): number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessManager； API declaration：modifyDisplayName(accessoryId: string, displayName: string): number; Difference：modifyDisplayName(accessoryId: string, displayName: string): number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessManager； API declaration：queryAttachedService(): Array<AttachServiceInfo>; Difference：queryAttachedService(): Array<AttachServiceInfo>; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：AccessManager； API declaration：detachService(attachId: number, callback: Callback<DetachServiceEvent>): number; Difference：detachService(attachId: number, callback: Callback<DetachServiceEvent>): number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：enum ChannelType Difference：enum ChannelType | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelType； API declaration：PARTNER_WIFI_CHANNEL = 1 Difference：PARTNER_WIFI_CHANNEL = 1 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：enum ChannelEvent Difference：enum ChannelEvent | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEvent； API declaration：CONNECTING = 0 Difference：CONNECTING = 0 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEvent； API declaration：CONNECTED = 1 Difference：CONNECTED = 1 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEvent； API declaration：CONNECT_FAIL = 2 Difference：CONNECT_FAIL = 2 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEvent； API declaration：DISCONNECTED = 3 Difference：DISCONNECTED = 3 | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface ChannelEventInfo Difference：interface ChannelEventInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEventInfo； API declaration：channelEvent: ChannelEvent; Difference：channelEvent: ChannelEvent; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEventInfo； API declaration：attachId: number; Difference：attachId: number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEventInfo； API declaration：channelType: ChannelType; Difference：channelType: ChannelType; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEventInfo； API declaration：ip?: string; Difference：ip?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEventInfo； API declaration：errorCode?: number; Difference：errorCode?: number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ChannelEventInfo； API declaration：reason?: string; Difference：reason?: string; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：interface ConnectRequestInfo Difference：interface ConnectRequestInfo | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ConnectRequestInfo； API declaration：attachId: number; Difference：attachId: number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ConnectRequestInfo； API declaration：channelType: ChannelType; Difference：channelType: ChannelType; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ConnectRequestInfo； API declaration：serviceDesc: StringResourceInfo; Difference：serviceDesc: StringResourceInfo; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：accessoryAccessManager； API declaration：class ConnectManager Difference：class ConnectManager | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ConnectManager； API declaration：registerConnectListener(attachId: number, stateCallback: Callback<ChannelEventInfo>): number; Difference：registerConnectListener(attachId: number, stateCallback: Callback<ChannelEventInfo>): number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ConnectManager； API declaration：unregisterConnectListener(attachId: number): number; Difference：unregisterConnectListener(attachId: number): number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ConnectManager； API declaration：connect(connectRequestInfo: ConnectRequestInfo): number; Difference：connect(connectRequestInfo: ConnectRequestInfo): number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| API added | NA | Class Name：ConnectManager； API declaration：disconnect(attachId: number): number; Difference：disconnect(attachId: number): number; | api/@hms.collaboration.accessoryAccessManager.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.collaboration.accessoryAccessManager.d.ts Difference：AccessoryKit | api/@hms.collaboration.accessoryAccessManager.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：kits@kit.AccessoryKit.d.ts Difference：AccessoryKit | kits/@kit.AccessoryKit.d.ts |
