---
title: "User Authentication Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-userauthenticationkit-6021
fileName: js-apidiff-userauthenticationkit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# User Authentication Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: userAuth; API declaration: const PERMANENT_LOCKOUT_DURATION: number = 0x7fffffff; Difference: const PERMANENT_LOCKOUT_DURATION: number = 0x7fffffff; | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: userAuth; API declaration: interface AuthLockState Difference: interface AuthLockState | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: AuthLockState; API declaration: isLocked: boolean; Difference: isLocked: boolean; | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: AuthLockState; API declaration: remainingAuthAttempts: number; Difference: remainingAuthAttempts: number; | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: AuthLockState; API declaration: lockoutDuration: number; Difference: lockoutDuration: number; | api/@ohos.userIAM.userAuth.d.ts |
| API added | NA | Class Name: userAuth; API declaration: function getAuthLockState(authType: UserAuthType): Promise<AuthLockState>; Difference: function getAuthLockState(authType: UserAuthType): Promise<AuthLockState>; | api/@ohos.userIAM.userAuth.d.ts |
