---
title: "User Authentication Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-userauthenticationkit-26011
fileName: js-apidiff-userauthenticationkit-26011
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Beta1引入的API"
updated: "2026-11-30 09:44:42"
---
# User Authentication Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：userAuth； API声明：enum UserRecognitionStatus 差异内容：enum UserRecognitionStatus | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionStatus； API声明：UNCERTAIN = 0 差异内容：UNCERTAIN = 0 | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionStatus； API声明：MISMATCH = 1 差异内容：MISMATCH = 1 | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionStatus； API声明：MATCH = 2 差异内容：MATCH = 2 | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：userAuth； API声明：interface UserRecognitionResult 差异内容：interface UserRecognitionResult | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionResult； API声明：status: UserRecognitionStatus; 差异内容：status: UserRecognitionStatus; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionResult； API声明：userId: number; 差异内容：userId: number; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionResult； API声明：userInfo: string; 差异内容：userInfo: string; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionResult； API声明：authTrustLevel?: AuthTrustLevel; 差异内容：authTrustLevel?: AuthTrustLevel; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：userAuth； API声明：type UserRecognitionResultCallback = (result: UserRecognitionResult) => void; 差异内容：type UserRecognitionResultCallback = (result: UserRecognitionResult) => void; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：userAuth； API声明：interface UserRecognitionMgr 差异内容：interface UserRecognitionMgr | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionMgr； API声明：getUserRecognitionResult(): Promise<UserRecognitionResult>; 差异内容：getUserRecognitionResult(): Promise<UserRecognitionResult>; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionMgr； API声明：onUserRecognitionChange(callback: UserRecognitionResultCallback): void; 差异内容：onUserRecognitionChange(callback: UserRecognitionResultCallback): void; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：UserRecognitionMgr； API声明：offUserRecognitionChange(callback?: UserRecognitionResultCallback): void; 差异内容：offUserRecognitionChange(callback?: UserRecognitionResultCallback): void; | api/@ohos.userIAM.userAuth.d.ts |
| 新增API | NA | 类名：userAuth； API声明：function getUserRecognitionMgr(): UserRecognitionMgr \| null; 差异内容：function getUserRecognitionMgr(): UserRecognitionMgr \| null; | api/@ohos.userIAM.userAuth.d.ts |
