---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-7002
fileName: js-apidiff-performanceanalysiskit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Performance Analysis Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：hilog； API declaration：function setOutputType(type: OutputType): OutputType; Difference：function setOutputType(type: OutputType): OutputType; | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：hilog； API declaration：function setOutputTypeByDomainID(type: OutputType, domainIDs: Array<number>, isExclude: boolean): OutputType; Difference：function setOutputTypeByDomainID(type: OutputType, domainIDs: Array<number>, isExclude: boolean): OutputType; | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：hilog； API declaration：function getOutputType(): OutputType; Difference：function getOutputType(): OutputType; | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：hilog； API declaration：function getOutputDir(): string; Difference：function getOutputDir(): string; | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：hilog； API declaration：function clean(): void; Difference：function clean(): void; | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：hilog； API declaration：function flush(): void; Difference：function flush(): void; | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：hilog； API declaration：function getLogFile(latestSeconds: number): Array<string>; Difference：function getLogFile(latestSeconds: number): Array<string>; | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：hilog； API declaration：enum OutputType Difference：enum OutputType | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：OutputType； API declaration：DEFAULT = 0 Difference：DEFAULT = 0 | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：OutputType； API declaration：CONSOLE_ONLY = 0 Difference：CONSOLE_ONLY = 0 | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：OutputType； API declaration：PRIVATE_SANDBOX_ONLY = 1 Difference：PRIVATE_SANDBOX_ONLY = 1 | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：OutputType； API declaration：SHARE_SANDBOX_ONLY = 2 Difference：SHARE_SANDBOX_ONLY = 2 | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：OutputType； API declaration：PRIVATE_SANDBOX_WITH_CONSOLE = 3 Difference：PRIVATE_SANDBOX_WITH_CONSOLE = 3 | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：OutputType； API declaration：SHARE_SANDBOX_WITH_CONSOLE = 4 Difference：SHARE_SANDBOX_WITH_CONSOLE = 4 | api/@ohos.hilog.d.ts |
| API added | NA | Class Name：AppCrashPolicy； API declaration：collectMinidump?: boolean; Difference：collectMinidump?: boolean; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name：ResourceOverlimitPolicy； API declaration：useRefinedLogFileName?: boolean; Difference：useRefinedLogFileName?: boolean; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
