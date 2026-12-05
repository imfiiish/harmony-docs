---
title: "Asset Store Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-assetstorekit-6001
fileName: js-apidiff-assetstorekit-6001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta1引入的API"
updated: "2026-11-30 09:44:18"
---
# Asset Store Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：asset； API声明：function querySyncResult(query: AssetMap): Promise<SyncResult>; 差异内容：function querySyncResult(query: AssetMap): Promise<SyncResult>; | api/@ohos.security.asset.d.ts |
| 新增API | NA | 类名：asset； API声明：interface SyncResult 差异内容：interface SyncResult | api/@ohos.security.asset.d.ts |
| 新增API | NA | 类名：SyncResult； API声明：readonly resultCode: number; 差异内容：readonly resultCode: number; | api/@ohos.security.asset.d.ts |
| 新增API | NA | 类名：SyncResult； API声明：readonly totalCount?: number; 差异内容：readonly totalCount?: number; | api/@ohos.security.asset.d.ts |
| 新增API | NA | 类名：SyncResult； API声明：readonly failedCount?: number; 差异内容：readonly failedCount?: number; | api/@ohos.security.asset.d.ts |
| 新增API | NA | 类名：ErrorCode； API声明：PARAM_VERIFICATION_FAILED = 24000018 差异内容：PARAM_VERIFICATION_FAILED = 24000018 | api/@ohos.security.asset.d.ts |
