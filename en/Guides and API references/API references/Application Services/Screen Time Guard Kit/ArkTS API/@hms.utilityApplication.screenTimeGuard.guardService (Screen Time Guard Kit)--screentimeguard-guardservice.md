---
title: "@hms.utilityApplication.screenTimeGuard.guardService (Screen Time Guard Kit)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice
fileName: screentimeguard-guardservice
lang: en
section: "Guides and API references > API references > Application Services > Screen Time Guard Kit > ArkTS API"
updated: "2026-12-02 11:54:55"
---
# @hms.utilityApplication.screenTimeGuard.guardService (Screen Time Guard Kit)

#### Module Overview

As a core module of Screen Time Guard Kit, the guard service module provides user authorization management and app access management capabilities. You can integrate this kit to your app to manage the screen time of other apps (managed apps).

With this module, you can implement the following capabilities:

- User authorization management: Request or revoke authorization, and query the authorization status.
- Guard strategy management: Create, update, query, delete, start, or stop the guard strategy to manage the screen time of specified apps within a specific time range. For example, users can restrict an app to be used only within a certain period of time in a day and limit the total usage duration.
- Direct app restriction: Immediately restrict the use of the managed apps until the restriction is removed by the screen time guard app. It is applicable to simple restriction scenarios where the restriction needs to take effect immediately.

#### User Authorization Management

The user authorization management capability allows users to grant authorization to the screen time guard app. App authorization is a prerequisite for using all capabilities of this kit. For privacy protection purposes, a screen time guard app must obtain explicit authorization from the user before using the management capabilities provided by this kit.

