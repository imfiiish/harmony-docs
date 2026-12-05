---
title: "Universal Keystore Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-universalkeystorekit-6001
fileName: js-apidiff-universalkeystorekit-6001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta1引入的API"
updated: "2026-11-30 09:44:21"
---
# Universal Keystore Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：huks； API声明：function wrapKeyItem(keyAlias: string, params: HuksOptions): Promise<HuksReturnResult>; 差异内容：function wrapKeyItem(keyAlias: string, params: HuksOptions): Promise<HuksReturnResult>; | api/@ohos.security.huks.d.ts |
| 新增API | NA | 类名：huks； API声明：function unwrapKeyItem(keyAlias: string, params: HuksOptions, wrappedKey: Uint8Array): Promise<HuksReturnResult>; 差异内容：function unwrapKeyItem(keyAlias: string, params: HuksOptions, wrappedKey: Uint8Array): Promise<HuksReturnResult>; | api/@ohos.security.huks.d.ts |
| 新增API | NA | 类名：HuksExceptionErrCode； API声明：HUKS_ERR_CODE_INVALID_ARGUMENT = 12000018 差异内容：HUKS_ERR_CODE_INVALID_ARGUMENT = 12000018 | api/@ohos.security.huks.d.ts |
| 新增API | NA | 类名：HuksUserAuthType； API声明：HUKS_USER_AUTH_TYPE_TUI_PIN = 1 << 5 差异内容：HUKS_USER_AUTH_TYPE_TUI_PIN = 1 << 5 | api/@ohos.security.huks.d.ts |
| 新增API | NA | 类名：huks； API声明：export enum HuksKeyWrapType 差异内容：export enum HuksKeyWrapType | api/@ohos.security.huks.d.ts |
| 新增API | NA | 类名：HuksKeyWrapType； API声明：HUKS_KEY_WRAP_TYPE_HUK_BASED = 2 差异内容：HUKS_KEY_WRAP_TYPE_HUK_BASED = 2 | api/@ohos.security.huks.d.ts |
