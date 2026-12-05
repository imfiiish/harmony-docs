---
title: "How do I implement memory sharing in a TaskPool thread?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-58
fileName: faqs-arkts-58
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:55"
---
# How do I implement memory sharing in a TaskPool thread?

The bottom-layer model of TaskPool is actor, which features thread isolation and no memory sharing. You can share memory by transferring **SharedArrayBuffer** objects.

If data stored in a **SharedArrayBuffer** object is simultaneously modified, you must use atomic operations to ensure data consistency. Atomic operations guarantee that one action is fully executed before the next one starts.

Refer to the code snippet below.

```
import { taskpool } from '@kit.ArkTS';

@Concurrent
function producer(ArrayBuffer: Int32Array): void {
  let i32a = ArrayBuffer;
  console.info("Producer: received sab");
  setInterval(() => {
    let length = i32a.length;
    for (let i = 1; i < length; i++) {
      i32a[i] = Math.random() * length;
    }
    Atomics.notify(i32a, 0, 1); // notify customer
  }, 2000);
}

@Concurrent
function consumer(ArrayBuffer: Int32Array): void {
  let i32a = ArrayBuffer;
  console.info("Customer: received sab");
  while (true) {
    Atomics.wait(i32a, 0, 0);
    let length = i32a.length;
    for (let i = length - 1; i > 0; i--) {
      console.info("arraybuffer " + i + " value is " + i32a[i]);
      i32a[i] = i;
    }
  }
}

function ArrayBufferShared(ArrayBuffer: Int32Array): void {
  let group: taskpool.TaskGroup = new taskpool.TaskGroup();
  group.addTask(consumer, ArrayBuffer);
  group.addTask(producer, ArrayBuffer);
  taskpool.execute(group, taskpool.Priority.HIGH).then((res: Object) => {
    // Result array summary processing
  })
}

@Component
export struct TestArrayBufferSharedView {
  build() {
    Row() {
      Column() {
        Text('Click')
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            let sab = new SharedArrayBuffer(32);
            let i32a = new Int32Array(sab);
            ArrayBufferShared(i32a);
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

**Reference**

[@ohos.taskpool (Starting the Task Pool)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool)

[Overview of Multithreaded Concurrency](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview)
