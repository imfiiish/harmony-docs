---
title: "How do I implement secure access to the same shared memory in multithreaded concurrency scenarios?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-34
fileName: faqs-arkts-34
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:51"
---
# How do I implement secure access to the same shared memory in multithreaded concurrency scenarios?

You can use SharedArrayBuffer. If data stored in a **SharedArrayBuffer** object is simultaneously modified, you must use atomic operations to ensure data consistency. Atomic operations guarantee that one action is fully executed before the next one starts. Below is the sample code:

```
// index.ets
import { worker } from '@kit.ArkTS';
let sab = new SharedArrayBuffer(32);
// int32 buffer view for sab
let i32a = new Int32Array(sab);
i32a[0] = 0;
let producer = new worker.ThreadWorker("entry/ets/workers/worker_producer.ets")
producer.postMessage(sab);
let consumer = new worker.ThreadWorker("entry/ets/workers/worker_consumer.ets")
consumer.postMessage(sab);
```

```
// worker_producer.ets
import { MessageEvents, worker } from '@kit.ArkTS';

const workerPort = worker.workerPort;
workerPort.onmessage = (e: MessageEvents): void => {
  let sab = e.data as SharedArrayBuffer;
  // view sab buffer in int32 array
  let i32a = new Int32Array(sab);
  console.info("Producer: received sab");
  // Wake up consumers every 2 seconds
  setInterval(() => {
    let length = i32a.length;
    for (let i = 1; i < length; i++) {
      i32a[i] = Math.random() * length;
    }
    Atomics.notify(i32a, 0, 1); // Notify the consumer.
  }, 2000);
}
```

```
// worker_consumer.ets
import { MessageEvents, worker } from '@kit.ArkTS';

const workerPort = worker.workerPort;
workerPort.onmessage = (e: MessageEvents) => {
  let sab = e.data as SharedArrayBuffer;
  let i32a = new Int32Array(sab);
  console.info("Consumer: received sab");
  while (true) {
    Atomics.wait(i32a, 0, 0); // This place will be blocked until it wakes up
    let length = i32a.length;
    for (let i = length - 1; i > 0; i--) {
      console.info("arraybuffer " + i + " value is " + i32a[i]);
      i32a[i] = i;
    }
  }
}
```
