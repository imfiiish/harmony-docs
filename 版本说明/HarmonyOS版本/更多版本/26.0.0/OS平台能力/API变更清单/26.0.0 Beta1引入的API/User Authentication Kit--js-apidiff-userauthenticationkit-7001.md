---
title: "User Authentication Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-userauthenticationkit-7001
fileName: js-apidiff-userauthenticationkit-7001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta1引入的API"
updated: "2026-11-30 09:44:22"
---
# User Authentication Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：UserAuthInstance； API声明：start(): void; 差异内容：NA | 类名：UserAuthInstance； API声明：start(): void; 差异内容：12500001,12500004,12500007 | api/@ohos.userIAM.userAuth.d.ts |
| 权限变更 | 类名：UserAuthInstance； API声明：start(): void; 差异内容：ohos.permission.ACCESS_BIOMETRIC or ohos.permission.USER_AUTH_FROM_BACKGROUND | 类名：UserAuthInstance； API声明：start(): void; 差异内容：ohos.permission.ACCESS_BIOMETRIC or ohos.permission.USER_AUTH_FROM_BACKGROUND [since 20] | api/@ohos.userIAM.userAuth.d.ts |
