---
title: "Account Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-accountkit-7002
fileName: js-apidiff-accountkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:04"
---
# Account Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace intimate Difference：declare namespace intimate | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：intimate； API declaration：enum IntimateErrorCode Difference：enum IntimateErrorCode | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimateErrorCode； API declaration：ACCOUNT_NOT_LOGGED_IN = 1026900001 Difference：ACCOUNT_NOT_LOGGED_IN = 1026900001 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimateErrorCode； API declaration：INTERNAL_ERROR = 1026900003 Difference：INTERNAL_ERROR = 1026900003 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimateErrorCode； API declaration：SERVER_ERROR = 1026900004 Difference：SERVER_ERROR = 1026900004 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimateErrorCode； API declaration：NETWORK_ERROR = 1026900005 Difference：NETWORK_ERROR = 1026900005 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimateErrorCode； API declaration：PARAMETER_ERROR = 1026900006 Difference：PARAMETER_ERROR = 1026900006 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimateErrorCode； API declaration：UNSUPPORTED_REGION = 1026900007 Difference：UNSUPPORTED_REGION = 1026900007 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimateErrorCode； API declaration：USER_CANCELED = 1026900008 Difference：USER_CANCELED = 1026900008 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimateErrorCode； API declaration：PERMISSION_CHECK_ERROR = 1026900009 Difference：PERMISSION_CHECK_ERROR = 1026900009 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：intimate； API declaration：enum IdType Difference：enum IdType | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IdType； API declaration：OPEN_ID = 1 Difference：OPEN_ID = 1 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IdType； API declaration：UNION_ID = 2 Difference：UNION_ID = 2 | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：intimate； API declaration：interface IntimatesSelectionRequest Difference：interface IntimatesSelectionRequest | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionRequest； API declaration：maxSelectionCount?: number; Difference：maxSelectionCount?: number; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionRequest； API declaration：onlySelectIntimateWithHuaweiID?: boolean; Difference：onlySelectIntimateWithHuaweiID?: boolean; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionRequest； API declaration：idType: IdType; Difference：idType: IdType; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionRequest； API declaration：idValue: string; Difference：idValue: string; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：intimate； API declaration：interface IntimatesSelectionResponse Difference：interface IntimatesSelectionResponse | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionResponse； API declaration：openID?: string; Difference：openID?: string; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionResponse； API declaration：unionID?: string; Difference：unionID?: string; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionResponse； API declaration：anonymousAccount?: string; Difference：anonymousAccount?: string; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionResponse； API declaration：avatarUri: string; Difference：avatarUri: string; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：IntimatesSelectionResponse； API declaration：nickname: string; Difference：nickname: string; | api/@hms.core.account.intimate.d.ts |
| API added | NA | Class Name：intimate； API declaration：function selectIntimates(context: common.Context, request: IntimatesSelectionRequest): Promise<IntimatesSelectionResponse[]>; Difference：function selectIntimates(context: common.Context, request: IntimatesSelectionRequest): Promise<IntimatesSelectionResponse[]>; | api/@hms.core.account.intimate.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.core.account.intimate.d.ts Difference：AccountKit | api/@hms.core.account.intimate.d.ts |
