---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-telephonykit-6102
fileName: js-apidiff-telephonykit-6102
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta2"
updated: "2026-09-14 03:12:11"
---
# Telephony Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: vcard; API declaration: export enum VCardType Difference: export enum VCardType | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: VCardType; API declaration: VERSION_21 = 0 Difference: VERSION_21 = 0 | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: VCardType; API declaration: VERSION_30 = 1 Difference: VERSION_30 = 1 | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: VCardType; API declaration: VERSION_40 = 2 Difference: VERSION_40 = 2 | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: vcard; API declaration: export interface VCardBuilderOptions Difference: export interface VCardBuilderOptions | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: VCardBuilderOptions; API declaration: cardType?: VCardType; Difference: cardType?: VCardType; | api/@ohos.telephony.vcard.d.ts |
| API added | NA | Class Name: VCardBuilderOptions; API declaration: charset?: string; Difference: charset?: string; | api/@ohos.telephony.vcard.d.ts |
| Initial version changed | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, accountId: number, callback: AsyncCallback<void>): void; Difference: 11 | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, accountId: number, callback: AsyncCallback<void>): void; Difference: 23 | api/@ohos.telephony.vcard.d.ts |
| Initial version changed | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, accountId?: number): Promise<void>; Difference: 11 | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, accountId?: number): Promise<void>; Difference: 23 | api/@ohos.telephony.vcard.d.ts |
| Initial version changed | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, callback: AsyncCallback<void>): void; Difference: 11 | Class Name: vcard; API declaration: function importVCard(context: Context, filePath: string, callback: AsyncCallback<void>): void; Difference: 23 | api/@ohos.telephony.vcard.d.ts |
| Initial version changed | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, options: VCardBuilderOptions, callback: AsyncCallback<string>): void; Difference: 11 | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, options: VCardBuilderOptions, callback: AsyncCallback<string>): void; Difference: 23 | api/@ohos.telephony.vcard.d.ts |
| Initial version changed | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, options?: VCardBuilderOptions): Promise<string>; Difference: 11 | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, options?: VCardBuilderOptions): Promise<string>; Difference: 23 | api/@ohos.telephony.vcard.d.ts |
| Initial version changed | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, callback: AsyncCallback<string>): void; Difference: 11 | Class Name: vcard; API declaration: function exportVCard(context: Context, predicates: dataSharePredicates.DataSharePredicates, callback: AsyncCallback<string>): void; Difference: 23 | api/@ohos.telephony.vcard.d.ts |
