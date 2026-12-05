---
title: "Wear Engine Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-wearengine-6111
fileName: js-apidiff-wearengine-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:13"
---
# Wear Engine Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: wearEngine; API declaration: enum EntryType Difference: enum EntryType | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: EntryType; API declaration: DISTRIBUTED_SERVICE = 'DistributedService' Difference: DISTRIBUTED_SERVICE = 'DistributedService' | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: EntryType; API declaration: SERVICE = 'Service' Difference: SERVICE = 'Service' | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: EntryType; API declaration: UI = 'UI' Difference: UI = 'UI' | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: P2pFile; API declaration: progress?: number; Difference: progress?: number; | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: wearEngine; API declaration: interface StartConfig Difference: interface StartConfig | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: StartConfig; API declaration: entryType: EntryType; Difference: entryType: EntryType; | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: StartConfig; API declaration: entryName?: string; Difference: entryName?: string; | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: P2pClient; API declaration: registerFileReceiverWithProgress(deviceRandomId: string, appParam: P2pAppParam, callback: Callback<P2pFile>): Promise<void>; Difference: registerFileReceiverWithProgress(deviceRandomId: string, appParam: P2pAppParam, callback: Callback<P2pFile>): Promise<void>; | api/@hms.health.wearEngine.d.ts |
| API added | NA | Class Name: MonitorItem; API declaration: SPORT_STATUS = 'sportStatus' Difference: SPORT_STATUS = 'sportStatus' | api/@hms.health.wearEngine.d.ts |
| Interface Added Same-name Method With Parameter Type Not Subset Of Existing | Class Name: P2pClient; API declaration: startRemoteApp(deviceRandomId: string, remoteBundleName: string, transformLocalBundleName?: boolean): Promise<P2pResult>; Difference: startRemoteApp(deviceRandomId: string, remoteBundleName: string, transformLocalBundleName?: boolean): Promise<P2pResult>; | Class Name: P2pClient; API declaration: startRemoteApp(deviceRandomId: string, remoteApp: AppInfo, startConfig: StartConfig): Promise<P2pResult>; Difference: startRemoteApp(deviceRandomId: string, remoteApp: AppInfo, startConfig: StartConfig): Promise<P2pResult>; | api/@hms.health.wearEngine.d.ts |
