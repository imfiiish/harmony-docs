---
title: "NearLink Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-nearlinkkit-26011
fileName: js-apidiff-nearlinkkit-26011
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Beta1引入的API"
updated: "2026-11-30 09:44:42"
---
# NearLink Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 删除错误码 | 类名：advertising； API声明：function on(type: 'advertisingStateChange', callback: Callback<AdvertisingStateChangeInfo>): void; 差异内容：401 | 类名：advertising； API声明：function on(type: 'advertisingStateChange', callback: Callback<AdvertisingStateChangeInfo>): void; 差异内容：NA | api/@hms.nearlink.advertising.d.ts |
| 删除错误码 | 类名：advertising； API声明：function off(type: 'advertisingStateChange', callback?: Callback<AdvertisingStateChangeInfo>): void; 差异内容：401 | 类名：advertising； API声明：function off(type: 'advertisingStateChange', callback?: Callback<AdvertisingStateChangeInfo>): void; 差异内容：NA | api/@hms.nearlink.advertising.d.ts |
| 删除错误码 | 类名：dataTransfer； API声明：function on(type: 'connectionStateChanged', callback: Callback<ConnectionResult>): void; 差异内容：401 | 类名：dataTransfer； API声明：function on(type: 'connectionStateChanged', callback: Callback<ConnectionResult>): void; 差异内容：NA | api/@hms.nearlink.dataTransfer.d.ts |
| 删除错误码 | 类名：dataTransfer； API声明：function off(type: 'connectionStateChanged', callback?: Callback<ConnectionResult>): void; 差异内容：401 | 类名：dataTransfer； API声明：function off(type: 'connectionStateChanged', callback?: Callback<ConnectionResult>): void; 差异内容：NA | api/@hms.nearlink.dataTransfer.d.ts |
| 删除错误码 | 类名：dataTransfer； API声明：function on(type: 'readData', callback: Callback<DataParams>): void; 差异内容：401 | 类名：dataTransfer； API声明：function on(type: 'readData', callback: Callback<DataParams>): void; 差异内容：NA | api/@hms.nearlink.dataTransfer.d.ts |
| 删除错误码 | 类名：dataTransfer； API声明：function off(type: 'readData', callback?: Callback<DataParams>): void; 差异内容：401 | 类名：dataTransfer； API声明：function off(type: 'readData', callback?: Callback<DataParams>): void; 差异内容：NA | api/@hms.nearlink.dataTransfer.d.ts |
| 删除错误码 | 类名：manager； API声明：function on(type: 'stateChange', callback: Callback<NearlinkState>): void; 差异内容：401 | 类名：manager； API声明：function on(type: 'stateChange', callback: Callback<NearlinkState>): void; 差异内容：NA | api/@hms.nearlink.manager.d.ts |
| 删除错误码 | 类名：manager； API声明：function off(type: 'stateChange', callback?: Callback<NearlinkState>): void; 差异内容：401 | 类名：manager； API声明：function off(type: 'stateChange', callback?: Callback<NearlinkState>): void; 差异内容：NA | api/@hms.nearlink.manager.d.ts |
| 删除错误码 | 类名：manager； API声明：function on(type: 'pairingStateChange', callback: Callback<PairingStateParam>): void; 差异内容：401 | 类名：manager； API声明：function on(type: 'pairingStateChange', callback: Callback<PairingStateParam>): void; 差异内容：NA | api/@hms.nearlink.manager.d.ts |
| 删除错误码 | 类名：manager； API声明：function off(type: 'pairingStateChange', callback?: Callback<PairingStateParam>): void; 差异内容：401 | 类名：manager； API声明：function off(type: 'pairingStateChange', callback?: Callback<PairingStateParam>): void; 差异内容：NA | api/@hms.nearlink.manager.d.ts |
| 删除错误码 | 类名：manager； API声明：function on(type: 'connectionStateChange', callback: Callback<ConnectionStateParam>): void; 差异内容：401 | 类名：manager； API声明：function on(type: 'connectionStateChange', callback: Callback<ConnectionStateParam>): void; 差异内容：NA | api/@hms.nearlink.manager.d.ts |
| 删除错误码 | 类名：manager； API声明：function off(type: 'connectionStateChange', callback?: Callback<ConnectionStateParam>): void; 差异内容：401 | 类名：manager； API声明：function off(type: 'connectionStateChange', callback?: Callback<ConnectionStateParam>): void; 差异内容：NA | api/@hms.nearlink.manager.d.ts |
| 删除错误码 | 类名：manager； API声明：function on(type: 'acbStateChange', callback: Callback<AcbStateParam>): void; 差异内容：401 | 类名：manager； API声明：function on(type: 'acbStateChange', callback: Callback<AcbStateParam>): void; 差异内容：NA | api/@hms.nearlink.manager.d.ts |
| 删除错误码 | 类名：manager； API声明：function off(type: 'acbStateChange', callback?: Callback<AcbStateParam>): void; 差异内容：401 | 类名：manager； API声明：function off(type: 'acbStateChange', callback?: Callback<AcbStateParam>): void; 差异内容：NA | api/@hms.nearlink.manager.d.ts |
| 删除错误码 | 类名：scan； API声明：function on(type: 'deviceFound', callback: Callback<Array<ScanResults>>): void; 差异内容：401 | 类名：scan； API声明：function on(type: 'deviceFound', callback: Callback<Array<ScanResults>>): void; 差异内容：NA | api/@hms.nearlink.scan.d.ts |
| 删除错误码 | 类名：scan； API声明：function off(type: 'deviceFound', callback?: Callback<Array<ScanResults>>): void; 差异内容：401 | 类名：scan； API声明：function off(type: 'deviceFound', callback?: Callback<Array<ScanResults>>): void; 差异内容：NA | api/@hms.nearlink.scan.d.ts |
| 删除错误码 | 类名：Client； API声明：on(type: 'propertyChange', callback: Callback<Property>): void; 差异内容：401 | 类名：Client； API声明：on(type: 'propertyChange', callback: Callback<Property>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Client； API声明：off(type: 'propertyChange', callback?: Callback<Property>): void; 差异内容：401 | 类名：Client； API声明：off(type: 'propertyChange', callback?: Callback<Property>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Client； API声明：on(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void; 差异内容：401 | 类名：Client； API声明：on(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Client； API声明：off(type: 'connectionStateChange', callback?: Callback<ConnectionChangeState>): void; 差异内容：401 | 类名：Client； API声明：off(type: 'connectionStateChange', callback?: Callback<ConnectionChangeState>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Client； API声明：on(type: 'mtuChange', callback: Callback<number>): void; 差异内容：401 | 类名：Client； API声明：on(type: 'mtuChange', callback: Callback<number>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Client； API声明：off(type: 'mtuChange', callback?: Callback<number>): void; 差异内容：401 | 类名：Client； API声明：off(type: 'mtuChange', callback?: Callback<number>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Server； API声明：on(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void; 差异内容：401 | 类名：Server； API声明：on(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Server； API声明：off(type: 'connectionStateChange', callback?: Callback<ConnectionChangeState>): void; 差异内容：401 | 类名：Server； API声明：off(type: 'connectionStateChange', callback?: Callback<ConnectionChangeState>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Server； API声明：on(type: 'propertyRead', callback: Callback<PropertyReadRequest>): void; 差异内容：401 | 类名：Server； API声明：on(type: 'propertyRead', callback: Callback<PropertyReadRequest>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Server； API声明：off(type: 'propertyRead', callback?: Callback<PropertyReadRequest>): void; 差异内容：401 | 类名：Server； API声明：off(type: 'propertyRead', callback?: Callback<PropertyReadRequest>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Server； API声明：on(type: 'propertyWrite', callback: Callback<PropertyWriteRequest>): void; 差异内容：401 | 类名：Server； API声明：on(type: 'propertyWrite', callback: Callback<PropertyWriteRequest>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Server； API声明：off(type: 'propertyWrite', callback?: Callback<PropertyWriteRequest>): void; 差异内容：401 | 类名：Server； API声明：off(type: 'propertyWrite', callback?: Callback<PropertyWriteRequest>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Server； API声明：on(type: 'mtuChange', callback: Callback<number>): void; 差异内容：401 | 类名：Server； API声明：on(type: 'mtuChange', callback: Callback<number>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
| 删除错误码 | 类名：Server； API声明：off(type: 'mtuChange', callback?: Callback<number>): void; 差异内容：401 | 类名：Server； API声明：off(type: 'mtuChange', callback?: Callback<number>): void; 差异内容：NA | api/@hms.nearlink.ssap.d.ts |
