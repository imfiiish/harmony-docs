---
title: "Service Collaboration Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-servicecollaborationkit-7002
fileName: js-apidiff-servicecollaborationkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Service Collaboration Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace serviceInteraction Difference：declare namespace serviceInteraction | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：serviceInteraction； API declaration：enum TriggerType Difference：enum TriggerType | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：TriggerType； API declaration：KNOCK = 'knock' Difference：KNOCK = 'knock' | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：serviceInteraction； API declaration：interface CollaborationConfig Difference：interface CollaborationConfig | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：CollaborationConfig； API declaration：triggerType: TriggerType; Difference：triggerType: TriggerType; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：CollaborationConfig； API declaration：windowId: number; Difference：windowId: number; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：CollaborationConfig； API declaration：appLinking?: string; Difference：appLinking?: string; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：CollaborationConfig； API declaration：timeOut?: number; Difference：timeOut?: number; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：serviceInteraction； API declaration：class Connection Difference：class Connection | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：Connection； API declaration：connectId: number; Difference：connectId: number; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：Connection； API declaration：sendMessage(data: ArrayBuffer): Promise<void>; Difference：sendMessage(data: ArrayBuffer): Promise<void>; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：Connection； API declaration：disconnect(): Promise<void>; Difference：disconnect(): Promise<void>; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：serviceInteraction； API declaration：interface ServiceInteractionCallback Difference：interface ServiceInteractionCallback | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：ServiceInteractionCallback； API declaration：onDeviceConnect(connection: Connection): void; Difference：onDeviceConnect(connection: Connection): void; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：ServiceInteractionCallback； API declaration：onDeviceDisconnect(connection: Connection, retCode: number): void; Difference：onDeviceDisconnect(connection: Connection, retCode: number): void; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：ServiceInteractionCallback； API declaration：onMessageReceive(connection: Connection, data: ArrayBuffer): void; Difference：onMessageReceive(connection: Connection, data: ArrayBuffer): void; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：ServiceInteractionCallback； API declaration：onConnectFail(retCode: number): void; Difference：onConnectFail(retCode: number): void; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：serviceInteraction； API declaration：function onServiceInteraction(config: CollaborationConfig, callbacks: ServiceInteractionCallback): void; Difference：function onServiceInteraction(config: CollaborationConfig, callbacks: ServiceInteractionCallback): void; | api/@hms.collaboration.serviceInteraction.d.ts |
| API added | NA | Class Name：serviceInteraction； API declaration：function offServiceInteraction(config: CollaborationConfig, callbacks?: ServiceInteractionCallback): void; Difference：function offServiceInteraction(config: CollaborationConfig, callbacks?: ServiceInteractionCallback): void; | api/@hms.collaboration.serviceInteraction.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.collaboration.serviceInteraction.d.ts Difference：ServiceCollaborationKit | api/@hms.collaboration.serviceInteraction.d.ts |
