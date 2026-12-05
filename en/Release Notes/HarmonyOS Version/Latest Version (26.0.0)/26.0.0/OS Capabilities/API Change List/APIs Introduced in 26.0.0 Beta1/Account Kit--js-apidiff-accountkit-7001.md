---
title: "Account Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-accountkit-7001
fileName: js-apidiff-accountkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Account Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：AuthenticationController； API declaration：executeRequest(request: AuthenticationRequest, callback: AsyncCallback<AuthenticationResponse, Record<string, Object>>): void; Difference：NA | Class Name：AuthenticationController； API declaration：executeRequest(request: AuthenticationRequest, callback: AsyncCallback<AuthenticationResponse, Record<string, Object>>): void; Difference：12300002 | api/@hms.core.authentication.d.ts |
| Error code added | Class Name：AuthenticationController； API declaration：executeRequest(request: AuthenticationRequest): Promise<AuthenticationResponse>; Difference：NA | Class Name：AuthenticationController； API declaration：executeRequest(request: AuthenticationRequest): Promise<AuthenticationResponse>; Difference：12300002 | api/@hms.core.authentication.d.ts |
| API added | NA | Class Name：ExtraStyle； API declaration：canvasAnimationParams?: CanvasAnimationParams; Difference：canvasAnimationParams?: CanvasAnimationParams; | api/@hms.core.account.LoginComponent.d.ets |
| API added | NA | Class Name：loginComponentManager； API declaration：export interface CanvasAnimationParams Difference：export interface CanvasAnimationParams | api/@hms.core.account.LoginComponent.d.ets |
| API added | NA | Class Name：CanvasAnimationParams； API declaration：canvasRenderingContext: CanvasRenderingContext2D; Difference：canvasRenderingContext: CanvasRenderingContext2D; | api/@hms.core.account.LoginComponent.d.ets |
| API added | NA | Class Name：CanvasAnimationParams； API declaration：onReady: Callback<void>; Difference：onReady: Callback<void>; | api/@hms.core.account.LoginComponent.d.ets |
| API added | NA | Class Name：LoginWithHuaweiIDButtonController； API declaration：setLocale(locale: string): LoginWithHuaweiIDButtonController; Difference：setLocale(locale: string): LoginWithHuaweiIDButtonController; | api/@hms.core.account.LoginComponent.d.ets |
| Added Decorator | Class Name：LoginPanel； API declaration：params: loginComponentManager.LoginPanelParams; Difference：NA | Class Name：LoginPanel； API declaration：@Require params: loginComponentManager.LoginPanelParams; Difference：Require | api/@hms.core.account.LoginComponent.d.ets |
| Added Decorator | Class Name：LoginPanel； API declaration：controller: loginComponentManager.LoginPanelController; Difference：NA | Class Name：LoginPanel； API declaration：@Require controller: loginComponentManager.LoginPanelController; Difference：Require | api/@hms.core.account.LoginComponent.d.ets |
| Added Decorator | Class Name：LoginWithHuaweiIDButton； API declaration：params: loginComponentManager.LoginWithHuaweiIDButtonParams; Difference：NA | Class Name：LoginWithHuaweiIDButton； API declaration：@Require params: loginComponentManager.LoginWithHuaweiIDButtonParams; Difference：Require | api/@hms.core.account.LoginComponent.d.ets |
| Added Decorator | Class Name：LoginWithHuaweiIDButton； API declaration：controller: loginComponentManager.LoginWithHuaweiIDButtonController; Difference：NA | Class Name：LoginWithHuaweiIDButton； API declaration：@Require controller: loginComponentManager.LoginWithHuaweiIDButtonController; Difference：Require | api/@hms.core.account.LoginComponent.d.ets |
