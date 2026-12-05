---
title: "Game Service Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-gameservicekit-6011
fileName: js-apidiff-gameservicekit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# Game Service Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: GameErrorCode; API declaration: NOT_MINI_GAME_ERROR = 1002000018 Difference: NOT_MINI_GAME_ERROR = 1002000018 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: PARAM_ERROR = 1002000019 Difference: PARAM_ERROR = 1002000019 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: USER_CANCELED = 1002000020 Difference: USER_CANCELED = 1002000020 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: CALLS_FREQUENT = 1002000021 Difference: CALLS_FREQUENT = 1002000021 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: PAY_PRODUCT_INVALID = 1002000050 Difference: PAY_PRODUCT_INVALID = 1002000050 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: PAY_PRODUCT_OWNED = 1002000051 Difference: PAY_PRODUCT_OWNED = 1002000051 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: PAY_PRODUCT_NOT_OWNED = 1002000052 Difference: PAY_PRODUCT_NOT_OWNED = 1002000052 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: PAY_PRODUCT_CONSUMED = 1002000053 Difference: PAY_PRODUCT_CONSUMED = 1002000053 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: PAY_ACCOUNT_REGION_UNSUPPORTED = 1002000054 Difference: PAY_ACCOUNT_REGION_UNSUPPORTED = 1002000054 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: GameErrorCode; API declaration: PAY_DEAL_REJECTED = 1002000056 Difference: PAY_DEAL_REJECTED = 1002000056 | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: gamePlayer; API declaration: interface MiniGameLoginParam Difference: interface MiniGameLoginParam | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: MiniGameLoginParam; API declaration: gameAppId: string; Difference: gameAppId: string; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: MiniGameLoginParam; API declaration: extraData?: string; Difference: extraData?: string; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: gamePlayer; API declaration: interface MiniGamePlayer Difference: interface MiniGamePlayer | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: MiniGamePlayer; API declaration: playerId: string; Difference: playerId: string; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: MiniGamePlayer; API declaration: playerLevel: number; Difference: playerLevel: number; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: MiniGamePlayer; API declaration: playerSign: string; Difference: playerSign: string; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: MiniGamePlayer; API declaration: signTs: string; Difference: signTs: string; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: MiniGamePlayer; API declaration: isAdult: boolean; Difference: isAdult: boolean; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: MiniGamePlayer; API declaration: extraData?: string; Difference: extraData?: string; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: gamePlayer; API declaration: function miniGameLogin(context: common.Context, loginParam: MiniGameLoginParam): Promise<MiniGamePlayer>; Difference: function miniGameLogin(context: common.Context, loginParam: MiniGameLoginParam): Promise<MiniGamePlayer>; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: gamePlayer; API declaration: function miniGamePay(context: common.Context, parameter: PurchaseParameter): Promise<CreatePurchaseResult>; Difference: function miniGamePay(context: common.Context, parameter: PurchaseParameter): Promise<CreatePurchaseResult>; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: gamePlayer; API declaration: function on(type: 'miniGameAddictionPrevented', callback: Callback<string>): void; Difference: function on(type: 'miniGameAddictionPrevented', callback: Callback<string>): void; | api/@hms.core.gameservice.gameplayer.d.ts |
| API added | NA | Class Name: gamePlayer; API declaration: function off(type: 'miniGameAddictionPrevented', callback?: Callback<string>): void; Difference: function off(type: 'miniGameAddictionPrevented', callback?: Callback<string>): void; | api/@hms.core.gameservice.gameplayer.d.ts |
