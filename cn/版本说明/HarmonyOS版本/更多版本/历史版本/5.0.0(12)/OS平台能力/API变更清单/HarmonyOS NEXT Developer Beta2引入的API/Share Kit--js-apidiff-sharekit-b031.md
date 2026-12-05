---
title: "Share Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-sharekit-b031
fileName: js-apidiff-sharekit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# Share Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：ShareController； API声明：on(event: 'dismiss', callback: () => void): void; 差异内容：NA | 类名：ShareController； API声明：on(event: 'dismiss', callback: () => void): void; 差异内容：401 | api/@hms.collaboration.systemShare.d.ts |
| 错误码变更 | 类名：ShareController； API声明：off(event: 'dismiss', callback: () => void): void; 差异内容：NA | 类名：ShareController； API声明：off(event: 'dismiss', callback: () => void): void; 差异内容：401 | api/@hms.collaboration.systemShare.d.ts |
| 错误码变更 | 类名：systemShare； API声明：function getSharedData(want: Want): Promise<SharedData>; 差异内容：1003703001 | 类名：systemShare； API声明：function getSharedData(want: Want): Promise<SharedData>; 差异内容：1003703001,401 | api/@hms.collaboration.systemShare.d.ts |
| 错误码变更 | 类名：systemShare； API声明：function getWant(data: SharedData, options?: ShareControllerOptions): Promise<Want>; 差异内容：1003703001 | 类名：systemShare； API声明：function getWant(data: SharedData, options?: ShareControllerOptions): Promise<Want>; 差异内容：1003703001,401 | api/@hms.collaboration.systemShare.d.ts |
| 错误码变更 | 类名：systemShare； API声明：function getContactInfo(want: Want): Promise<ContactInfo>; 差异内容：1003703001 | 类名：systemShare； API声明：function getContactInfo(want: Want): Promise<ContactInfo>; 差异内容：1003703001,401 | api/@hms.collaboration.systemShare.d.ts |
