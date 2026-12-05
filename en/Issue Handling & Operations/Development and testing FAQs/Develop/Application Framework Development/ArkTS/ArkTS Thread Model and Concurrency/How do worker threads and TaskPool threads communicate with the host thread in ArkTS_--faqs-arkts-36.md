---
title: "How do worker threads and TaskPool threads communicate with the host thread in ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-36
fileName: faqs-arkts-36
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:52"
---
# How do worker threads and TaskPool threads communicate with the host thread in ArkTS?

Worker can throw tasks to the parent thread through **PostMessage**. TaskPool can send messages to the parent thread through **sendData** to trigger tasks.

An example of a **PostMessage** call is as follows:

```
import { worker } from '@kit.ArkTS';

const workerInstance = new worker.ThreadWorker("entry/ets/workers/worker.ets");
let buffer = new ArrayBuffer(8);
workerInstance.postMessage(buffer, [buffer]);
```

An example of a **sendData** call is as follows:

```
import { taskpool } from '@kit.ArkTS';

@Concurrent
function ConcurrentFunc(num: number): number {
  let res: number = num * 10;
  taskpool.Task.sendData(res);
  return num;
}
```

**Reference**

[postMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-worker#postmessage9) and [sendData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#senddata11)
