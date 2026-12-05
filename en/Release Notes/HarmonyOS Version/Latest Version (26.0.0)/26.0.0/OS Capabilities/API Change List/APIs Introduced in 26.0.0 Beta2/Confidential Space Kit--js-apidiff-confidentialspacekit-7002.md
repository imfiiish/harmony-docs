---
title: "Confidential Space Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-confidentialspacekit-7002
fileName: js-apidiff-confidentialspacekit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Confidential Space Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace confidentialSpace Difference：declare namespace confidentialSpace | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：confidentialSpace； API declaration：interface DataAppErrorInfo Difference：interface DataAppErrorInfo | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：DataAppErrorInfo； API declaration：readonly dataAppErrorCode: number; Difference：readonly dataAppErrorCode: number; | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：confidentialSpace； API declaration：class DataAppHandle Difference：class DataAppHandle | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：DataAppHandle； API declaration：public stop(): void; Difference：public stop(): void; | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：DataAppHandle； API declaration：public sendData(data: Uint8Array): Promise<void>; Difference：public sendData(data: Uint8Array): Promise<void>; | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：DataAppHandle； API declaration：public onReceiveData(callback: Callback<Uint8Array>): void; Difference：public onReceiveData(callback: Callback<Uint8Array>): void; | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：DataAppHandle； API declaration：public offReceiveData(callback?: Callback<Uint8Array>): void; Difference：public offReceiveData(callback?: Callback<Uint8Array>): void; | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：DataAppHandle； API declaration：public onReceiveDataError(callback: ErrorCallback<BusinessError<DataAppErrorInfo>>): void; Difference：public onReceiveDataError(callback: ErrorCallback<BusinessError<DataAppErrorInfo>>): void; | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：DataAppHandle； API declaration：public offReceiveDataError(callback?: ErrorCallback<BusinessError<DataAppErrorInfo>>): void; Difference：public offReceiveDataError(callback?: ErrorCallback<BusinessError<DataAppErrorInfo>>): void; | api/@hms.security.confidentialSpace.d.ts |
| API added | NA | Class Name：confidentialSpace； API declaration：function runApp(appPath: string, argv: string[]): Promise<DataAppHandle>; Difference：function runApp(appPath: string, argv: string[]): Promise<DataAppHandle>; | api/@hms.security.confidentialSpace.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.security.confidentialSpace.d.ts Difference：ConfidentialSpaceKit | api/@hms.security.confidentialSpace.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：kits@kit.ConfidentialSpaceKit.d.ts Difference：ConfidentialSpaceKit | kits/@kit.ConfidentialSpaceKit.d.ts |
