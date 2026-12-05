---
title: "Game Service Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-gameservicekit-b031
fileName: js-apidiff-gameservicekit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:38"
---
# Game Service Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：gamePlayer； API声明：function getLocalPlayer(context: common.UIAbilityContext): Promise<GSKLocalPlayer>; 差异内容：1002000001,1002000002,1002000003,1002000004,1002000005,1002000006,1002000011,1002000014,401 | 类名：gamePlayer； API声明：function getLocalPlayer(context: common.UIAbilityContext): Promise<GSKLocalPlayer>; 差异内容：1002000001,1002000002,1002000003,1002000004,1002000005,1002000006,1002000011,1002000014,1002000017,401 | api/@hms.core.gameservice.gameplayer.d.ts |
| 错误码变更 | 类名：gamePlayer； API声明：function getLocalPlayer(context: common.UIAbilityContext, callback: AsyncCallback<GSKLocalPlayer>): void; 差异内容：1002000001,1002000002,1002000003,1002000004,1002000005,1002000006,1002000011,1002000014,401 | 类名：gamePlayer； API声明：function getLocalPlayer(context: common.UIAbilityContext, callback: AsyncCallback<GSKLocalPlayer>): void; 差异内容：1002000001,1002000002,1002000003,1002000004,1002000005,1002000006,1002000011,1002000014,1002000017,401 | api/@hms.core.gameservice.gameplayer.d.ts |
| 错误码变更 | 类名：gamePlayer； API声明：function bindPlayer(context: common.UIAbilityContext, thirdOpenId: string, teamPlayerId: string): Promise<void>; 差异内容：1002000001,1002000002,1002000003,1002000005,1002000010,1002000011,1002000012,401 | 类名：gamePlayer； API声明：function bindPlayer(context: common.UIAbilityContext, thirdOpenId: string, teamPlayerId: string): Promise<void>; 差异内容：1002000001,1002000002,1002000003,1002000005,1002000010,1002000011,1002000012,1002000017,401 | api/@hms.core.gameservice.gameplayer.d.ts |
| 错误码变更 | 类名：gamePlayer； API声明：function unbindPlayer(context: common.UIAbilityContext, thirdOpenId: string, teamPlayerId: string): Promise<void>; 差异内容：1002000001,1002000002,1002000003,1002000005,1002000010,1002000011,1002000013,401 | 类名：gamePlayer； API声明：function unbindPlayer(context: common.UIAbilityContext, thirdOpenId: string, teamPlayerId: string): Promise<void>; 差异内容：1002000001,1002000002,1002000003,1002000005,1002000010,1002000011,1002000013,1002000017,401 | api/@hms.core.gameservice.gameplayer.d.ts |
| 错误码变更 | 类名：gamePlayer； API声明：function verifyLocalPlayer(context: common.UIAbilityContext, thirdUserInfo: ThirdUserInfo): Promise<void>; 差异内容：1002000001,1002000002,1002000003,1002000004,1002000005,1002000006,1002000008,1002000011,1002000015,401 | 类名：gamePlayer； API声明：function verifyLocalPlayer(context: common.UIAbilityContext, thirdUserInfo: ThirdUserInfo): Promise<void>; 差异内容：1002000001,1002000002,1002000003,1002000004,1002000005,1002000006,1002000008,1002000011,1002000015,1002000017,401 | api/@hms.core.gameservice.gameplayer.d.ts |
| 错误码变更 | 类名：gamePlayer； API声明：function unionLogin(context: common.UIAbilityContext, loginParam: UnionLoginParam): Promise<UnionLoginResult>; 差异内容：1002000001,1002000002,1002000003,1002000004,1002000005,1002000008,1002000011,1002000014,1002000016,401 | 类名：gamePlayer； API声明：function unionLogin(context: common.UIAbilityContext, loginParam: UnionLoginParam): Promise<UnionLoginResult>; 差异内容：1002000001,1002000002,1002000003,1002000004,1002000005,1002000008,1002000011,1002000014,1002000016,1002000017,401 | api/@hms.core.gameservice.gameplayer.d.ts |
| 新增API | NA | 类名：GameErrorCode； API声明：ILLEGAL_APPLICATION = 1002000017 差异内容：ILLEGAL_APPLICATION = 1002000017 | api/@hms.core.gameservice.gameplayer.d.ts |
