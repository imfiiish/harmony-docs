---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-telephonykit-7003
fileName: js-apidiff-telephonykit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:05"
---
# Telephony Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name：data； API declaration：function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; Difference：ohos.permission.GET_NETWORK_INFO | Class Name：data； API declaration：function getCellularDataFlowType(callback: AsyncCallback<DataFlowType>): void; Difference：ohos.permission.GET_NETWORK_INFO [since 22] | api/@ohos.telephony.data.d.ts |
| Permission changed | Class Name：data； API declaration：function getCellularDataFlowType(): Promise<DataFlowType>; Difference：ohos.permission.GET_NETWORK_INFO | Class Name：data； API declaration：function getCellularDataFlowType(): Promise<DataFlowType>; Difference：ohos.permission.GET_NETWORK_INFO [since 22] | api/@ohos.telephony.data.d.ts |
| Permission changed | Class Name：data； API declaration：function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; Difference：ohos.permission.GET_NETWORK_INFO | Class Name：data； API declaration：function getCellularDataState(callback: AsyncCallback<DataConnectState>): void; Difference：ohos.permission.GET_NETWORK_INFO [since 22] | api/@ohos.telephony.data.d.ts |
| Permission changed | Class Name：data； API declaration：function getCellularDataState(): Promise<DataConnectState>; Difference：ohos.permission.GET_NETWORK_INFO | Class Name：data； API declaration：function getCellularDataState(): Promise<DataConnectState>; Difference：ohos.permission.GET_NETWORK_INFO [since 22] | api/@ohos.telephony.data.d.ts |
