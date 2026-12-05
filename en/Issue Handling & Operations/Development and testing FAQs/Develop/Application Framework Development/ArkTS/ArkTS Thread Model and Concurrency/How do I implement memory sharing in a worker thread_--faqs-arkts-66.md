---
title: "How do I implement memory sharing in a worker thread?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-66
fileName: faqs-arkts-66
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:56"
---
# How do I implement memory sharing in a worker thread?

Worker uses the actor model at its bottom layer, which features thread isolation and no memory sharing. You can share memory by transferring **SharedArrayBuffer** objects.

When data is stored in the **SharedArrayBuffer** object, you must use atomic operations to maintain data consistency. Atomic operations ensure that one action is fully executed before the next one starts.

Refer to the code snippet below.

1. Create two ThreadWorker instances in **Index.ets**.

```
import { worker } from '@kit.ArkTS';

@Component
export struct ThreadWorkerView {
  build() {
    Column() {
      Button('Test Worker Thread Memory Sharing')
        .width(200)
        .onClick(() => {
          let sab = new SharedArrayBuffer(32);
          let i32a = new Int32Array(sab);
          i32a[0] = 0;
          let producer = new worker.ThreadWorker("entry/ets/pages/ThreadWorkerSharedArrayBuffer/WorkerProducer.ets");
          producer.postMessage(sab);
          let consumer = new worker.ThreadWorker("entry/ets/pages/ThreadWorkerSharedArrayBuffer/WorkerConsumer.ets");
          consumer.postMessage(sab);
        })
    }
  }
}
```

2. Add fields to **buildOption** in the **build-profile.json5** file.

```
"buildOption": {
  "sourceOption": {
    "workers": [
      "./src/main/ets/pages/ThreadWorkerSharedArrayBuffer/WorkerProducer.ets",
      "./src/main/ets/pages/ThreadWorkerSharedArrayBuffer/WorkerConsumer.ets"
    ]
  }
},
```

3. Compile the **worker_producer.ets** script.

```
import { MessageEvents, worker } from '@kit.ArkTS';

const workerPort = worker.workerPort;
workerPort.onmessage = (e: MessageEvents): void => {
  let i32a = new Int32Array(e.data);
  console.info("Worker Producer: received sab");
  setInterval(() => {
    let length = i32a.length;
    for (let i = 1; i < length; i++) {
      i32a[i] = Math.random() * length;
    }
    Atomics.notify(i32a, 0, 1); // notify customer
  }, 2000);
}
```

4. Compile the **worker_consumer.ets** script.

```
import { MessageEvents, worker } from '@kit.ArkTS';

const workerPort = worker.workerPort;
workerPort.onmessage = (e: MessageEvents): void => {
  let i32a = new Int32Array(e.data);
  console.info("Worker Customer: received sab");
  while (true) {
    Atomics.wait(i32a, 0, 0);
    let length = i32a.length;
    for (let i = length - 1; i > 0; i--) {
      console.info("arraybuffer " + i + " value is " + i32a[i]);
      i32a[i] = i;
    }
  }
}
```

**Reference**

[@ohos.worker (Worker Startup)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-worker)

[Overview of Multithreaded Concurrency](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview)

[Actor Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview#actor-model)

[Shared Memory Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview#shared-memory-model)