You can use [requestUserAuth](#requestuserauth) to request the user to grant authorization and [getUserAuthStatus](#getuserauthstatus) to query the current authorization status. If the permissions are no longer needed, the screen time guard app can proactively call [revokeUserAuth](#revokeuserauth) to revoke the authorization.

```
// Pseudocode for the calling logic.
guardService.requestUserAuth(this.getUIContext().getHostContext() as common.UIAbilityContext); // Request user authorization.
guardService.getUserAuthStatus(); // Query the authorization status.
... // If authorized, you can call the related APIs of Screen Time Guard Kit.
guardService.revokeUserAuth(); // Revoke authorization.
... // Once the authorization is revoked, the related APIs of Screen Time Guard Kit cannot be used.
```

#### App Access Management

The app access management capability restricts users from accessing specified apps, which means users cannot open the restricted apps. Currently, access restriction can be implemented in two ways:

- By strategy
  In this way, access to apps is restricted using strategies, specifying when and which apps are subject to access restrictions. [GuardStrategy](#guardstrategy), a core parameter of related APIs, represents a specific strategy object and consists of the strategy name, time strategy, app information, and restriction type.
  - TimeStrategy: time strategy, which represents different forms of available screen time. It consists of the time strategy type parameter and parameters corresponding to each type. Currently, three time strategy types are supported to accommodate different guard scenarios:
    - Start and end time strategy: By setting the start time and end time, the access to apps can be restricted within this time period. This strategy is applicable to the scenario where access control is required within a fixed time period.
    - Total duration strategy: A total duration can be specified to restrict the access to apps within this duration. This strategy is applicable to the scenario where the screen time needs to be limited.
    - Shared duration strategy: A time quota can be set to allow apps to jointly consume it. Once the time quota is exhausted, access to these apps is restricted. This strategy is applicable to the scenario where multiple apps share a time quota.
  - AppInfo: app information, which consists of a group of tokens corresponding to the apps. A token is used as the unique identifier of a managed app during API calls. The token does not contain the app information, such as the bundle name and app name, so as to guarantee user data privacy and security. The specific token can be obtained through startAppPicker in the app selection module.
  - RestrictionType: restriction type, which is used to specify the scope of managed apps. You can specify whether the strategy takes effect for the apps specified in AppInfo or for the apps not in AppInfo.
  To implement screen time guard by strategy, you need to instantiate a guard strategy object. The following code snippet describes how to configure a guard strategy to implement screen time management.
  ```
  // Pseudocode for the calling logic.
  guardService.addGuardStrategy(guardStrategy); // Add a guard strategy, which can be started.
  guardService.startGuardStrategy(guardStrategy.name); // Start the guard strategy.
  guardService.stopGuardStrategy(guardStrategy.name);  // Stop the guard strategy.
  guardService.removeGuardStrategy(guardStrategy.name); // Delete the guard strategy. Once deleted, the strategy cannot be started anymore.
  ```
- Direct mode
  In this mode, access to a specified app is directly restricted. A screen time guard app calls the [setAppsRestriction](#setappsrestriction) API to restrict access to a specified app. The setting takes effect immediately. The restriction can be removed via the [releaseAppsRestriction](#releaseappsrestriction) API.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { guardService } from '@kit.ScreenTimeGuardKit';
```

#### GuardServiceErrorCode

This enumeration defines all specific error codes of Screen Time Guard Kit. Unlike universal error codes, these are triggered by only APIs of this Kit. You can refer to this enumeration to handle different errors.

**Model restriction:** This enumeration can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| INTERNAL_ERROR | [1019000001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000001-internal-error) | Internal error. |
| USER_NOT_AUTHORIZED | [1019000002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000002-user-authorization-not-granted) | User authorization not granted. |
| USER_CANCELED | [1019000003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000003-operation-canceled-by-user) | The user canceled the operation. |
| STRATEGIES_EXCEED_LIMIT | [1019000004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000004-strategy-count-exceeds-maximum) | The number of strategies exceeds the maximum. |
| STRATEGY_NAME_ALREADY_EXIST | [1019000005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000005-duplicate-strategy-name) | Duplicate strategy name. |
| NONEXISTENT_STRATEGY | [1019000006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000006-strategy-does-not-exist) | The strategy does not exist. |
| STRATEGY_ALREADY_EXECUTED | [1019000007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000007-duplicate-strategy-execution) | Duplicate strategy execution. |
| STRATEGY_NOT_STARTED | [1019000008](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000008-strategy-not-executed) | The strategy is not executed. |
| INVALID_PARAM | [1019000009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000009-parameter-check-failed) | Invalid parameters. **Since:** 6.0.2(22) |
| SYSCAP_UNSUPPORTED_DEVICE | [1019000010](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000010-api-not-supported-on-the-device) | The device does not support the API. **Since:** 6.1.1(24) |
| SYSCAP_UNSUPPORTED_STRATEGY_TYPE | [1019000011](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard#section1019000011-strategy-type-not-supported) | The strategy type is not supported. **Since**: 26.0.0 |

#### requestUserAuth

requestUserAuth(context: common.UIAbilityContext): Promise<void>

Requests user authorization. After the user grants the authorization, the screen time guard app can access all APIs of Screen Time Guard Kit. After this API is called, the system displays a semi-modal page for authorization, allowing the user to choose whether to grant permissions to the screen time guard app. After user authorization is obtained through this API, the screen time guard app cannot be uninstalled when its strategies are in effect. To uninstall the app, call the [requestUserAuth](#requestuserauth-1) API with the [appConfig](#appconfig) parameter. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) context. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function requestUserAuth can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { guardService } from '@kit.ScreenTimeGuardKit';

@Entry
@Component
struct TestPage {
  build() {
    Column() {
      Button('TestRequestUserAuth')
        .onClick(() => {
            // Obtain UIAbilityContext.
            const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            guardService.requestUserAuth(context)
               .then(() => {
                  console.info('requestUserAuth invoke success');
               });
        })
    }
  }
}
```

#### requestUserAuth

requestUserAuth(context: common.UIAbilityContext, appConfig: AppConfig): Promise<void>

Requests user authorization and configures whether the screen time guard app can be uninstalled while its guard strategies are in effect. After the user grants the authorization, the screen time guard app can access all APIs of Screen Time Guard Kit. After this API is called, the system displays a semi-modal page for authorization, allowing the user to choose whether to grant permissions to the screen time guard app. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.1.1(24)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) context. |
| appConfig | [AppConfig](#appconfig) | Yes | App configuration information. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000009 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 1019000010 | Capability is not supported on current device. function requestUserAuth can not work correctly due to limited device capabilities. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { guardService } from '@kit.ScreenTimeGuardKit';

@Entry
@Component
struct TestPage {
  build() {
    Column() {
      Button('TestRequestUserAuthWithAppConfig')
         .onClick(() => {
            // Set whether the app supports uninstallation.
            const appConfig:guardService.AppConfig = {
               isSupportAppUninstall: true // Set whether the app can be uninstalled while its guard strategies are in effect.
            };
            // Obtain UIAbilityContext.
            const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            guardService.requestUserAuth(context, appConfig)
               .then(() => {
                  console.info('requestUserAuth invoke success');
               });
         })
    }
  }
}
```

#### AppConfig

App configuration information, which is used to configure whether a screen time guard app can be uninstalled while its guard strategies are in effect. This information is used when [requestUserAuth](#requestuserauth-1) is called.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.1.1(24)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| isSupportAppUninstall | boolean | No | No | Indicates whether the app can be uninstalled while its guard strategies are in effect. **true**: yes **false**: no Note: 1. After a screen time guard app is uninstalled, its guard strategies become invalid immediately. 2. If a screen time guard app is uninstalled and then reinstalled, it must request authorization again. Failure to do so will prevent the app from calling management APIs. |

#### revokeUserAuth

revokeUserAuth(): Promise<void>

Revokes user authorization and cancels the permission for the screen time guard app to access all APIs of Screen Time Guard Kit. After this API is called successfully, the screen time guard app can no longer use the capabilities provided by this kit until it obtains user authorization again. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. function revokeUserAuth can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testRevokeUserAuth() {
   guardService.revokeUserAuth()
      .then(() => {
         console.info('revokeUserAuth invoke success.');
      });
}
```

#### getUserAuthStatus

getUserAuthStatus(): Promise<AuthStatus>

Obtains the current user's authorization status for the screen time guard app. This allows the app to check whether it is authorized and can call other APIs. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Return value:**

| Type | Description |
| --- | --- |
| Promise<[AuthStatus](#authstatus)> | Promise used to return the user authorization status. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. function getUserAuthStatus can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testGetUserAuthStatus() {
   guardService.getUserAuthStatus()
      .then((status) => {
         let statusMsg: string = 'AUTH_INIT';
         if (status === guardService.AuthStatus.AUTH_GRANTED) {
            statusMsg = 'AUTH_GRANTED';
         } else if (status === guardService.AuthStatus.AUTH_DENIED) {
            statusMsg = 'AUTH_DENIED';
         }
         console.info('getUserAuthStatus invoke success. ' + statusMsg);
      });
}
```

#### AuthStatus

Enumerates the user authorization statuses, which are returned by the [getUserAuthStatus](#getuserauthstatus) API. The values indicate whether the screen time guard app has obtained user authorization. The statuses are initial, authorized, and rejected.

**Model restriction:** This enumeration can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| AUTH_INIT | -1 | Initial status, indicating that the app has not requested user authorization. |
| AUTH_GRANTED | 0 | User authorization granted. |
| AUTH_DENIED | 1 | User authorization rejected. |

#### AppInfo

App information used to represent a specific app. It must be used together with [RestrictionType](#restrictiontype) to specify the screen time guard app. This API takes the **appTokens** parameter, which is an array of app tokens. A token consists of a random string that serves as a unique identifier of a managed app. It contains no sensitive information such as the bundle name or app name, thereby safeguarding user data privacy. You can obtain **appTokens** through the [startAppPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-app-picker#startapppicker) API.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| appTokens | string[] | No | No | Array of app tokens. The array can contain a maximum of 100 elements. **Note**: 1. If **appTokens** contains invalid tokens, only the valid ones will be used for display and application. 2. This array can be empty, indicating that no apps will be added to the blocklist or trustlist. This is a normal scenario. |

#### addGuardStrategy

addGuardStrategy(guardStrategy: GuardStrategy): Promise<void>

Adds a guard strategy. This API is used to receive strategy configuration information. A strategy is not active by default after being created. To start it, call the [startGuardStrategy](#startguardstrategy) API. To start it at a specified time, call the [startGuardStrategy](#startguardstrategy-1) API with the **startDate** parameter. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| guardStrategy | [GuardStrategy](#guardstrategy) | Yes | Guard strategies. **Note**: A maximum of 50 guard strategies can be added. If this limit is exceeded, the API will return error code 1019000004. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function addGuardStrategy can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000004 | The number of strategies exceeds the upper limit. |
| 1019000005 | The strategy name is already existed. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testAddGuardStrategy() {
   // Define the start and end time strategy, applied from 08:00 to 19:00, Monday through Wednesday.
   const time: guardService.TimeStrategy = {
      type: guardService.TimeStrategyType.START_END_TIME_TYPE,
      startTime: '08:00',
      endTime: '19:00',
      repeat: [1, 2, 3]
   };
   const info: guardService.AppInfo = {
      appTokens: [] // You can call the startAppPicker API to obtain the corresponding app tokens and fill them in. In this example, the initialized array is empty, indicating that no apps are specified.
   };
   const strategy: guardService.GuardStrategy = {
      name: 'TestStrategy',
      timeStrategy: time,
      appInfo: info,
      appRestrictionType: guardService.RestrictionType.BLOCKLIST_TYPE // The blocklist type is used, indicating that access to apps in appInfo is restricted.
   };
   guardService.addGuardStrategy(strategy)
      .then(() => {
         console.info('addGuardStrategy invoke success.');
      });
}
```

#### GuardStrategy

Guard strategy used to restrict access permissions of specified apps within a specified period, so that users cannot launch these apps.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| name | string | No | No | Strategy name. The value can contain 1 to 64 characters, and only letters, digits, and underscores (_) are supported. |
| timeStrategy | [TimeStrategy](#timestrategy) | No | No | Time strategy. |
| appInfo | [AppInfo](#appinfo) | No | No | App information. |
| appRestrictionType | [RestrictionType](#restrictiontype) | No | No | Restriction type. |

#### TimeStrategy

Time strategy, specifying when a guard strategy takes effect, accurate to the minute.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| type | [TimeStrategyType](#timestrategytype) | No | No | Time strategy type. |
| startTime | string | No | Yes | Start time. The value must be in the HH:mm format, ranging from 00:00 to 23:59. If the value format is incorrect or the value is out of range, error code 401 is returned. **Note**: If **TimeStrategyType** is set to **START_END_TIME_TYPE**, this parameter is mandatory and error code 401 is returned if it is left empty. If **TimeStrategyType** is set to another value, this parameter does not take effect. |
| endTime | string | No | Yes | End time. The value must be in the HH:mm format, ranging from 00:00 to 23:59. If the value format is incorrect or the value is out of range, error code 401 is returned. **Note**: 1. If **TimeStrategyType** is set to **START_END_TIME_TYPE**, this parameter is mandatory and error code 401 is returned if it is left empty. If **TimeStrategyType** is set to another value, this parameter does not take effect. 2. If the end time is earlier than the start time, the end time is on the next day. 3. The start time and end time cannot be the same. |
| totalDuration | number | No | Yes | Total duration, in minutes. The value ranges from 0 to 1440. **Note**: If **TimeStrategyType** is set to **TOTAL_DURATION_TYPE** or **INCLUSIVE_DURATION_TYPE**, this parameter is mandatory and error code 401 is returned if it is left empty. If **TimeStrategyType** is set to another value, this parameter does not take effect. |
| repeat | number[] | No | Yes | Execution repetition time. The value ranges from 1 to 7, indicating Monday to Sunday. If an empty array is passed, the strategy is executed only once. The default value is **[]**. **Note**: This parameter takes effect only when **TimeStrategyType** is set to **START_END_TIME_TYPE** or **INCLUSIVE_DURATION_TYPE**. |

#### TimeStrategyType

Enumerates the time strategy types, defining how a time strategy takes effect. Currently, a time strategy can be applied based on the start and end times, duration, or time quotas.

**Model restriction:** This enumeration can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| START_END_TIME_TYPE | 1 | Start and end time strategy type, indicating that the strategy takes effect within the specified start time and end time. If this strategy type is used, to call the [TimeStrategy](#timestrategy) API, **startTime** and **endTime** are mandatory, while **totalDuration** is optional. |
| TOTAL_DURATION_TYPE | 2 | Total duration strategy type, indicating that the strategy takes effect within the specified period. The period begins immediately following a successful call to the [startGuardStrategy](#startguardstrategy) API. If this strategy type is used, to call the [TimeStrategy](#timestrategy) API, **startTime** and **endTime** are optional, while **totalDuration** is mandatory. |
| INCLUSIVE_DURATION_TYPE | 3 | Shared duration strategy type, indicating that all apps associated with the strategy share the same duration quota. After the quota is exhausted, all apps are restricted. The duration begins immediately following a successful call to the [startGuardStrategy](#startguardstrategy) API. If this strategy type is used, to call the [TimeStrategy](#timestrategy) API, **startTime** and **endTime** are optional, **totalDuration** is mandatory, and **RestrictionType** must be set to **TRUSTLIST_TYPE**. **Since:** 6.0.2(22) |

#### RestrictionType

Enumerates the restriction types, including the trustlist and blocklist. **RestrictionType** is used together with [AppInfo](#appinfo) to specify the managed apps. If the restriction type is trustlist, apps other than those specified in **AppInfo** are managed. If the restriction type is blocklist, apps specified in **AppInfo** are managed.

**Model restriction:** This enumeration can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| TRUSTLIST_TYPE | 1 | Trustlist. |
| BLOCKLIST_TYPE | 2 | Blocklist. |

#### updateGuardStrategy

updateGuardStrategy(strategyName: string, guardStrategy: GuardStrategy): Promise<void>

Updates an existing guard strategy. The update takes effect immediately. If the strategy has already been started, the guard effect is updated immediately. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategyName | string | Yes | Name of the guard strategy to be updated. The value can contain 1 to 64 characters, and only letters, digits, and underscores (_) are supported. |
| guardStrategy | [GuardStrategy](#guardstrategy) | Yes | New time guard strategy. **Note**: To change the strategy name, pass the new name to the **name** attribute of **guardStrategy**. The name must be unique. If the passed name already exists, error code 401 is returned. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function updateGuardStrategy can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000006 | Nonexistent strategy. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testUpdateGuardService() {
   // Define the start and end time strategy, applied from 08:00 to 19:00, Monday through Friday.
   const time: guardService.TimeStrategy = {
      type: guardService.TimeStrategyType.START_END_TIME_TYPE,
      startTime: '08:00',
      endTime: '19:00',
      repeat: [1, 2, 3, 4, 5]
   };
   const info: guardService.AppInfo = {
      appTokens: [] // You can call the startAppPicker API to obtain the corresponding app tokens and fill them in. In this example, the initialized array is empty, indicating that no apps are specified.
   };
   const strategy: guardService.GuardStrategy = {
      name: 'TestStrategyChanged',
      timeStrategy: time,
      appInfo: info,
      appRestrictionType: guardService.RestrictionType.BLOCKLIST_TYPE // The blocklist type is used, indicating that access to apps in appInfo is restricted.
   };
   // You need to add the TestStrategy strategy via addGuardStrategy in advance.
   guardService.updateGuardStrategy('TestStrategy', strategy)
      .then(() => {
         console.info('updateGuardStrategy invoke success.');
      });
}
```

#### queryGuardStrategies

queryGuardStrategies(): Promise<GuardStrategy[]>

Queries all guard strategies added by the current screen time guard app. This API returns a strategy array, including complete information of each strategy, including the strategy name, time strategy, app information, and restriction type. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Return value:**

| Type | Description |
| --- | --- |
| Promise<[GuardStrategy[]](#guardstrategy)> | Promise used to return the array of all guard strategies of the app. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. function queryGuardStrategies can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testQueryGuardService() {
   guardService.queryGuardStrategies()
      .then((guardStrategy: guardService.GuardStrategy[]) => {
         console.info('queryGuardStrategies invoke success, GuardStrategies: ' + JSON.stringify(guardStrategy));
      });
}
```

#### removeGuardStrategy

removeGuardStrategy(strategyName: string): Promise<void>

Removes a specified guard strategy. Once a strategy is removed, it cannot be started again. If a strategy is in execution, it will be automatically stopped before being removed. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategyName | string | Yes | Guard strategy name. The value can contain 1 to 64 characters, and only letters, digits, and underscores (_) are supported. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function removeGuardStrategy can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000006 | Nonexistent strategy. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testRemoveGuardService() {
   guardService.removeGuardStrategy('TestStrategy')
      .then(() => {
         console.info('removeGuardStrategy invoke success');
      });
}
```

#### startGuardStrategy

startGuardStrategy(strategyName: string): Promise<void>

Starts a specified guard strategy. Once the strategy is started, the system sets access restrictions for the specified app based on the rules defined in the strategy. Before calling this API, ensure that the guard strategy has been added using [addGuardStrategy](#addguardstrategy). Otherwise, error code 1019000006 is returned. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategyName | string | Yes | Guard strategy name. The value can contain 1 to 64 characters, and only letters, digits, and underscores (_) are supported. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function startGuardStrategy can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000006 | Nonexistent strategy. |
| 1019000007 | The strategy is already being executed. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testStartGuardStrategy() {
   guardService.startGuardStrategy('TestStrategy')
      .then(() => {
         console.info('startGuardStrategy invoke success');
      });
}
```

#### startGuardStrategy

startGuardStrategy(strategyName: string, startDate: Date): Promise<void>

Starts a specified guard strategy at a specified time. If the specified time is earlier than or equal to the time when the API is called, the strategy is started immediately. If the specified time is later than the time when the API is called, the strategy is started at the specified time. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since**: 26.0.0

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategyName | string | Yes | Guard strategy name. The value can contain 1 to 64 characters, and only letters, digits, and underscores (_) are supported. |
| startDate | Date | Yes | Strategy start time. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000006 | Nonexistent strategy. |
| 1019000007 | The strategy is already being executed. |
| 1019000009 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 1019000010 | Capability is not supported on current device. function startGuardStrategy can not work correctly due to limited device capabilities. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testStartStrategyAtSpecificTime() {
   const now = new Date();
   const startDate = new Date(now.getTime() + 5 * 60 * 1000);
   // Start the TestStrategy strategy 5 minutes later.
   guardService.startGuardStrategy('TestStrategy', startDate)
      .then(() => {
         console.info('startGuardStrategy invoke success');
      });
}
```

#### stopGuardStrategy

stopGuardStrategy(strategyName: string): Promise<void>

Stops a specified guard strategy. Once a strategy is stopped, its associated access restrictions are immediately removed. However, the strategy remains in the system and can be restarted. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategyName | string | Yes | Guard strategy name. The value can contain 1 to 64 characters, and only letters, digits, and underscores (_) are supported. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function stopGuardStrategy can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000006 | Nonexistent strategy. |
| 1019000008 | This strategy has not been started yet. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testStopGuardService() {
   guardService.stopGuardStrategy('TestStrategy')
      .then(() => {
         console.info('stopGuardStrategy invoke success');
      });
}
```

#### setAppsRestriction

setAppsRestriction(appInfo: AppInfo, restrictionType: RestrictionType): Promise<void>

Sets access restrictions for specified apps. Different from strategy-based management, this API directly restricts access to the managed apps without the need to create a strategy. The settings take effect immediately and remain in effect until the [releaseAppsRestriction](#releaseappsrestriction) API is called to remove the access restrictions. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| appInfo | [AppInfo](#appinfo) | Yes | Tokens of selected apps. |
| restrictionType | [RestrictionType](#restrictiontype) | Yes | Restriction type. The value **TRUSTLIST_TYPE** indicates that access to apps not in **appInfo** is restricted, and the value **BLOCKLIST_TYPE** indicates that access to apps in **appInfo** is restricted. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function setAppsRestriction can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testSetAppsRestriction() {
   let selectedTokens: string[] = []; // You can call the startAppPicker API to obtain the corresponding app tokens and fill them in. In this example, the initialized array is empty, indicating that no apps are specified.
   let appInfo: guardService.AppInfo = { appTokens: selectedTokens };
   let restrictionType: guardService.RestrictionType = guardService.RestrictionType.BLOCKLIST_TYPE; // The blocklist type is used, indicating that access to apps in appInfo is restricted.
   guardService.setAppsRestriction(appInfo, restrictionType)
      .then(() => {
         console.info('setAppsRestriction invoke success');
      });
}
```

#### releaseAppsRestriction

releaseAppsRestriction(appInfo: AppInfo, restrictionType: RestrictionType): Promise<void>

Removes the access restrictions set by the [setAppsRestriction](#setappsrestriction) API for specified apps. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| appInfo | [AppInfo](#appinfo) | Yes | Set of selected app tokens, which is a string array. |
| restrictionType | [RestrictionType](#restrictiontype) | Yes | Restriction type. The value **TRUSTLIST_TYPE** indicates that access restrictions for apps not specified in **appInfo** are removed, and the value **BLOCKLIST_TYPE** indicates that access restrictions for apps specified in **appInfo** are removed. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. function releaseAppsRestriction can not work correctly due to limited device capabilities. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testReleaseAppsRestriction() {
   let selectedTokens: string[] = []; // You can call the startAppPicker API to obtain the corresponding app tokens and fill them in. In this example, the initialized array is empty, indicating that no apps are specified.
   let appInfo: guardService.AppInfo = { appTokens: selectedTokens };
   let restrictionType: guardService.RestrictionType = guardService.RestrictionType.BLOCKLIST_TYPE; // The blocklist type is used, indicating that access restrictions are removed for apps in appInfo.
   guardService.releaseAppsRestriction(appInfo, restrictionType)
      .then(() => {
         console.info('releaseAppsRestriction invoke success');
      });
}
```

#### GuardStrategyData

Guard strategy execution data, which is used to indicate the usage duration of a screen time guard strategy.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since**: 26.0.0

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| usageDuration | number | No | No | Usage duration of a strategy, in seconds. |

#### queryGuardStrategyData

queryGuardStrategyData(strategyName: string): Promise<GuardStrategyData>

Queries the usage duration of a screen time guard strategy, that is, the time elapsed from the time when the strategy is started to the time when this API is called. This API can be used to query only the usage duration of guard strategies of the [INCLUSIVE_DURATION_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#timestrategytype) type. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.MANAGE_SCREEN_TIME_GUARD

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since**: 26.0.0

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategyName | string | Yes | Guard strategy name. The value can contain 1 to 64 characters, and only letters, digits, and underscores (_) are supported. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<[GuardStrategyData](#guardstrategydata)> | Promise used to return the execution data of the screen time guard strategy, including the usage duration. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screentimeguard) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1019000001 | Internal error. |
| 1019000002 | The user has not authorized the application to access this interface. |
| 1019000006 | Nonexistent strategy. |
| 1019000008 | This strategy has not been started yet. |
| 1019000009 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 1019000010 | Capability is not supported on current device. function queryGuardStrategyData can not work correctly due to limited device capabilities. |
| 1019000011 | The strategy type is not supported. |

**Example:**

```
import { guardService } from '@kit.ScreenTimeGuardKit';

function testQueryGuardStrategyData() {
   guardService.queryGuardStrategyData('testStrategyName')
      .then((guardStrategyData: guardService.GuardStrategyData) => {
         console.info('queryGuardStrategyData invoke success, usageData: ' + guardStrategyData.usageDuration);
      });
}
```
