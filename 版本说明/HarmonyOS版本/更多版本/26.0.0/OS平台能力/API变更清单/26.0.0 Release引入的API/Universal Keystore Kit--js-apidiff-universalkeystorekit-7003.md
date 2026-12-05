---
title: "Universal Keystore Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-universalkeystorekit-7003
fileName: js-apidiff-universalkeystorekit-7003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Release引入的API"
updated: "2026-11-30 09:44:19"
---
# Universal Keystore Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：huks； API声明：function generateKeyItem(keyAlias: string, options: HuksOptions, callback: AsyncCallback<void>): void; 差异内容：NA | 类名：huks； API声明：function generateKeyItem(keyAlias: string, options: HuksOptions, callback: AsyncCallback<void>): void; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function generateKeyItem(keyAlias: string, options: HuksOptions): Promise<void>; 差异内容：NA | 类名：huks； API声明：function generateKeyItem(keyAlias: string, options: HuksOptions): Promise<void>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function deleteKeyItem(keyAlias: string, options: HuksOptions, callback: AsyncCallback<void>): void; 差异内容：NA | 类名：huks； API声明：function deleteKeyItem(keyAlias: string, options: HuksOptions, callback: AsyncCallback<void>): void; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function deleteKeyItem(keyAlias: string, options: HuksOptions): Promise<void>; 差异内容：NA | 类名：huks； API声明：function deleteKeyItem(keyAlias: string, options: HuksOptions): Promise<void>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function importWrappedKeyItem(keyAlias: string, wrappingKeyAlias: string, options: HuksOptions, callback: AsyncCallback<void>): void; 差异内容：NA | 类名：huks； API声明：function importWrappedKeyItem(keyAlias: string, wrappingKeyAlias: string, options: HuksOptions, callback: AsyncCallback<void>): void; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function importWrappedKeyItem(keyAlias: string, wrappingKeyAlias: string, options: HuksOptions): Promise<void>; 差异内容：NA | 类名：huks； API声明：function importWrappedKeyItem(keyAlias: string, wrappingKeyAlias: string, options: HuksOptions): Promise<void>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function exportKeyItem(keyAlias: string, options: HuksOptions, callback: AsyncCallback<HuksReturnResult>): void; 差异内容：NA | 类名：huks； API声明：function exportKeyItem(keyAlias: string, options: HuksOptions, callback: AsyncCallback<HuksReturnResult>): void; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function exportKeyItem(keyAlias: string, options: HuksOptions): Promise<HuksReturnResult>; 差异内容：NA | 类名：huks； API声明：function exportKeyItem(keyAlias: string, options: HuksOptions): Promise<HuksReturnResult>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function getKeyItemProperties(keyAlias: string, options: HuksOptions, callback: AsyncCallback<HuksReturnResult>): void; 差异内容：NA | 类名：huks； API声明：function getKeyItemProperties(keyAlias: string, options: HuksOptions, callback: AsyncCallback<HuksReturnResult>): void; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function getKeyItemProperties(keyAlias: string, options: HuksOptions): Promise<HuksReturnResult>; 差异内容：NA | 类名：huks； API声明：function getKeyItemProperties(keyAlias: string, options: HuksOptions): Promise<HuksReturnResult>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function initSession(keyAlias: string, options: HuksOptions, callback: AsyncCallback<HuksSessionHandle>): void; 差异内容：NA | 类名：huks； API声明：function initSession(keyAlias: string, options: HuksOptions, callback: AsyncCallback<HuksSessionHandle>): void; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function initSession(keyAlias: string, options: HuksOptions): Promise<HuksSessionHandle>; 差异内容：NA | 类名：huks； API声明：function initSession(keyAlias: string, options: HuksOptions): Promise<HuksSessionHandle>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function anonAttestKeyItem(keyAlias: string, options: HuksOptions, callback: AsyncCallback<HuksReturnResult>): void; 差异内容：NA | 类名：huks； API声明：function anonAttestKeyItem(keyAlias: string, options: HuksOptions, callback: AsyncCallback<HuksReturnResult>): void; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function anonAttestKeyItem(keyAlias: string, options: HuksOptions): Promise<HuksReturnResult>; 差异内容：NA | 类名：huks； API声明：function anonAttestKeyItem(keyAlias: string, options: HuksOptions): Promise<HuksReturnResult>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function wrapKeyItem(keyAlias: string, params: HuksOptions): Promise<HuksReturnResult>; 差异内容：NA | 类名：huks； API声明：function wrapKeyItem(keyAlias: string, params: HuksOptions): Promise<HuksReturnResult>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 新增错误码 | 类名：huks； API声明：function unwrapKeyItem(keyAlias: string, params: HuksOptions, wrappedKey: Uint8Array): Promise<HuksReturnResult>; 差异内容：NA | 类名：huks； API声明：function unwrapKeyItem(keyAlias: string, params: HuksOptions, wrappedKey: Uint8Array): Promise<HuksReturnResult>; 差异内容：201 | api/@ohos.security.huks.d.ts |
| 权限变更 | 类名：HuksKeySecurityLevel； API声明：HUKS_KEY_SECURITY_LEVEL_SE = 1 差异内容：NA | 类名：HuksKeySecurityLevel； API声明：HUKS_KEY_SECURITY_LEVEL_SE = 1 差异内容：ohos.permission.ACCESS_SE_KEY | api/@ohos.security.huks.d.ts |
