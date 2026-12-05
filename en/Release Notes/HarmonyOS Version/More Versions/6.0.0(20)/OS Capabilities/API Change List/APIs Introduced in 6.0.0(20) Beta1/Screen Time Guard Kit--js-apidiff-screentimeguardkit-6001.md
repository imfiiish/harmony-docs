---
title: "Screen Time Guard Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-screentimeguardkit-6001
fileName: js-apidiff-screentimeguardkit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:13"
---
# Screen Time Guard Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace appPicker Difference: declare namespace appPicker | api/@hms.utilityApplication.screenTimeGuard.appPicker.d.ts |
| API added | NA | Class Name: appPicker; API declaration: function startAppPicker(context: common.Context, appSelection: AppInfo): Promise<string[]>; Difference: function startAppPicker(context: common.Context, appSelection: AppInfo): Promise<string[]>; | api/@hms.utilityApplication.screenTimeGuard.appPicker.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace guardService Difference: declare namespace guardService | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: enum GuardServiceErrorCode Difference: enum GuardServiceErrorCode | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: INTERNAL_ERROR = 1019000001 Difference: INTERNAL_ERROR = 1019000001 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: USER_NOT_AUTHORIZED = 1019000002 Difference: USER_NOT_AUTHORIZED = 1019000002 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: USER_CANCELED = 1019000003 Difference: USER_CANCELED = 1019000003 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: STRATEGIES_EXCEED_LIMIT = 1019000004 Difference: STRATEGIES_EXCEED_LIMIT = 1019000004 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: STRATEGY_NAME_ALREADY_EXIST = 1019000005 Difference: STRATEGY_NAME_ALREADY_EXIST = 1019000005 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: NONEXISTENT_STRATEGY = 1019000006 Difference: NONEXISTENT_STRATEGY = 1019000006 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: STRATEGY_ALREADY_EXECUTED = 1019000007 Difference: STRATEGY_ALREADY_EXECUTED = 1019000007 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardServiceErrorCode; API declaration: STRATEGY_NOT_STARTED = 1019000008 Difference: STRATEGY_NOT_STARTED = 1019000008 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: enum RestrictionType Difference: enum RestrictionType | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: RestrictionType; API declaration: TRUSTLIST_TYPE = 1 Difference: TRUSTLIST_TYPE = 1 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: RestrictionType; API declaration: BLOCKLIST_TYPE = 2 Difference: BLOCKLIST_TYPE = 2 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: enum TimeStrategyType Difference: enum TimeStrategyType | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: TimeStrategyType; API declaration: START_END_TIME_TYPE = 1 Difference: START_END_TIME_TYPE = 1 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: TimeStrategyType; API declaration: TOTAL_DURATION_TYPE = 2 Difference: TOTAL_DURATION_TYPE = 2 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: enum AuthStatus Difference: enum AuthStatus | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: AuthStatus; API declaration: AUTH_INIT = -1 Difference: AUTH_INIT = -1 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: AuthStatus; API declaration: AUTH_GRANTED = 0 Difference: AUTH_GRANTED = 0 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: AuthStatus; API declaration: AUTH_DENIED = 1 Difference: AUTH_DENIED = 1 | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: interface AppInfo Difference: interface AppInfo | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: AppInfo; API declaration: appTokens: string[]; Difference: appTokens: string[]; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: interface TimeStrategy Difference: interface TimeStrategy | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: TimeStrategy; API declaration: type: TimeStrategyType; Difference: type: TimeStrategyType; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: TimeStrategy; API declaration: startTime?: string; Difference: startTime?: string; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: TimeStrategy; API declaration: endTime?: string; Difference: endTime?: string; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: TimeStrategy; API declaration: totalDuration?: number; Difference: totalDuration?: number; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: TimeStrategy; API declaration: repeat?: number[]; Difference: repeat?: number[]; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: interface GuardStrategy Difference: interface GuardStrategy | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardStrategy; API declaration: name: string; Difference: name: string; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardStrategy; API declaration: timeStrategy: TimeStrategy; Difference: timeStrategy: TimeStrategy; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardStrategy; API declaration: appInfo: AppInfo; Difference: appInfo: AppInfo; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: GuardStrategy; API declaration: appRestrictionType: RestrictionType; Difference: appRestrictionType: RestrictionType; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function requestUserAuth(context: common.UIAbilityContext): Promise<void>; Difference: function requestUserAuth(context: common.UIAbilityContext): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function revokeUserAuth(): Promise<void>; Difference: function revokeUserAuth(): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function getUserAuthStatus(): Promise<AuthStatus>; Difference: function getUserAuthStatus(): Promise<AuthStatus>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function addGuardStrategy(guardStrategy: GuardStrategy): Promise<void>; Difference: function addGuardStrategy(guardStrategy: GuardStrategy): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function updateGuardStrategy(strategyName: string, guardStrategy: GuardStrategy): Promise<void>; Difference: function updateGuardStrategy(strategyName: string, guardStrategy: GuardStrategy): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function queryGuardStrategies(): Promise<GuardStrategy[]>; Difference: function queryGuardStrategies(): Promise<GuardStrategy[]>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function removeGuardStrategy(strategyName: string): Promise<void>; Difference: function removeGuardStrategy(strategyName: string): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function startGuardStrategy(strategyName: string): Promise<void>; Difference: function startGuardStrategy(strategyName: string): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function stopGuardStrategy(strategyName: string): Promise<void>; Difference: function stopGuardStrategy(strategyName: string): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function setAppsRestriction(appInfo: AppInfo, restrictionType: RestrictionType): Promise<void>; Difference: function setAppsRestriction(appInfo: AppInfo, restrictionType: RestrictionType): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: guardService; API declaration: function releaseAppsRestriction(appInfo: AppInfo, restrictionType: RestrictionType): Promise<void>; Difference: function releaseAppsRestriction(appInfo: AppInfo, restrictionType: RestrictionType): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| API added | NA | Class Name: global; API declaration: export default class TimeGuardExtensionAbility Difference: export default class TimeGuardExtensionAbility | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility.d.ts |
| API added | NA | Class Name: TimeGuardExtensionAbility; API declaration: context: TimeGuardExtensionContext; Difference: context: TimeGuardExtensionContext; | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility.d.ts |
| API added | NA | Class Name: TimeGuardExtensionAbility; API declaration: onStart(strategyName: string): Promise<void>; Difference: onStart(strategyName: string): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility.d.ts |
| API added | NA | Class Name: TimeGuardExtensionAbility; API declaration: onStop(strategyName: string): Promise<void>; Difference: onStop(strategyName: string): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility.d.ts |
| API added | NA | Class Name: TimeGuardExtensionAbility; API declaration: onUserAuthSwitchOn(): Promise<void>; Difference: onUserAuthSwitchOn(): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility.d.ts |
| API added | NA | Class Name: TimeGuardExtensionAbility; API declaration: onUserAuthSwitchOff(): Promise<void>; Difference: onUserAuthSwitchOff(): Promise<void>; | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: export default class TimeGuardExtensionContext Difference: export default class TimeGuardExtensionContext | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionContext.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.utilityApplication.screenTimeGuard.appPicker.d.ts Difference: ScreenTimeGuardKit | api/@hms.utilityApplication.screenTimeGuard.appPicker.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.utilityApplication.screenTimeGuard.guardService.d.ts Difference: ScreenTimeGuardKit | api/@hms.utilityApplication.screenTimeGuard.guardService.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility.d.ts Difference: ScreenTimeGuardKit | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionContext.d.ts Difference: ScreenTimeGuardKit | api/@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionContext.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: kits@kit.ScreenTimeGuardKit.d.ts Difference: ScreenTimeGuardKit | kits/@kit.ScreenTimeGuardKit.d.ts |
