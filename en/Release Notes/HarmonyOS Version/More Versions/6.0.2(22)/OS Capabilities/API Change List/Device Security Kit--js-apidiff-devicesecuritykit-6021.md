---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-6021
fileName: js-apidiff-devicesecuritykit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Device Security Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace superPrivacyMode Difference: declare namespace superPrivacyMode | api/@hms.security.superPrivacyMode.d.ts |
| API added | NA | Class Name: superPrivacyMode; API declaration: function getSuperPrivacyMode(): Promise<SuperPrivacyMode>; Difference: function getSuperPrivacyMode(): Promise<SuperPrivacyMode>; | api/@hms.security.superPrivacyMode.d.ts |
| API added | NA | Class Name: superPrivacyMode; API declaration: function on(type: 'superPrivacyModeChange', callback: Callback<SuperPrivacyMode>): void; Difference: function on(type: 'superPrivacyModeChange', callback: Callback<SuperPrivacyMode>): void; | api/@hms.security.superPrivacyMode.d.ts |
| API added | NA | Class Name: superPrivacyMode; API declaration: enum SuperPrivacyMode Difference: enum SuperPrivacyMode | api/@hms.security.superPrivacyMode.d.ts |
| API added | NA | Class Name: SuperPrivacyMode; API declaration: OFF = 0 Difference: OFF = 0 | api/@hms.security.superPrivacyMode.d.ts |
| API added | NA | Class Name: SuperPrivacyMode; API declaration: ON_WHEN_FOLDED = 1 Difference: ON_WHEN_FOLDED = 1 | api/@hms.security.superPrivacyMode.d.ts |
| API added | NA | Class Name: SuperPrivacyMode; API declaration: ALWAYS_ON = 2 Difference: ALWAYS_ON = 2 | api/@hms.security.superPrivacyMode.d.ts |
| API added | NA | Class Name: superPrivacyMode; API declaration: function off(type: 'superPrivacyModeChange', callback?: Callback<SuperPrivacyMode>): void; Difference: function off(type: 'superPrivacyModeChange', callback?: Callback<SuperPrivacyMode>): void; | api/@hms.security.superPrivacyMode.d.ts |
| API added | NA | Class Name: businessRiskIntelligentDetection; API declaration: interface SimulatedClickDetectionEnhancedRequest Difference: interface SimulatedClickDetectionEnhancedRequest | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| API added | NA | Class Name: SimulatedClickDetectionEnhancedRequest; API declaration: version?: number; Difference: version?: number; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| API added | NA | Class Name: SimulatedClickDetectionEnhancedRequest; API declaration: nonce: Uint8Array; Difference: nonce: Uint8Array; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| API added | NA | Class Name: SimulatedClickDetectionEnhancedRequest; API declaration: algorithm: SigningAlgorithm; Difference: algorithm: SigningAlgorithm; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| API added | NA | Class Name: businessRiskIntelligentDetection; API declaration: function detectSimulatedClickRiskEnhanced(params: SimulatedClickDetectionEnhancedRequest): Promise<string>; Difference: function detectSimulatedClickRiskEnhanced(params: SimulatedClickDetectionEnhancedRequest): Promise<string>; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.security.superPrivacyMode.d.ts Difference: DeviceSecurityKit | api/@hms.security.superPrivacyMode.d.ts |
