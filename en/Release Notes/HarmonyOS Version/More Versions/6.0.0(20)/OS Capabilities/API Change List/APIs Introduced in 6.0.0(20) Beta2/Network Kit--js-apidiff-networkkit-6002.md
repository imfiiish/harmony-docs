---
title: "Network Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-networkkit-6002
fileName: js-apidiff-networkkit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:12"
---
# Network Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace eap Difference: declare namespace eap | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: function regCustomEapHandler(netType: number, eapCode: number, eapType: number, callback: Callback<EapData>): void; Difference: function regCustomEapHandler(netType: number, eapCode: number, eapType: number, callback: Callback<EapData>): void; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: function unregCustomEapHandler(netType: number, eapCode: number, eapType: number, callback: Callback<EapData>): void; Difference: function unregCustomEapHandler(netType: number, eapCode: number, eapType: number, callback: Callback<EapData>): void; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: function replyCustomEapData(result: CustomResult, data: EapData): void; Difference: function replyCustomEapData(result: CustomResult, data: EapData): void; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: function startEthEap(netId: number, profile: EthEapProfile): void; Difference: function startEthEap(netId: number, profile: EthEapProfile): void; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: function logOffEthEap(netId: number): void; Difference: function logOffEthEap(netId: number): void; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: interface EapData Difference: interface EapData | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapData; API declaration: msgId: number; Difference: msgId: number; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapData; API declaration: eapBuffer: Uint8Array; Difference: eapBuffer: Uint8Array; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapData; API declaration: bufferLen: number; Difference: bufferLen: number; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: enum CustomResult Difference: enum CustomResult | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: CustomResult; API declaration: RESULT_FAIL Difference: RESULT_FAIL | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: CustomResult; API declaration: RESULT_NEXT Difference: RESULT_NEXT | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: CustomResult; API declaration: RESULT_FINISH Difference: RESULT_FINISH | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: enum EapMethod Difference: enum EapMethod | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_NONE Difference: EAP_NONE | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_PEAP Difference: EAP_PEAP | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_TLS Difference: EAP_TLS | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_TTLS Difference: EAP_TTLS | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_PWD Difference: EAP_PWD | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_SIM Difference: EAP_SIM | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_AKA Difference: EAP_AKA | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_AKA_PRIME Difference: EAP_AKA_PRIME | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EapMethod; API declaration: EAP_UNAUTH_TLS Difference: EAP_UNAUTH_TLS | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: enum Phase2Method Difference: enum Phase2Method | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: Phase2Method; API declaration: PHASE2_NONE Difference: PHASE2_NONE | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: Phase2Method; API declaration: PHASE2_PAP Difference: PHASE2_PAP | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: Phase2Method; API declaration: PHASE2_MSCHAP Difference: PHASE2_MSCHAP | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: Phase2Method; API declaration: PHASE2_MSCHAPV2 Difference: PHASE2_MSCHAPV2 | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: Phase2Method; API declaration: PHASE2_GTC Difference: PHASE2_GTC | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: Phase2Method; API declaration: PHASE2_SIM Difference: PHASE2_SIM | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: Phase2Method; API declaration: PHASE2_AKA Difference: PHASE2_AKA | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: Phase2Method; API declaration: PHASE2_AKA_PRIME Difference: PHASE2_AKA_PRIME | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: eap; API declaration: interface EthEapProfile Difference: interface EthEapProfile | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: eapMethod: EapMethod; Difference: eapMethod: EapMethod; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: phase2Method: Phase2Method; Difference: phase2Method: Phase2Method; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: identity: string; Difference: identity: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: anonymousIdentity: string; Difference: anonymousIdentity: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: password: string; Difference: password: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: caCertAliases: string; Difference: caCertAliases: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: caPath: string; Difference: caPath: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: clientCertAliases: string; Difference: clientCertAliases: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: certEntry: Uint8Array; Difference: certEntry: Uint8Array; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: certPassword: string; Difference: certPassword: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: altSubjectMatch: string; Difference: altSubjectMatch: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: domainSuffixMatch: string; Difference: domainSuffixMatch: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: realm: string; Difference: realm: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: plmn: string; Difference: plmn: string; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: EthEapProfile; API declaration: eapSubId: number; Difference: eapSubId: number; | api/@ohos.net.eap.d.ts |
| API added | NA | Class Name: connection; API declaration: function setNetExtAttribute(netHandle: NetHandle, netExtAttribute: string): Promise<void>; Difference: function setNetExtAttribute(netHandle: NetHandle, netExtAttribute: string): Promise<void>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function setNetExtAttributeSync(netHandle: NetHandle, netExtAttribute: string): void; Difference: function setNetExtAttributeSync(netHandle: NetHandle, netExtAttribute: string): void; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function getNetExtAttribute(netHandle: NetHandle): Promise<string>; Difference: function getNetExtAttribute(netHandle: NetHandle): Promise<string>; | api/@ohos.net.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function getNetExtAttributeSync(netHandle: NetHandle): string; Difference: function getNetExtAttributeSync(netHandle: NetHandle): string; | api/@ohos.net.connection.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.net.eap.d.ts Difference: NetworkKit | api/@ohos.net.eap.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: WebSocketRequestOptions; API declaration: skipServerCertVerification?: boolean; Difference: skipServerCertVerification?: boolean; | api/@ohos.net.webSocket.d.ts |
