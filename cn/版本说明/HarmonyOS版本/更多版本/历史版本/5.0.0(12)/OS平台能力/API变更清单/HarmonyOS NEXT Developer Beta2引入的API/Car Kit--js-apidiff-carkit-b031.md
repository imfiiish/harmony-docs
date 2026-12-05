---
title: "Car Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-carkit-b031
fileName: js-apidiff-carkit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:37"
---
# Car Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 函数变更 | 类名：SystemNavigationListener； API声明：onQueryNavigationInfo(query: QueryType, args: { [key: string]: object; }): Promise<ResultData>; 差异内容：args: { [key: string]: object; } | 类名：SystemNavigationListener； API声明：onQueryNavigationInfo(query: QueryType, args: Record<string, Object>): Promise<ResultData>; 差异内容：args: Record<string, Object> | api/@hms.carService.navigationInfoMgr.d.ts |
| 函数变更 | 类名：SystemNavigationListener； API声明：onReceiveNavigationCmd(command: CommandType, args: { [key: string]: object; }): Promise<ResultData>; 差异内容：args: { [key: string]: object; } | 类名：SystemNavigationListener； API声明：onReceiveNavigationCmd(command: CommandType, args: Record<string, Object>): Promise<ResultData>; 差异内容：args: Record<string, Object> | api/@hms.carService.navigationInfoMgr.d.ts |
