---
title: "Service Collaboration Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-servicecollaborationkit-6101
fileName: js-apidiff-servicecollaborationkit-6101
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.0(23) > OS平台能力 > API变更清单 > 6.1.0(23) Beta1引入的变更"
updated: "2026-11-30 09:44:22"
---
# Service Collaboration Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明：@Builder declare function createCollaborationServiceMenuItems(businessFilter: Array<CollaborationServiceFilter>, canReceiveMaxCount: number, deviceTypeFilter: Array<CollaborationDeviceFilterType>): void; 差异内容：@Builder declare function createCollaborationServiceMenuItems(businessFilter: Array<CollaborationServiceFilter>, canReceiveMaxCount: number, deviceTypeFilter: Array<CollaborationDeviceFilterType>): void; | api/@hms.collaboration.service.d.ets |
| 新增API | NA | 类名：global； API声明：declare enum CollaborationDeviceFilterType 差异内容：declare enum CollaborationDeviceFilterType | api/@hms.collaboration.service.d.ets |
| 新增API | NA | 类名：CollaborationDeviceFilterType； API声明：PHONE = 1 差异内容：PHONE = 1 | api/@hms.collaboration.service.d.ets |
| 新增API | NA | 类名：CollaborationDeviceFilterType； API声明：TABLET = 2 差异内容：TABLET = 2 | api/@hms.collaboration.service.d.ets |
| 新增API | NA | 类名：CollaborationDeviceFilterType； API声明：PC_2IN1 = 3 差异内容：PC_2IN1 = 3 | api/@hms.collaboration.service.d.ets |
