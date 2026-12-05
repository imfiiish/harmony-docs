---
title: "Graphics Accelerate Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-graphicsacceleratekit-7002
fileName: js-apidiff-graphicsacceleratekit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# Graphics Accelerate Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace gameBuddyService Difference：declare namespace gameBuddyService | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：enum GameApplicationStatus Difference：enum GameApplicationStatus | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：GameApplicationStatus； API declaration：FOREGROUND = 1 Difference：FOREGROUND = 1 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：GameApplicationStatus； API declaration：BACKGROUND = 2 Difference：BACKGROUND = 2 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：GameApplicationStatus； API declaration：TERMINATED = 3 Difference：TERMINATED = 3 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：GameApplicationStatus； API declaration：BUDDY_TERMINATED = 4 Difference：BUDDY_TERMINATED = 4 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：interface AudioInfo Difference：interface AudioInfo | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：AudioInfo； API declaration：audioType: string; Difference：audioType: string; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：AudioInfo； API declaration：sampleRate: number; Difference：sampleRate: number; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：AudioInfo； API declaration：sampleBit: number; Difference：sampleBit: number; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：AudioInfo； API declaration：channel: number; Difference：channel: number; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：AudioInfo； API declaration：audioData: ArrayBuffer; Difference：audioData: ArrayBuffer; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：interface QueryMessage Difference：interface QueryMessage | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：QueryMessage； API declaration：audioInfo?: AudioInfo; Difference：audioInfo?: AudioInfo; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：enum MessageType Difference：enum MessageType | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：MessageType； API declaration：INFORMATION = 1 Difference：INFORMATION = 1 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：MessageType； API declaration：WARNING = 2 Difference：WARNING = 2 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：MessageType； API declaration：ERROR = 3 Difference：ERROR = 3 | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：interface AppStateMessage Difference：interface AppStateMessage | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：AppStateMessage； API declaration：type: MessageType; Difference：type: MessageType; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：AppStateMessage； API declaration：message: string; Difference：message: string; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：function setFloatWindowAvatar(avatar: image.PixelMap, avatarDescription?: string): Promise<void>; Difference：function setFloatWindowAvatar(avatar: image.PixelMap, avatarDescription?: string): Promise<void>; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：function onGameApplicationStatus(callback: Callback<GameApplicationStatus>): void; Difference：function onGameApplicationStatus(callback: Callback<GameApplicationStatus>): void; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：function offGameApplicationStatus(callback?: Callback<GameApplicationStatus>): void; Difference：function offGameApplicationStatus(callback?: Callback<GameApplicationStatus>): void; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：function onQueryMessage(callback: Callback<QueryMessage>): void; Difference：function onQueryMessage(callback: Callback<QueryMessage>): void; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：function offQueryMessage(callback?: Callback<QueryMessage>): void; Difference：function offQueryMessage(callback?: Callback<QueryMessage>): void; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：function onGameSnapshot(callback: Callback<number>): void; Difference：function onGameSnapshot(callback: Callback<number>): void; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：function offGameSnapshot(callback?: Callback<number>): void; Difference：function offGameSnapshot(callback?: Callback<number>): void; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：gameBuddyService； API declaration：function sendAppStateMessage(message: AppStateMessage): Promise<void>; Difference：function sendAppStateMessage(message: AppStateMessage): Promise<void>; | api/@hms.gameAcceleration.gameBuddyService.d.ts |
| API added | NA | Class Name：assetDownloadManager； API declaration：function isAssetDownloadSupported(): Promise<boolean>; Difference：function isAssetDownloadSupported(): Promise<boolean>; | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API deleted | Class Name：assetDownloadManager； API declaration：function isSupportAssetDownload(): Promise<number>; Difference：function isSupportAssetDownload(): Promise<number>; | NA | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.gameAcceleration.gameBuddyService.d.ts Difference：GraphicsAccelerateKit | api/@hms.gameAcceleration.gameBuddyService.d.ts |
