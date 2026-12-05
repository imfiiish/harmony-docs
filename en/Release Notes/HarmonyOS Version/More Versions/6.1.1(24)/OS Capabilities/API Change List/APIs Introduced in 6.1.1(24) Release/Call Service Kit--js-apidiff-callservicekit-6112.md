---
title: "Call Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-callservicekit-6112
fileName: js-apidiff-callservicekit-6112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Release"
updated: "2026-09-14 03:12:10"
---
# Call Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: CallerInfoQueryExtensionAbility; API declaration: onQueryBusinessServiceData(phoneNumber: string): Promise<Array<BusinessServiceData>>; Difference: onQueryBusinessServiceData(phoneNumber: string): Promise<Array<BusinessServiceData>>; | api/@hms.telephony.CallerInfoQueryExtensionAbility.d.ts |
| API added | NA | Class Name: SwitchState; API declaration: isBusinessServiceDataEnabled: boolean; Difference: isBusinessServiceDataEnabled: boolean; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: numberIdentify; API declaration: export interface BusinessServiceData Difference: export interface BusinessServiceData | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: BusinessServiceData; API declaration: type: BusinessServiceType; Difference: type: BusinessServiceType; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: BusinessServiceData; API declaration: delivery?: DeliveryData; Difference: delivery?: DeliveryData; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: numberIdentify; API declaration: export enum BusinessServiceType Difference: export enum BusinessServiceType | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: BusinessServiceType; API declaration: DELIVERY = 0 Difference: DELIVERY = 0 | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: numberIdentify; API declaration: export interface DeliveryData Difference: export interface DeliveryData | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryData; API declaration: customerName: string; Difference: customerName: string; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryData; API declaration: deliveryNumber: string; Difference: deliveryNumber: string; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryData; API declaration: deliveryStatus: string; Difference: deliveryStatus: string; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryData; API declaration: deliveryStatusColor: DeliveryStatusColor; Difference: deliveryStatusColor: DeliveryStatusColor; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryData; API declaration: deliveryAddress: string; Difference: deliveryAddress: string; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryData; API declaration: deliveryTimeout: string; Difference: deliveryTimeout: string; | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: numberIdentify; API declaration: export enum DeliveryStatusColor Difference: export enum DeliveryStatusColor | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryStatusColor; API declaration: BLUE = 0 Difference: BLUE = 0 | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryStatusColor; API declaration: GREEN = 1 Difference: GREEN = 1 | api/@hms.telephony.numberIdentify.d.ts |
| API added | NA | Class Name: DeliveryStatusColor; API declaration: RED = 2 Difference: RED = 2 | api/@hms.telephony.numberIdentify.d.ts |
