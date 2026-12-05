---
title: "ProcessData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-processdata
fileName: js-apis-inner-application-processdata
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:25"
---
# ProcessData

The module defines process data. If a lifecycle change listener is registered by calling [appManager.on('applicationState')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appmanager#appmanageronapplicationstate14), the [onProcessCreated](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationstateobserver#applicationstateobserveronprocesscreated) callback in [ApplicationStateObserver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationstateobserver) is invoked when the lifecycle of an application or ability changes.

The initial APIs of this module are supported since API version 14. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { appManager } from '@kit.AbilityKit';
```

#### Properties

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pid | number | No | No | Process ID. |
| bundleName | string | No | No | Bundle name of the application. |
| uid | number | No | No | UID of the application. |
| isContinuousTask | boolean | No | No | Whether the task is a continuous task. **true** if yes, **false** otherwise. |
| isKeepAlive | boolean | No | No | Whether the process is a resident task. **true** if yes, **false** otherwise. |
| state | number | No | No | Application state. The options are as follows: **0**: The application process is being initialized. **1**: The application process has been initialized and is ready. **2**: The application is running in the foreground. **4**: The application is running in the background. **5**: The application process is terminated. |

**Example**

```
import { appManager } from '@kit.AbilityKit';

let observerCode = appManager.on('applicationState', {
  onForegroundApplicationChanged(appStateData: appManager.AppStateData) {
    console.info(`onForegroundApplicationChanged, appStateData: ${JSON.stringify(appStateData)}.`);
  },
  onAbilityStateChanged(abilityStateData: appManager.AbilityStateData) {
    console.info(`onAbilityStateChanged, abilityStateData: ${JSON.stringify(abilityStateData)}.`);
  },
  onProcessCreated(processData: appManager.ProcessData) {
    console.info(`onProcessCreated, processData: ${JSON.stringify(processData)}.`);
  },
  onProcessDied(processData: appManager.ProcessData) {
    console.info(`onProcessDied, processData: ${JSON.stringify(processData)}.`);
  },
  onProcessStateChanged(processData: appManager.ProcessData) {
    console.info(`onProcessStateChanged, processData.pid : ${JSON.stringify(processData.pid)}.`);
    console.info(`onProcessStateChanged, processData.bundleName : ${JSON.stringify(processData.bundleName)}.`);
    console.info(`onProcessStateChanged, processData.uid : ${JSON.stringify(processData.uid)}.`);
    console.info(`onProcessStateChanged, processData.isContinuousTask : ${JSON.stringify(processData.isContinuousTask)}.`);
    console.info(`onProcessStateChanged, processData.isKeepAlive : ${JSON.stringify(processData.isKeepAlive)}.`);
  },
  onAppStarted(appStateData: appManager.AppStateData) {
    console.info(`onAppStarted, appStateData: ${JSON.stringify(appStateData)}.`);
  },
  onAppStopped(appStateData: appManager.AppStateData) {
    console.info(`onAppStopped, appStateData: ${JSON.stringify(appStateData)}.`);
  }
});
```
