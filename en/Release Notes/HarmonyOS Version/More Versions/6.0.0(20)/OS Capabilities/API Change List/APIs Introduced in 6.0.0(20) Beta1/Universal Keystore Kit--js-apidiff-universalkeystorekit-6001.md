---
title: "Universal Keystore Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-universalkeystorekit-6001
fileName: js-apidiff-universalkeystorekit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:13"
---
# Universal Keystore Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: huks; API declaration: function wrapKeyItem(keyAlias: string, params: HuksOptions): Promise<HuksReturnResult>; Difference: function wrapKeyItem(keyAlias: string, params: HuksOptions): Promise<HuksReturnResult>; | api/@ohos.security.huks.d.ts |
| API added | NA | Class Name: huks; API declaration: function unwrapKeyItem(keyAlias: string, params: HuksOptions, wrappedKey: Uint8Array): Promise<HuksReturnResult>; Difference: function unwrapKeyItem(keyAlias: string, params: HuksOptions, wrappedKey: Uint8Array): Promise<HuksReturnResult>; | api/@ohos.security.huks.d.ts |
| API added | NA | Class Name: HuksExceptionErrCode; API declaration: HUKS_ERR_CODE_INVALID_ARGUMENT = 12000018 Difference: HUKS_ERR_CODE_INVALID_ARGUMENT = 12000018 | api/@ohos.security.huks.d.ts |
| API added | NA | Class Name: HuksUserAuthType; API declaration: HUKS_USER_AUTH_TYPE_TUI_PIN = 1 << 5 Difference: HUKS_USER_AUTH_TYPE_TUI_PIN = 1 << 5 | api/@ohos.security.huks.d.ts |
| API added | NA | Class Name: huks; API declaration: export enum HuksKeyWrapType Difference: export enum HuksKeyWrapType | api/@ohos.security.huks.d.ts |
| API added | NA | Class Name: HuksKeyWrapType; API declaration: HUKS_KEY_WRAP_TYPE_HUK_BASED = 2 Difference: HUKS_KEY_WRAP_TYPE_HUK_BASED = 2 | api/@ohos.security.huks.d.ts |
