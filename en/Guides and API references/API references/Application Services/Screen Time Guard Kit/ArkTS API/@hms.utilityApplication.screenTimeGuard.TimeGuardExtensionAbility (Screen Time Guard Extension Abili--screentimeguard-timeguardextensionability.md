---
title: "@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility (Screen Time Guard Extension Ability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensionability
fileName: screentimeguard-timeguardextensionability
lang: en
section: "Guides and API references > API references > Application Services > Screen Time Guard Kit > ArkTS API"
updated: "2026-12-02 11:55:02"
---
# @hms.utilityApplication.screenTimeGuard.TimeGuardExtensionAbility (Screen Time Guard Extension Ability)

#### Module Overview

**TimeGuardExtensionAbility** is an extension ability for screen time guard, which inherits from [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability). It provides lifecycle callbacks for screen time guard apps when a guard strategy takes effect or ends, and when user authorization is granted or revoked. By defining these callback functions, you can execute custom logic in these scenarios.

**TimeGuardExtensionAbility** is a lightweight independent subprocess that is not allowed to wake up the main process.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { TimeGuardExtensionAbility } from '@kit.ScreenTimeGuardKit';
```

#### Attributes

**Model restriction:** The attributes can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [TimeGuardExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensioncontext) | No | No | Context of TimeGuardExtensionAbility, which inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). |

#### onStart

onStart(strategyName: string): Promise<void>

Callback function automatically triggered when the screen time management corresponding to the guard strategy takes effect. You can execute your service logic in this callback function. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategyName | string | Yes | Name of the guard strategy that takes effect. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
import { TimeGuardExtensionAbility } from '@kit.ScreenTimeGuardKit';

let index = 0; // Used for the auto-increment operation.

function asyncIncrement(): Promise<void> {
  // Asynchronous operation for index auto-increment.
  return new Promise<void>((resolve) => {
    index++;
    resolve();
  });
}

export default class EntryAbility extends TimeGuardExtensionAbility {
  async onStart(strategyName: string): Promise<void> {
    // strategyName indicates the name of the started guard strategy.
    // You can implement your service logic in the callback. In this sample code, only the index auto-increment logic is executed.
    await asyncIncrement();
    console.info('test --- onStart:', strategyName, index);
  }
}
```

#### onStop

onStop(strategyName: string): Promise<void>

Callback function automatically triggered when the screen time management corresponding to the guard strategy becomes invalid. You can execute your service logic in this callback function. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategyName | string | Yes | Name of the guard strategy that becomes invalid. |

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
import { TimeGuardExtensionAbility } from '@kit.ScreenTimeGuardKit';

let index = 0; // Used for the auto-increment operation.

function asyncIncrement(): Promise<void> {
  // Asynchronous operation for index auto-increment.
  return new Promise<void>((resolve) => {
    index++;
    resolve();
  });
}

export default class EntryAbility extends TimeGuardExtensionAbility {
  async onStop(strategyName: string): Promise<void> {
    // strategyName indicates the name of the stopped guard strategy.
    // You can implement your service logic in the callback. In this sample code, only the index auto-increment logic is executed.
    await asyncIncrement();
    console.info('test --- onStop:', strategyName, index);
  }
}
```

#### onUserAuthSwitchOn

onUserAuthSwitchOn(): Promise<void>

Callback function automatically triggered when a user grants authorization to a guard app in Digital Balance. You can execute your service logic in this callback function. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
import { TimeGuardExtensionAbility } from '@kit.ScreenTimeGuardKit';

let index = 0; // Used for the auto-increment operation.

function asyncIncrement(): Promise<void> {
  // Asynchronous operation for index auto-increment.
  return new Promise<void>((resolve) => {
    index++;
    resolve();
  });
}

export default class EntryAbility extends TimeGuardExtensionAbility {
  async onUserAuthSwitchOn(): Promise<void> {
    // You can implement your service logic in the callback. In this sample code, only the index auto-increment logic is executed.
    await asyncIncrement();
    console.info('test --- onUserAuthSwitchOn:', index);
  }
}
```

#### onUserAuthSwitchOff

onUserAuthSwitchOff(): Promise<void>

Callback function automatically triggered when a user revokes authorization for a guard app in Digital Balance. You can execute your service logic in this callback function. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

**Return value:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
import { TimeGuardExtensionAbility } from '@kit.ScreenTimeGuardKit';

let index = 0; // Used for the auto-increment operation.

function asyncIncrement(): Promise<void> {
  // Asynchronous operation for index auto-increment.
  return new Promise<void>((resolve) => {
    index++;
    resolve();
  });
}

export default class EntryAbility extends TimeGuardExtensionAbility {
  async onUserAuthSwitchOff(): Promise<void> {
    // You can implement your service logic in the callback. In this sample code, only the index auto-increment logic is executed.
    await asyncIncrement();
    console.info('test --- onUserAuthSwitchOff:', index);
  }
}
```
