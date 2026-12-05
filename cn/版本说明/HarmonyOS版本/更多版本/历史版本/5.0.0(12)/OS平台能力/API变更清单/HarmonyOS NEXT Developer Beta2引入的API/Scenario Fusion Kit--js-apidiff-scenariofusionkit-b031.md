---
title: "Scenario Fusion Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-scenariofusionkit-b031
fileName: js-apidiff-scenariofusionkit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# Scenario Fusion Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：OpenType； API声明：REAL_NAME_AUTHENTICATION = 7 差异内容：REAL_NAME_AUTHENTICATION = 7 | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：OpenType； API声明：FACE_AUTHENTICATION = 8 差异内容：FACE_AUTHENTICATION = 8 | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：functionalButtonComponentManager； API声明： export interface RealNameAuthenticationResult 差异内容： export interface RealNameAuthenticationResult | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：RealNameAuthenticationResult； API声明：authCode?: string; 差异内容：authCode?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：RealNameAuthenticationResult； API声明：openID?: string; 差异内容：openID?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：functionalButtonComponentManager； API声明： export interface FaceAuthenticationResult 差异内容： export interface FaceAuthenticationResult | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：FaceAuthenticationResult； API声明：authCode?: string; 差异内容：authCode?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：FaceAuthenticationResult； API声明：openID?: string; 差异内容：openID?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：functionalButtonComponentManager； API声明： export interface FaceVerificationResult 差异内容： export interface FaceVerificationResult | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：FaceVerificationResult； API声明：facialRecognitionVerificationToken?: string; 差异内容：facialRecognitionVerificationToken?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：FaceVerificationResult； API声明：state?: string; 差异内容：state?: string; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：FunctionalButtonController； API声明：onRealNameAuthentication(callback: AsyncCallback<RealNameAuthenticationResult>): FunctionalButtonController; 差异内容：onRealNameAuthentication(callback: AsyncCallback<RealNameAuthenticationResult>): FunctionalButtonController; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：FunctionalButtonController； API声明：onFaceAuthentication(callback: AsyncCallback<FaceAuthenticationResult>): FunctionalButtonController; 差异内容：onFaceAuthentication(callback: AsyncCallback<FaceAuthenticationResult>): FunctionalButtonController; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| 新增API | NA | 类名：FunctionalButtonController； API声明：onFaceVerification(verifyToken: string, callback: AsyncCallback<FaceVerificationResult>): void; 差异内容：onFaceVerification(verifyToken: string, callback: AsyncCallback<FaceVerificationResult>): void; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
