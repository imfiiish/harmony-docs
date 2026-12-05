---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-6021
fileName: js-apidiff-devicesecuritykit-6021
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.2(22) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:09"
---
# Device Security Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明：declare namespace superPrivacyMode 差异内容：declare namespace superPrivacyMode | api/@hms.security.superPrivacyMode.d.ts |
| 新增API | NA | 类名：superPrivacyMode； API声明：function getSuperPrivacyMode(): Promise<SuperPrivacyMode>; 差异内容：function getSuperPrivacyMode(): Promise<SuperPrivacyMode>; | api/@hms.security.superPrivacyMode.d.ts |
| 新增API | NA | 类名：superPrivacyMode； API声明：function on(type: 'superPrivacyModeChange', callback: Callback<SuperPrivacyMode>): void; 差异内容：function on(type: 'superPrivacyModeChange', callback: Callback<SuperPrivacyMode>): void; | api/@hms.security.superPrivacyMode.d.ts |
| 新增API | NA | 类名：superPrivacyMode； API声明：enum SuperPrivacyMode 差异内容：enum SuperPrivacyMode | api/@hms.security.superPrivacyMode.d.ts |
| 新增API | NA | 类名：SuperPrivacyMode； API声明：OFF = 0 差异内容：OFF = 0 | api/@hms.security.superPrivacyMode.d.ts |
| 新增API | NA | 类名：SuperPrivacyMode； API声明：ON_WHEN_FOLDED = 1 差异内容：ON_WHEN_FOLDED = 1 | api/@hms.security.superPrivacyMode.d.ts |
| 新增API | NA | 类名：SuperPrivacyMode； API声明：ALWAYS_ON = 2 差异内容：ALWAYS_ON = 2 | api/@hms.security.superPrivacyMode.d.ts |
| 新增API | NA | 类名：superPrivacyMode； API声明：function off(type: 'superPrivacyModeChange', callback?: Callback<SuperPrivacyMode>): void; 差异内容：function off(type: 'superPrivacyModeChange', callback?: Callback<SuperPrivacyMode>): void; | api/@hms.security.superPrivacyMode.d.ts |
| 新增API | NA | 类名：businessRiskIntelligentDetection； API声明：interface SimulatedClickDetectionEnhancedRequest 差异内容：interface SimulatedClickDetectionEnhancedRequest | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| 新增API | NA | 类名：SimulatedClickDetectionEnhancedRequest； API声明：version?: number; 差异内容：version?: number; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| 新增API | NA | 类名：SimulatedClickDetectionEnhancedRequest； API声明：nonce: Uint8Array; 差异内容：nonce: Uint8Array; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| 新增API | NA | 类名：SimulatedClickDetectionEnhancedRequest； API声明：algorithm: SigningAlgorithm; 差异内容：algorithm: SigningAlgorithm; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| 新增API | NA | 类名：businessRiskIntelligentDetection； API声明：function detectSimulatedClickRiskEnhanced(params: SimulatedClickDetectionEnhancedRequest): Promise<string>; 差异内容：function detectSimulatedClickRiskEnhanced(params: SimulatedClickDetectionEnhancedRequest): Promise<string>; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api@hms.security.superPrivacyMode.d.ts 差异内容：DeviceSecurityKit | api/@hms.security.superPrivacyMode.d.ts |
