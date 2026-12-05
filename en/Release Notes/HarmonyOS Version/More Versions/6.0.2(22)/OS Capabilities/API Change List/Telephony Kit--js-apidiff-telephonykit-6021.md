---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-telephonykit-6021
fileName: js-apidiff-telephonykit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Telephony Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: data; API declaration: function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; Difference: NA | Class Name: data; API declaration: function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; Difference: 201 | api/@ohos.telephony.data.d.ts |
| Error code added | Class Name: data; API declaration: function getCellularDataFlowType(): Promise<DataFlowType>; Difference: NA | Class Name: data; API declaration: function getCellularDataFlowType(): Promise<DataFlowType>; Difference: 201 | api/@ohos.telephony.data.d.ts |
| Error code added | Class Name: data; API declaration: function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; Difference: NA | Class Name: data; API declaration: function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; Difference: 201 | api/@ohos.telephony.data.d.ts |
| Error code added | Class Name: data; API declaration: function getCellularDataState(): Promise<DataConnectState>; Difference: NA | Class Name: data; API declaration: function getCellularDataState(): Promise<DataConnectState>; Difference: 201 | api/@ohos.telephony.data.d.ts |
| Permission changed | Class Name: data; API declaration: function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; Difference: NA | Class Name: data; API declaration: function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; Difference: ohos.permission.GET_NETWORK_INFO | api/@ohos.telephony.data.d.ts |
| Permission changed | Class Name: data; API declaration: function getCellularDataFlowType(): Promise<DataFlowType>; Difference: NA | Class Name: data; API declaration: function getCellularDataFlowType(): Promise<DataFlowType>; Difference: ohos.permission.GET_NETWORK_INFO | api/@ohos.telephony.data.d.ts |
| Permission changed | Class Name: data; API declaration: function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; Difference: NA | Class Name: data; API declaration: function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; Difference: ohos.permission.GET_NETWORK_INFO | api/@ohos.telephony.data.d.ts |
| Permission changed | Class Name: data; API declaration: function getCellularDataState(): Promise<DataConnectState>; Difference: NA | Class Name: data; API declaration: function getCellularDataState(): Promise<DataConnectState>; Difference: ohos.permission.GET_NETWORK_INFO | api/@ohos.telephony.data.d.ts |
