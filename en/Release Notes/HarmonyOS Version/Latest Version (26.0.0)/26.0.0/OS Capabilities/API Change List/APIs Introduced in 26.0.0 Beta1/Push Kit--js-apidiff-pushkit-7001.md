---
title: "Push Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-pushkit-7001
fileName: js-apidiff-pushkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Push Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name：global； API declaration：export default class VoIPExtensionAbility Difference：NA | Class Name：global； API declaration：export default class VoIPExtensionAbility Difference：26.0.0 | api/@hms.core.push.VoIPExtensionAbility.d.ts |
| API deprecated version changed | Class Name：VoIPExtensionAbility； API declaration：context: VoIPExtensionContext; Difference：NA | Class Name：VoIPExtensionAbility； API declaration：context: VoIPExtensionContext; Difference：26.0.0 | api/@hms.core.push.VoIPExtensionAbility.d.ts |
| API deprecated version changed | Class Name：VoIPExtensionAbility； API declaration：onReceiveMessage(voipInfo: pushCommon.VoIPInfo): void; Difference：NA | Class Name：VoIPExtensionAbility； API declaration：onReceiveMessage(voipInfo: pushCommon.VoIPInfo): void; Difference：26.0.0 | api/@hms.core.push.VoIPExtensionAbility.d.ts |
| API deprecated version changed | Class Name：global； API declaration：export default class VoIPExtensionContext Difference：NA | Class Name：global； API declaration：export default class VoIPExtensionContext Difference：26.0.0 | api/@hms.core.push.VoIPExtensionContext.d.ts |
| API added | NA | Class Name：serviceNotification； API declaration：function querySubscribeNotificationSetting(): Promise<SubscribeNotificationSetting>; Difference：function querySubscribeNotificationSetting(): Promise<SubscribeNotificationSetting>; | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：serviceNotification； API declaration：export interface SubscribeNotificationSetting Difference：export interface SubscribeNotificationSetting | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：SubscribeNotificationSetting； API declaration：bundleName: string; Difference：bundleName: string; | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：SubscribeNotificationSetting； API declaration：enable?: boolean; Difference：enable?: boolean; | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：SubscribeNotificationSetting； API declaration：entitySettings?: Array<EntitySetting>; Difference：entitySettings?: Array<EntitySetting>; | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：serviceNotification； API declaration：export interface EntitySetting Difference：export interface EntitySetting | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：EntitySetting； API declaration：entityId: string; Difference：entityId: string; | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：EntitySetting； API declaration：entityName: string; Difference：entityName: string; | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：EntitySetting； API declaration：enable?: boolean; Difference：enable?: boolean; | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：EntitySetting； API declaration：entityType: EntityType; Difference：entityType: EntityType; | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：serviceNotification； API declaration：export enum EntityType Difference：export enum EntityType | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：EntityType； API declaration：ONCE = 0 Difference：ONCE = 0 | api/@hms.core.push.serviceNotification.d.ts |
| API added | NA | Class Name：EntityType； API declaration：PERIOD = 1 Difference：PERIOD = 1 | api/@hms.core.push.serviceNotification.d.ts |
