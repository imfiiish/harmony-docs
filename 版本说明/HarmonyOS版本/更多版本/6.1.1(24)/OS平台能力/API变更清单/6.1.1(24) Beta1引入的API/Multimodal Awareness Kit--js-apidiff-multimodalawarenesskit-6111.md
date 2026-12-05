---
title: "Multimodal Awareness Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-multimodalawarenesskit-6111
fileName: js-apidiff-multimodalawarenesskit-6111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.1(24) > OS平台能力 > API变更清单 > 6.1.1(24) Beta1引入的API"
updated: "2026-11-30 09:44:20"
---
# Multimodal Awareness Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API废弃版本变更 | 类名：global； API声明：declare namespace userStatus 差异内容：NA | 类名：global； API声明：declare namespace userStatus 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API废弃版本变更 | 类名：userStatus； API声明：export interface UserClassification 差异内容：NA | 类名：userStatus； API声明：export interface UserClassification 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API废弃版本变更 | 类名：UserClassification； API声明：ageGroup?: UserAgeGroup; 差异内容：NA | 类名：UserClassification； API声明：ageGroup?: UserAgeGroup; 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API废弃版本变更 | 类名：UserClassification； API声明：confidence?: float; 差异内容：NA | 类名：UserClassification； API声明：confidence?: float; 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API废弃版本变更 | 类名：userStatus； API声明：export enum UserAgeGroup 差异内容：NA | 类名：userStatus； API声明：export enum UserAgeGroup 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API废弃版本变更 | 类名：UserAgeGroup； API声明：OTHERS = 0 差异内容：NA | 类名：UserAgeGroup； API声明：OTHERS = 0 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API废弃版本变更 | 类名：UserAgeGroup； API声明：CHILD = 1 差异内容：NA | 类名：UserAgeGroup； API声明：CHILD = 1 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API废弃版本变更 | 类名：userStatus； API声明：function on(type: 'userAgeGroupDetected', callback: Callback<UserClassification>): void; 差异内容：NA | 类名：userStatus； API声明：function on(type: 'userAgeGroupDetected', callback: Callback<UserClassification>): void; 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
| API废弃版本变更 | 类名：userStatus； API声明：function off(type: 'userAgeGroupDetected', callback?: Callback<UserClassification>): void; 差异内容：NA | 类名：userStatus； API声明：function off(type: 'userAgeGroupDetected', callback?: Callback<UserClassification>): void; 差异内容：24 | api/@ohos.multimodalAwareness.userStatus.d.ts |
