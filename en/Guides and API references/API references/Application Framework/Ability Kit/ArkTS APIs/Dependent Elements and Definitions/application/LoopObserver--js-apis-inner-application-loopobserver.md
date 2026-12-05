---
title: "LoopObserver"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-loopobserver
fileName: js-apis-inner-application-loopobserver
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:21"
---
# LoopObserver

The module defines an observer to listen for event processing timeout. It can be used as an input parameter in [ErrorManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-errormanager#errormanageronloopobserver12) to listen for the event processing timeout of the current application's main thread.

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { errorManager } from '@kit.AbilityKit';
```

#### LoopObserver.onLoopTimeOut

onLoopTimeOut?(timeout: number): void

Called when a timeout occurs for the main thread to process an event in the JS runtime.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timeout | number | Yes | Actual execution time of the main thread. |

**Example**

```
import { errorManager } from '@kit.AbilityKit';

let observer: errorManager.LoopObserver = {
  onLoopTimeOut(timeout: number) {
    console.info('Duration timeout: ' + timeout);
  }
};

errorManager.on("loopObserver", 1, observer);
```
