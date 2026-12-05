---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-7003
fileName: js-apidiff-networkkit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:05"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：NetConnection； API declaration：unregister(callback: AsyncCallback<void>): void; Difference：NA | Class Name：NetConnection； API declaration：unregister(callback: AsyncCallback<void>): void; Difference：201 | api/@ohos.net.connection.d.ts |
| Permission changed | Class Name：statistics； API declaration：function getUidRxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：ohos.permission.GET_NETWORK_STATS | Class Name：statistics； API declaration：function getUidRxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：ohos.permission.GET_NETWORK_STATS [since 26.0.0] | api/@ohos.net.statistics.d.ts |
| Permission changed | Class Name：statistics； API declaration：function getUidRxBytes(uid: number): Promise<number>; Difference：ohos.permission.GET_NETWORK_STATS | Class Name：statistics； API declaration：function getUidRxBytes(uid: number): Promise<number>; Difference：ohos.permission.GET_NETWORK_STATS [since 26.0.0] | api/@ohos.net.statistics.d.ts |
| Permission changed | Class Name：statistics； API declaration：function getUidTxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：ohos.permission.GET_NETWORK_STATS | Class Name：statistics； API declaration：function getUidTxBytes(uid: number, callback: AsyncCallback<number>): void; Difference：ohos.permission.GET_NETWORK_STATS [since 26.0.0] | api/@ohos.net.statistics.d.ts |
| Permission changed | Class Name：statistics； API declaration：function getUidTxBytes(uid: number): Promise<number>; Difference：ohos.permission.GET_NETWORK_STATS | Class Name：statistics； API declaration：function getUidTxBytes(uid: number): Promise<number>; Difference：ohos.permission.GET_NETWORK_STATS [since 26.0.0] | api/@ohos.net.statistics.d.ts |
| Addedkit | Class Name：global； API declaration：api@system.fetch.d.ts Difference：NA | Class Name：global； API declaration：api@system.fetch.d.ts Difference：NetworkKit | api/@system.fetch.d.ts |
| Addedkit | Class Name：global； API declaration：api@system.network.d.ts Difference：NA | Class Name：global； API declaration：api@system.network.d.ts Difference：NetworkKit | api/@system.network.d.ts |
