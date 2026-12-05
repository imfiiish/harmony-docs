---
title: "ArkData"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkdata-b060
fileName: js-apidiff-arkdata-b060
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta5引入的API"
updated: "2026-11-30 09:44:31"
---
# ArkData

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：unifiedDataChannel； API声明：function insertData(options: Options, data: UnifiedData, callback: AsyncCallback<string>): void; 差异内容：201,401 | 类名：unifiedDataChannel； API声明：function insertData(options: Options, data: UnifiedData, callback: AsyncCallback<string>): void; 差异内容：401 | api/@ohos.data.unifiedDataChannel.d.ts |
| 错误码变更 | 类名：unifiedDataChannel； API声明：function insertData(options: Options, data: UnifiedData): Promise<string>; 差异内容：201,401 | 类名：unifiedDataChannel； API声明：function insertData(options: Options, data: UnifiedData): Promise<string>; 差异内容：401 | api/@ohos.data.unifiedDataChannel.d.ts |
| 错误码变更 | 类名：unifiedDataChannel； API声明：function updateData(options: Options, data: UnifiedData, callback: AsyncCallback<void>): void; 差异内容：201,401 | 类名：unifiedDataChannel； API声明：function updateData(options: Options, data: UnifiedData, callback: AsyncCallback<void>): void; 差异内容：401 | api/@ohos.data.unifiedDataChannel.d.ts |
| 错误码变更 | 类名：unifiedDataChannel； API声明：function updateData(options: Options, data: UnifiedData): Promise<void>; 差异内容：201,401 | 类名：unifiedDataChannel； API声明：function updateData(options: Options, data: UnifiedData): Promise<void>; 差异内容：401 | api/@ohos.data.unifiedDataChannel.d.ts |
| 错误码变更 | 类名：unifiedDataChannel； API声明：function queryData(options: Options, callback: AsyncCallback<Array<UnifiedData>>): void; 差异内容：201,401 | 类名：unifiedDataChannel； API声明：function queryData(options: Options, callback: AsyncCallback<Array<UnifiedData>>): void; 差异内容：401 | api/@ohos.data.unifiedDataChannel.d.ts |
| 错误码变更 | 类名：unifiedDataChannel； API声明：function queryData(options: Options): Promise<Array<UnifiedData>>; 差异内容：201,401 | 类名：unifiedDataChannel； API声明：function queryData(options: Options): Promise<Array<UnifiedData>>; 差异内容：401 | api/@ohos.data.unifiedDataChannel.d.ts |
| 错误码变更 | 类名：unifiedDataChannel； API声明：function deleteData(options: Options, callback: AsyncCallback<Array<UnifiedData>>): void; 差异内容：201,401 | 类名：unifiedDataChannel； API声明：function deleteData(options: Options, callback: AsyncCallback<Array<UnifiedData>>): void; 差异内容：401 | api/@ohos.data.unifiedDataChannel.d.ts |
| 错误码变更 | 类名：unifiedDataChannel； API声明：function deleteData(options: Options): Promise<Array<UnifiedData>>; 差异内容：201,401 | 类名：unifiedDataChannel； API声明：function deleteData(options: Options): Promise<Array<UnifiedData>>; 差异内容：401 | api/@ohos.data.unifiedDataChannel.d.ts |
| 权限变更 | 类名：relationalStore； API声明： enum SubscribeType 差异内容：ohos.permission.DISTRIBUTED_DATASYNC | 类名：relationalStore； API声明： enum SubscribeType 差异内容：NA | api/@ohos.data.relationalStore.d.ts |
| 权限变更 | 类名：SubscribeType； API声明：SUBSCRIBE_TYPE_REMOTE = 0 差异内容：ohos.permission.DISTRIBUTED_DATASYNC | 类名：SubscribeType； API声明：SUBSCRIBE_TYPE_REMOTE = 0 差异内容：NA | api/@ohos.data.relationalStore.d.ts |
| 权限变更 | 类名：relationalStore； API声明： enum DistributedType 差异内容：ohos.permission.DISTRIBUTED_DATASYNC | 类名：relationalStore； API声明： enum DistributedType 差异内容：NA | api/@ohos.data.relationalStore.d.ts |
| 权限变更 | 类名：DistributedType； API声明：DISTRIBUTED_DEVICE 差异内容：ohos.permission.DISTRIBUTED_DATASYNC | 类名：DistributedType； API声明：DISTRIBUTED_DEVICE 差异内容：NA | api/@ohos.data.relationalStore.d.ts |
