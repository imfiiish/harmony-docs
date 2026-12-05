---
title: "ArkTS中Worker线程、Taskpool线程如何与宿主线程通信"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-36
fileName: faqs-arkts-36
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:28"
---
# ArkTS中Worker线程、Taskpool线程如何与宿主线程通信

Worker通过PostMessage向父线程发送任务。TaskPool通过sendData向父线程发送消息，触发任务。

PostMessage接口示例如下：

```
import { worker } from '@kit.ArkTS';

const workerInstance = new worker.ThreadWorker("entry/ets/workers/worker.ets");
let buffer = new ArrayBuffer(8);
workerInstance.postMessage(buffer, [buffer]);
```

sendData接口示例如下：

```
import { taskpool } from '@kit.ArkTS';

@Concurrent
function ConcurrentFunc(num: number): number {
  let res: number = num * 10;
  taskpool.Task.sendData(res);
  return num;
}
```

**参考链接**

[postMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-worker#postmessage9)，[sendData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-taskpool#senddata11)
