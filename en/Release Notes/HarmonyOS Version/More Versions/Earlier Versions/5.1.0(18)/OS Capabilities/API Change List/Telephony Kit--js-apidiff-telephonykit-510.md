---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-telephonykit-510
fileName: js-apidiff-telephonykit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Telephony Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace eSIM Difference: declare namespace eSIM | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: eSIM; API declaration: function isSupported(slotId: number): boolean; Difference: function isSupported(slotId: number): boolean; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: eSIM; API declaration: function addProfile(profile: DownloadableProfile): Promise<boolean>; Difference: function addProfile(profile: DownloadableProfile): Promise<boolean>; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: eSIM; API declaration: export interface DownloadableProfile Difference: export interface DownloadableProfile | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: DownloadableProfile; API declaration: activationCode: string; Difference: activationCode: string; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: DownloadableProfile; API declaration: confirmationCode?: string; Difference: confirmationCode?: string; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: DownloadableProfile; API declaration: carrierName?: string; Difference: carrierName?: string; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: DownloadableProfile; API declaration: accessRules?: Array<AccessRule>; Difference: accessRules?: Array<AccessRule>; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: radio; API declaration: function getRadioTechSync(slotId: number): NetworkRadioTech; Difference: function getRadioTechSync(slotId: number): NetworkRadioTech; | api/@ohos.telephony.radio.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.telephony.esim.d.ts Difference: TelephonyKit | api/@ohos.telephony.esim.d.ts |
