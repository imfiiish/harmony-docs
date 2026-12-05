---
title: "User Authentication Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-userauthenticationkit-6021
fileName: js-apidiff-userauthenticationkit-6021
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.2(22) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:09"
---
# User Authentication Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：userAuth； API声明：const PERMANENT_LOCKOUT_DURATION: number = 0x7fffffff; 差异内容：const PERMANENT_LOCKOUT_DURATION: number = 0x7fffffff; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：userAuth； API声明：interface AuthLockState 差异内容：interface AuthLockState | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：AuthLockState； API声明：isLocked: boolean; 差异内容：isLocked: boolean; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：AuthLockState； API声明：remainingAuthAttempts: number; 差异内容：remainingAuthAttempts: number; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：AuthLockState； API声明：lockoutDuration: number; 差异内容：lockoutDuration: number; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：userAuth； API声明：function getAuthLockState(authType: UserAuthType): Promise<AuthLockState>; 差异内容：function getAuthLockState(authType: UserAuthType): Promise<AuthLockState>; | api/@ohos.userIAM.userAuth.d.ts |
