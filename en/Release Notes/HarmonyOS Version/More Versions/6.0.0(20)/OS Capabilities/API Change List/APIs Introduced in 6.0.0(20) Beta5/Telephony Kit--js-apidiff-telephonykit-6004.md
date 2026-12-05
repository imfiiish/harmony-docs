---
title: "Telephony Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-telephonykit-6004
fileName: js-apidiff-telephonykit-6004
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta5"
updated: "2026-09-14 03:12:11"
---
# Telephony Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: eSIM; API declaration: export interface AccessRule Difference: export interface AccessRule | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: AccessRule; API declaration: certificateHashHexStr: string; Difference: certificateHashHexStr: string; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: AccessRule; API declaration: packageName: string; Difference: packageName: string; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: AccessRule; API declaration: accessType: number; Difference: accessType: number; | api/@ohos.telephony.esim.d.ts |
| API added | NA | Class Name: sim; API declaration: function getSimLabel(slotId: number, callback: AsyncCallback<SimLabel>): void; Difference: function getSimLabel(slotId: number, callback: AsyncCallback<SimLabel>): void; | api/@ohos.telephony.sim.d.ts |
| API added | NA | Class Name: sim; API declaration: function getSimLabel(slotId: number): Promise<SimLabel>; Difference: function getSimLabel(slotId: number): Promise<SimLabel>; | api/@ohos.telephony.sim.d.ts |
| API added | NA | Class Name: sim; API declaration: function getSimLabelSync(slotId: number): SimLabel; Difference: function getSimLabelSync(slotId: number): SimLabel; | api/@ohos.telephony.sim.d.ts |
| API added | NA | Class Name: sim; API declaration: export enum SimType Difference: export enum SimType | api/@ohos.telephony.sim.d.ts |
| API added | NA | Class Name: SimType; API declaration: PSIM = 0 Difference: PSIM = 0 | api/@ohos.telephony.sim.d.ts |
| API added | NA | Class Name: SimType; API declaration: ESIM = 1 Difference: ESIM = 1 | api/@ohos.telephony.sim.d.ts |
| API added | NA | Class Name: sim; API declaration: export interface SimLabel Difference: export interface SimLabel | api/@ohos.telephony.sim.d.ts |
| API added | NA | Class Name: SimLabel; API declaration: simType: SimType; Difference: simType: SimType; | api/@ohos.telephony.sim.d.ts |
| API added | NA | Class Name: SimLabel; API declaration: index: number; Difference: index: number; | api/@ohos.telephony.sim.d.ts |
