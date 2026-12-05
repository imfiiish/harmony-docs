---
title: "User Authentication Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-userauthenticationkit-6003
fileName: js-apidiff-userauthenticationkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# User Authentication Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: userAuth; API declaration: enum UserAuthTipCode Difference: enum UserAuthTipCode | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: UserAuthTipCode; API declaration: COMPARE_FAILURE = 1 Difference: COMPARE_FAILURE = 1 | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: UserAuthTipCode; API declaration: TIMEOUT = 2 Difference: TIMEOUT = 2 | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: UserAuthTipCode; API declaration: TEMPORARILY_LOCKED = 3 Difference: TEMPORARILY_LOCKED = 3 | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: UserAuthTipCode; API declaration: PERMANENTLY_LOCKED = 4 Difference: PERMANENTLY_LOCKED = 4 | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: UserAuthTipCode; API declaration: WIDGET_LOADED = 5 Difference: WIDGET_LOADED = 5 | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: UserAuthTipCode; API declaration: WIDGET_RELEASED = 6 Difference: WIDGET_RELEASED = 6 | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: userAuth; API declaration: interface AuthTipInfo Difference: interface AuthTipInfo | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: AuthTipInfo; API declaration: tipType: UserAuthType; Difference: tipType: UserAuthType; | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: AuthTipInfo; API declaration: tipCode: UserAuthTipCode; Difference: tipCode: UserAuthTipCode; | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: userAuth; API declaration: type AuthTipCallback = (authTipInfo: AuthTipInfo) => void; Difference: type AuthTipCallback = (authTipInfo: AuthTipInfo) => void; | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: UserAuthResultCode; API declaration: INVALID_PARAMETERS = 12500008 Difference: INVALID_PARAMETERS = 12500008 | api/@ohos.userIAM.userAuth.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: UserAuthInstance; API declaration: on(type: 'authTip', callback: AuthTipCallback): void; Difference: on(type: 'authTip', callback: AuthTipCallback): void; | api/@ohos.userIAM.userAuth.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: UserAuthInstance; API declaration: off(type: 'authTip', callback?: AuthTipCallback): void; Difference: off(type: 'authTip', callback?: AuthTipCallback): void; | api/@ohos.userIAM.userAuth.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AuthParam; API declaration: skipLockedBiometricAuth?: boolean; Difference: skipLockedBiometricAuth?: boolean; | api/@ohos.userIAM.userAuth.d.ts |
