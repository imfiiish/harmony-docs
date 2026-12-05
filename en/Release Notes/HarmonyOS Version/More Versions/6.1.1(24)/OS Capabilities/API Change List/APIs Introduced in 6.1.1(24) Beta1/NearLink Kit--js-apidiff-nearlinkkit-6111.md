---
title: "NearLink Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-nearlinkkit-6111
fileName: js-apidiff-nearlinkkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# NearLink Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace cdsm Difference: declare namespace cdsm | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: cdsm; API declaration: function createCdsmClient(address: string): CdsmClient; Difference: function createCdsmClient(address: string): CdsmClient; | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: cdsm; API declaration: interface CdsmClient Difference: interface CdsmClient | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: CdsmClient; API declaration: getCdsmInfo(): CdsmInfo; Difference: getCdsmInfo(): CdsmInfo; | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: CdsmClient; API declaration: onCdsmInfoChange(callback: Callback<CdsmInfo>): void; Difference: onCdsmInfoChange(callback: Callback<CdsmInfo>): void; | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: CdsmClient; API declaration: offCdsmInfoChange(callback?: Callback<CdsmInfo>): void; Difference: offCdsmInfoChange(callback?: Callback<CdsmInfo>): void; | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: cdsm; API declaration: interface CdsmInfo Difference: interface CdsmInfo | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: CdsmInfo; API declaration: members: Array<CdsmMemberInfo>; Difference: members: Array<CdsmMemberInfo>; | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: cdsm; API declaration: interface CdsmMemberInfo Difference: interface CdsmMemberInfo | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: CdsmMemberInfo; API declaration: address: string; Difference: address: string; | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: CdsmMemberInfo; API declaration: state: CdsmConnectionState; Difference: state: CdsmConnectionState; | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: cdsm; API declaration: enum CdsmConnectionState Difference: enum CdsmConnectionState | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: CdsmConnectionState; API declaration: DISCONNECTED = 0 Difference: DISCONNECTED = 0 | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: CdsmConnectionState; API declaration: CONNECTED = 1 Difference: CONNECTED = 1 | api/@hms.nearlink.cdsm.d.ts |
| API added | NA | Class Name: RemoteDevice; API declaration: getDeviceInformation(): DeviceInformation; Difference: getDeviceInformation(): DeviceInformation; | api/@hms.nearlink.remoteDevice.d.ts |
| API added | NA | Class Name: remoteDevice; API declaration: interface DeviceInformation Difference: interface DeviceInformation | api/@hms.nearlink.remoteDevice.d.ts |
| API added | NA | Class Name: DeviceInformation; API declaration: manufacturerData: string; Difference: manufacturerData: string; | api/@hms.nearlink.remoteDevice.d.ts |
| API added | NA | Class Name: DeviceInformation; API declaration: modelData: string; Difference: modelData: string; | api/@hms.nearlink.remoteDevice.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.nearlink.cdsm.d.ts Difference: NearLinkKit | api/@hms.nearlink.cdsm.d.ts |
