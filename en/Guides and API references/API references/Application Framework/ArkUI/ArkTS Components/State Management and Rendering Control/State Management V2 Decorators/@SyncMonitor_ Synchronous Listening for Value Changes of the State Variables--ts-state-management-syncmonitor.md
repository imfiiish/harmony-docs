---
title: "@SyncMonitor: Synchronous Listening for Value Changes of the State Variables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-syncmonitor
fileName: ts-state-management-syncmonitor
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V2 Decorators"
updated: "2026-12-02 12:00:13"
---
# @SyncMonitor: Synchronous Listening for Value Changes of the State Variables

**@SyncMonitor** is used for [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2) to synchronously listen to the changes of state variables, enabling deep listening for state variables. It is applicable to scenarios where precise listening to deep state changes, such as changes in nested object properties and in elements in an array, is required. This addresses the issue that traditional listening methods cannot detect changes in deep-level properties, thereby improving the accuracy of state management and development efficiency.

For details, see [@SyncMonitor Decorator: Synchronous Listening for Value Changes of the State Variables](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-syncmonitor).

This decorator is supported since API version 23.

#### @SyncMonitor

const SyncMonitor: MonitorDecorator

**Atomic service API:** This API can be used in atomic services since API version 23.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [MonitorDecorator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-monitor#monitordecorator) | @SyncMonitor decorator type. |

**Error codes**

For details about the error codes, see [State Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-statemanagement).

| ID | Error Message |
| --- | --- |
| 130001 | The path is invalid. |

**Example**

```
@Entry
@ComponentV2
struct Index {
  @Local message: string = 'Hello World';
  @Local name: string = 'Tom';

  // Use @SyncMonitor to listen for the changes of message and name at the same time.
  @SyncMonitor('message', 'name')
  onStrChange(monitor: IMonitor) {
    monitor.dirty.forEach((path: string) => {
      console.info(`${path} changed from ${monitor.value(path)?.before} to ${monitor.value(path)?.now}`);
    });
  }

  build() {
    Column() {
      Text(`message: ${this.message}`)
      Text(`name: ${this.name}`)
      Button('change string')
        .onClick(() => {
          // Modify message and trigger the onStrChange callback.
          this.message += '!';
          // Modify name and trigger the onStrChange callback.
          this.name = 'Jack';
        })
    }
  }
}
```
