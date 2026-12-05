---
title: "User Authentication Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-userauthenticationkit-b031
fileName: js-apidiff-userauthenticationkit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# User Authentication Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：userAuth； API声明：function getAvailableStatus(authType: UserAuthType, authTrustLevel: AuthTrustLevel): void; 差异内容：12500002,12500005,12500006,12500010,201,401 | 类名：userAuth； API声明：function getAvailableStatus(authType: UserAuthType, authTrustLevel: AuthTrustLevel): void; 差异内容：12500002,12500005,12500006,12500010,12500013,201,401 | api/@ohos.userIAM.userAuth.d.ts |
| 错误码变更 | 类名：UserAuthInstance； API声明：start(): void; 差异内容：12500001,12500002,12500003,12500004,12500005,12500006,12500007,12500009,12500010,12500011,201,401 | 类名：UserAuthInstance； API声明：start(): void; 差异内容：12500001,12500002,12500003,12500004,12500005,12500006,12500007,12500009,12500010,12500011,12500013,201,401 | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserAuthResultCode； API声明：PIN_EXPIRED = 12500013 差异内容：PIN_EXPIRED = 12500013 | api/@ohos.userIAM.userAuth.d.ts |
