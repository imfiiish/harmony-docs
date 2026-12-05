---
title: "Real-Time Communication Between the Worker Thread and Host Thread"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-communicates-with-mainthread
fileName: worker-communicates-with-mainthread
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Inter-Thread Communication > Communication Between Threads"
updated: "2026-12-02 11:51:46"
---
# Real-Time Communication Between the Worker Thread and Host Thread

In ArkTS, Worker differs from TaskPool to a certain extent: it has a quantity limit but can exist for a long time. A [Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-introduction) may execute multiple different tasks, and the execution duration or return result of each task may differ. The host thread needs to call different methods in the Worker as appropriate, while the Worker needs to return results to the host thread in a timely manner.

The following example demonstrates how a Worker can respond to a "hello world" request.

1. First, create a Worker that executes tasks. For details about how to create it, see [Precautions for Creating a Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-introduction#precautions-for-creating-a-worker).
  ```
  import { ErrorEvent, MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
  
  const workerPort: ThreadWorkerGlobalScope = worker.workerPort;
  
  workerPort.onmessage = (e: MessageEvents) => {
    // ...
    if (e.data === 'hello world') {
      workerPort.postMessage('success');
    }
  }
  ```
2. The host thread here is the UI main thread. Create a Worker object in the host thread. When "Hello World" is clicked, call the postMessage method to send a message to the Worker thread. The Worker thread processes the message sent by the host thread through the registered onmessage callback.
  ```
  import { worker, ErrorEvent, MessageEvents } from '@kit.ArkTS';
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
    build() {
      Row() {
        Column() {
          Text(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              // Create a Worker thread instance.
              const ss: worker.ThreadWorker = new worker.ThreadWorker('entry/ets/workers/Worker.ets');
  
              // Receive the message sent by the Worker thread, refresh the success state upon receipt, and destroy the Worker.
              ss.onmessage = (e: MessageEvents): void => {
                console.info('worker:: res is ' + e.data);
                this.message = 'success';
                // Destroy the Worker thread in the callback to avoid resource leakage.
                ss.terminate();
              };
  
              // Capture global exceptions during the Worker thread lifecycle and refresh the failure state (API version 18+).
              ss.onAllErrors = (err: ErrorEvent): void => {
                console.error('worker:: error is ' + err.message);
                this.message = 'failed';
              };
  
              // Send a message to the Worker thread.
              ss.postMessage('hello world');
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```

In the sample code, the Worker receives the message from the host thread, processes it, and returns the result to the host thread. This implements instant communication between the host thread and the Worker, allowing the host thread to conveniently use the Worker's execution results.
