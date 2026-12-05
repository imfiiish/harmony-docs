---
title: "CrashFilters"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-crashfilters-0000002755131820
fileName: agc-help-report-api-data-crashfilters-0000002755131820
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Reports API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# CrashFilters

| **参数名称** | 必选(M)/可选(O) | **类型** | **参数说明** |
| --- | --- | --- | --- |
| appVersions | O | String[] | 应用版本列表 |
| osVersions | O | String[] | 操作系统版本列表 |
| deviceNames | O | String[] | 设备名称列表 |
| fingerprints | O | String[] | 指纹列表 |
| crashType | O | String[] | 崩溃类型列表，如CPP_CRASH、JS_ERROR；若不传则默认IN ('CPP_CRASH', 'JS_ERROR') |
