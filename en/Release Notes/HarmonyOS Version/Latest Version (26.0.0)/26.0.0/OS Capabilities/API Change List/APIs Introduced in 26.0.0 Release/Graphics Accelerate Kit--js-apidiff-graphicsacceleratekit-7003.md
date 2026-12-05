---
title: "Graphics Accelerate Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-graphicsacceleratekit-7003
fileName: js-apidiff-graphicsacceleratekit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:05"
---
# Graphics Accelerate Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：gameBuddyService； API declaration：function onGameApplicationStatus(callback: Callback<GameApplicationStatus>): void; Difference：NA | Class Name：gameBuddyService； API declaration：function onGameApplicationStatus(callback: Callback<GameApplicationStatusInfo>): void; Difference：1009503001 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| Error code added | Class Name：gameBuddyService； API declaration：function onGameSnapshot(callback: Callback<number>): void; Difference：NA | Class Name：gameBuddyService； API declaration：function onGameSnapshot(callback: Callback<number>): void; Difference：1009503001 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：interface GameApplicationStatusInfo Difference：interface GameApplicationStatusInfo | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：GameApplicationStatusInfo； API declaration：gameBundle: string; Difference：gameBundle: string; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：GameApplicationStatusInfo； API declaration：status: GameApplicationStatus; Difference：status: GameApplicationStatus; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：gameBuddyService； API declaration：interface AudioInfo Difference：interface AudioInfo | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：AudioInfo； API declaration：audioType: string; Difference：audioType: string; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：AudioInfo； API declaration：sampleRate: number; Difference：sampleRate: number; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：AudioInfo； API declaration：sampleBit: number; Difference：sampleBit: number; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：AudioInfo； API declaration：channel: number; Difference：channel: number; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：AudioInfo； API declaration：audioData: ArrayBuffer; Difference：audioData: ArrayBuffer; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：gameBuddyService； API declaration：interface QueryMessage Difference：interface QueryMessage | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：QueryMessage； API declaration：audioInfo?: AudioInfo; Difference：audioInfo?: AudioInfo; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：gameBuddyService； API declaration：enum MessageType Difference：enum MessageType | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：MessageType； API declaration：INFORMATION = 1 Difference：INFORMATION = 1 | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：MessageType； API declaration：WARNING = 2 Difference：WARNING = 2 | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：MessageType； API declaration：ERROR = 3 Difference：ERROR = 3 | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：gameBuddyService； API declaration：interface AppStateMessage Difference：interface AppStateMessage | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：AppStateMessage； API declaration：type: MessageType; Difference：type: MessageType; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：AppStateMessage； API declaration：message: string; Difference：message: string; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：gameBuddyService； API declaration：function setFloatWindowAvatar(avatar: image.PixelMap, avatarDescription?: string): Promise<void>; Difference：function setFloatWindowAvatar(avatar: image.PixelMap, avatarDescription?: string): Promise<void>; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：gameBuddyService； API declaration：function onQueryMessage(callback: Callback<QueryMessage>): void; Difference：function onQueryMessage(callback: Callback<QueryMessage>): void; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：gameBuddyService； API declaration：function offQueryMessage(callback?: Callback<QueryMessage>): void; Difference：function offQueryMessage(callback?: Callback<QueryMessage>): void; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API deleted | Class Name：gameBuddyService； API declaration：function sendAppStateMessage(message: AppStateMessage): Promise<void>; Difference：function sendAppStateMessage(message: AppStateMessage): Promise<void>; | NA | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| Function changed | Class Name：gameBuddyService； API declaration：function onGameApplicationStatus(callback: Callback<GameApplicationStatus>): void; Difference：callback: Callback<GameApplicationStatus> | Class Name：gameBuddyService； API declaration：function onGameApplicationStatus(callback: Callback<GameApplicationStatusInfo>): void; Difference：callback: Callback<GameApplicationStatusInfo> | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| Function changed | Class Name：gameBuddyService； API declaration：function offGameApplicationStatus(callback?: Callback<GameApplicationStatus>): void; Difference：callback?: Callback<GameApplicationStatus> | Class Name：gameBuddyService； API declaration：function offGameApplicationStatus(callback?: Callback<GameApplicationStatusInfo>): void; Difference：callback?: Callback<GameApplicationStatusInfo> | api/@hms.gameAcceleration.gameBuddyService.d.ts |
