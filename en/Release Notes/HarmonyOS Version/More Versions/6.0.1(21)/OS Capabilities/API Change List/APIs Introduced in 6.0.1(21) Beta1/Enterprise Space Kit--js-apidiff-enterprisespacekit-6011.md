---
title: "Enterprise Space Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-enterprisespacekit-6011
fileName: js-apidiff-enterprisespacekit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# Enterprise Space Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: spaceManager; API declaration: interface ProcessConfigInfo Difference: interface ProcessConfigInfo | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: ProcessConfigInfo; API declaration: processName: string; Difference: processName: string; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: ProcessConfigInfo; API declaration: disallowPaths: string[]; Difference: disallowPaths: string[]; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: enum UserDataEnum Difference: enum UserDataEnum | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: UserDataEnum; API declaration: ENTERPRISE = 0 Difference: ENTERPRISE = 0 | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: UserDataEnum; API declaration: PERSONAL = 1 Difference: PERSONAL = 1 | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function setRestrictedAccessBackgroundUserdata(userData: UserDataEnum, enable: boolean): Promise<void>; Difference: function setRestrictedAccessBackgroundUserdata(userData: UserDataEnum, enable: boolean): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function getRestrictedAccessBackgroundUserdataStatus(userData: UserDataEnum): Promise<boolean>; Difference: function getRestrictedAccessBackgroundUserdataStatus(userData: UserDataEnum): Promise<boolean>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function getRestrictedAccessBackgroundUserdataProcessList(userData: UserDataEnum): Promise<ProcessConfigInfo[]>; Difference: function getRestrictedAccessBackgroundUserdataProcessList(userData: UserDataEnum): Promise<ProcessConfigInfo[]>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function addRestrictedAccessBackgroundUserdataProcessList(userData: UserDataEnum, processName: string, disallowPaths?: string[]): Promise<void>; Difference: function addRestrictedAccessBackgroundUserdataProcessList(userData: UserDataEnum, processName: string, disallowPaths?: string[]): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
| API added | NA | Class Name: spaceManager; API declaration: function deleteRestrictedAccessBackgroundUserdataProcessList(userData: UserDataEnum, processName: string): Promise<void>; Difference: function deleteRestrictedAccessBackgroundUserdataProcessList(userData: UserDataEnum, processName: string): Promise<void>; | api/@hms.enterpriseSpaceService.spaceManager.d.ts |
