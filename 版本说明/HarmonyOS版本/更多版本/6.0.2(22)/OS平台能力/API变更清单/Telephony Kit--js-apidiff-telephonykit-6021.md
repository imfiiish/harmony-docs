---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-telephonykit-6021
fileName: js-apidiff-telephonykit-6021
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.2(22) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:09"
---
# Telephony Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：data； API声明：function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; 差异内容：NA | 类名：data； API声明：function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; 差异内容：201 | api/@ohos.telephony.data.d.ts |
| 新增错误码 | 类名：data； API声明：function getCellularDataFlowType(): Promise<DataFlowType>; 差异内容：NA | 类名：data； API声明：function getCellularDataFlowType(): Promise<DataFlowType>; 差异内容：201 | api/@ohos.telephony.data.d.ts |
| 新增错误码 | 类名：data； API声明：function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; 差异内容：NA | 类名：data； API声明：function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; 差异内容：201 | api/@ohos.telephony.data.d.ts |
| 新增错误码 | 类名：data； API声明：function getCellularDataState(): Promise<DataConnectState>; 差异内容：NA | 类名：data； API声明：function getCellularDataState(): Promise<DataConnectState>; 差异内容：201 | api/@ohos.telephony.data.d.ts |
| 权限变更 | 类名：data； API声明：function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; 差异内容：NA | 类名：data； API声明：function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; 差异内容：ohos.permission.GET_NETWORK_INFO | api/@ohos.telephony.data.d.ts |
| 权限变更 | 类名：data； API声明：function getCellularDataFlowType(): Promise<DataFlowType>; 差异内容：NA | 类名：data； API声明：function getCellularDataFlowType(): Promise<DataFlowType>; 差异内容：ohos.permission.GET_NETWORK_INFO | api/@ohos.telephony.data.d.ts |
| 权限变更 | 类名：data； API声明：function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; 差异内容：NA | 类名：data； API声明：function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; 差异内容：ohos.permission.GET_NETWORK_INFO | api/@ohos.telephony.data.d.ts |
| 权限变更 | 类名：data； API声明：function getCellularDataState(): Promise<DataConnectState>; 差异内容：NA | 类名：data； API声明：function getCellularDataState(): Promise<DataConnectState>; 差异内容：ohos.permission.GET_NETWORK_INFO | api/@ohos.telephony.data.d.ts |
