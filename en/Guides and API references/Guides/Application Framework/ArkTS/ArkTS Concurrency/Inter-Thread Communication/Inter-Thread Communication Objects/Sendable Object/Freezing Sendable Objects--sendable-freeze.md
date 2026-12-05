---
title: "Freezing Sendable Objects"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/sendable-freeze
fileName: sendable-freeze
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Inter-Thread Communication > Inter-Thread Communication Objects > Sendable Object"
updated: "2026-12-02 11:52:37"
---
# Freezing Sendable Objects

Sendable objects can be frozen, making them read-only and preventing any modifications to their properties. Once frozen, these objects can be safely accessed across multiple concurrent instances without the need for locks. This is achieved using the [Object.freeze](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/freeze) method.

The **Object.freeze** API cannot be used in .ets files.

#### Usage Example

1. Encapsulate the **Object.freeze** method in a TS file.
  ```
  export function freezeObj(obj: any) {
    Object.freeze(obj);
  }
  ```
2. Call the **freeze** method to freeze an object and send it to a child thread.
  ```
  import { freezeObj } from './helper';
  import { worker } from '@kit.ArkTS';
  
  @Sendable
  export class GlobalConfig {
    // Configuration properties and methods
    init() {
      // Initialization logic
      freezeObj(this) // Freeze the object after the initialization is complete.
    }
  }
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Sendable freezeObj Test';
  
    build() {
      RelativeContainer() {
        Text(this.message)
          .id('HelloWorld')
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .alignRules({
            center: { anchor: '__container__', align: VerticalAlign.Center },
            middle: { anchor: '__container__', align: HorizontalAlign.Center }
          })
          .onClick(() => {
            let gConfig = new GlobalConfig();
            gConfig.init();
            const workerInstance = new worker.ThreadWorker('entry/ets/workers/Worker.ets', { name: 'Worker1' });
            workerInstance.postMessage(gConfig);
            this.message = 'success';
          })
      }
      .height('100%')
      .width('100%')
    }
  }
  ```
3. Perform operations on the frozen object directly in the child thread without locking.
  ```
  import { MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
  // import { GlobalConfig } from '../pages/Index';
  import { GlobalConfig } from '../managers/SendableFreeze';
  
  const workerPort: ThreadWorkerGlobalScope = worker.workerPort;
  workerPort.onmessage = (e: MessageEvents) => {
    let gConfig: GlobalConfig = e.data;
    // Use the gConfig object.
  }
  ```
