---
title: "Specifying Task Concurrency with TaskPool"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-async-task-guide
fileName: taskpool-async-task-guide
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Multithreaded Development > Multithreaded Development Practice Cases"
updated: "2026-12-02 11:51:57"
---
# Specifying Task Concurrency with TaskPool

TaskPool supports using asynchronous queues to control task concurrency, effectively preventing resource overload and reducing task blocking. It is well-suited for scenarios such as network requests, video stream processing, and database operations.

This section describes how to use TaskPool to create [asynchronous queues](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#asyncrunner18). It uses the operation of collection and processing of camera preview stream data as an example.

This operation is frequent and time consuming. If the camera captures data too quickly, earlier frames are discarded to ensure only the most recent frame is processed.

1. Import the required modules.
  ```
  // TaskpoolAsyncLevel.ets
  import { taskpool } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { PromptAction } from '@kit.ArkUI';
  ```
2. Define a time-consuming task.
  ```
  // TaskpoolAsyncLevel.ets
  @Concurrent
  function collectFrame() {
    // Collect data and process it.
    // Simulate the processing task, which is time consuming and lasts for 30 seconds.
    let t = new Date().getTime()
    while (new Date().getTime() - t < 30000) {
      continue;
    }
    console.info('collectFrame finished');
  }
  ```
3. Create an asynchronous queue and execute the collection task.
  ```
  // TaskpoolAsyncLevel.ets
  @Entry
  @Component
  struct TaskpoolAsyncLevel {
    @State message: string = 'Trigger the collection task.';
    @State returnMessage: string = 'return...';
    @State promptAction: PromptAction = this.getUIContext().getPromptAction();
    
    build() {
      Row() {
        Column() {
          Button(this.message)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
            .onClick(async () => {
              // Create an asynchronous queue with a concurrency of 5 and a waiting queue size of 5. When the number of added tasks exceeds 5, the task at the head of the waiting list is discarded.
              let asyncRunner: taskpool.AsyncRunner = new taskpool.AsyncRunner('async', 5, 5);
              // Trigger a collection task.
              let promises: Promise<void>[] = [];
              for (let i = 0; i < 20; i++) {
                let task: taskpool.Task = new taskpool.Task(`async${i}`, collectFrame);
                let p: Promise<void> = asyncRunner.execute(task).then(() => {
                  console.info('the current task name is ' + task.name);
                }).catch((e: BusinessError) => {
                  console.error('async: error is ' + e);
                });
                promises.push(p);
              }
              // Wait for all tasks to complete before executing subsequent statements.
              await Promise.allSettled(promises);
              console.info('asyncRunner tasks submitted');
              this.returnMessage = 'asyncRunner task finished';
              this.promptAction.showToast({ message: this.returnMessage });
            })
          // ...
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
