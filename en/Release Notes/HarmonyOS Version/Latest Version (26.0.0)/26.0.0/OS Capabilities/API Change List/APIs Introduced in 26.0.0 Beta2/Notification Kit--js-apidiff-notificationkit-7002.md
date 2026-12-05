---
title: "Notification Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-notificationkit-7002
fileName: js-apidiff-notificationkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Notification Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name：notificationManager； API declaration：function isDistributedEnabled(callback: AsyncCallback<boolean>): void; Difference：NA | Class Name：notificationManager； API declaration：function isDistributedEnabled(callback: AsyncCallback<boolean>): void; Difference：26.0.0 | api/@ohos.notificationManager.d.ts |
| API deprecated version changed | Class Name：notificationManager； API declaration：function isDistributedEnabled(): Promise<boolean>; Difference：NA | Class Name：notificationManager； API declaration：function isDistributedEnabled(): Promise<boolean>; Difference：26.0.0 | api/@ohos.notificationManager.d.ts |
| Error code added | Class Name：notificationManager； API declaration：function publish(request: NotificationRequest, callback: AsyncCallback<void>): void; Difference：NA | Class Name：notificationManager； API declaration：function publish(request: NotificationRequest, callback: AsyncCallback<void>): void; Difference：1600029 | api/@ohos.notificationManager.d.ts |
| Error code added | Class Name：notificationManager； API declaration：function publish(request: NotificationRequest): Promise<void>; Difference：NA | Class Name：notificationManager； API declaration：function publish(request: NotificationRequest): Promise<void>; Difference：1600029 | api/@ohos.notificationManager.d.ts |
| Error code added | Class Name：notificationManager； API declaration：function isDistributedEnabled(callback: AsyncCallback<boolean>): void; Difference：NA | Class Name：notificationManager； API declaration：function isDistributedEnabled(callback: AsyncCallback<boolean>): void; Difference：801 | api/@ohos.notificationManager.d.ts |
| Error code added | Class Name：notificationManager； API declaration：function isDistributedEnabled(): Promise<boolean>; Difference：NA | Class Name：notificationManager； API declaration：function isDistributedEnabled(): Promise<boolean>; Difference：801 | api/@ohos.notificationManager.d.ts |
