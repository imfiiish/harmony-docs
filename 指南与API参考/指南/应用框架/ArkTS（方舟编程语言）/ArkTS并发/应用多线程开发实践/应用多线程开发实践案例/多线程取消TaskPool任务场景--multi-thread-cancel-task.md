---
title: "多线程取消TaskPool任务场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/multi-thread-cancel-task
fileName: multi-thread-cancel-task
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkTS（方舟编程语言） > ArkTS并发 > 应用多线程开发实践 > 应用多线程开发实践案例"
updated: "2026-11-30 07:13:08"
---
# 多线程取消TaskPool任务场景

由于任务池[TaskPool](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-taskpool)的任务对象[Task](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-taskpool#task)不支持跨线程传递，无法在子线程中直接取消任务。从API version 18开始，Task新增了任务ID[属性](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-taskpool#属性)，支持通过任务ID在子线程中取消任务。开发者可将已创建任务的任务ID存储在[Sendable对象](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-sendable)中，需要取消任务时，通过Sendable对象在子线程中取消任务。详情可参考以下示例。

1. 定义一个Sendable类，在类属性中存储任务ID。
  ```
  // Sendable.ets
  @Sendable
  export class SendableTest {
    // 存储任务ID
    private taskId: number = 0;
  
    constructor(id: number) {
      this.taskId = id;
    }
  
    public getTaskId(): number {
      return this.taskId;
    }
  }
  ```
2. 在UI主线程向TaskPool提交一个延时任务，并在子线程取消该任务。
  ```
  // TaskpoolCancel.ets
  import { taskpool } from '@kit.ArkTS';
  import { SendableTest } from '../utils/Sendable';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { PromptAction } from '@kit.ArkUI';
  
  @Concurrent
  function cancel(send: SendableTest) {
    // 在子线程中通过任务ID取消任务
    try {
      taskpool.cancel(send.getTaskId());
      console.info('cancel task finished');
    } catch (e) {
      console.error(`cancel failed, taskId: ${send.getTaskId()}, error: ${e.message}`);
    }
  }
  
  @Concurrent
  function delayed() {
    console.info('delayed task finished');
  }
  
  @Entry
  @Component
  struct TaskpoolCancel {
    @State message: string = 'CancelTaskpool';
    @State returnMessage: string = 'return...';
    @State promptAction: PromptAction = this.getUIContext().getPromptAction();
  
    build() {
      Row() {
        Column() {
          Button(this.message)
            .fontSize(25)
            .fontWeight(FontWeight.Bold)
            .onClick(async () => {
              let task = new taskpool.Task(delayed);
              taskpool.executeDelayed(2000, task).catch((e: BusinessError) => {
                console.error(`taskpool execute error, message is: ${e.message}`);
                // taskpool execute error, message is: taskpool:: task has been canceled.
              });
              let send = new SendableTest(task.taskId);
              taskpool.execute(cancel, send).then(() => {
                this.returnMessage = 'Taskpool canceled!';
                this.promptAction.showToast({ message: this.returnMessage });
              }).catch((e: BusinessError) => {
                console.error(`taskpool execute cancel error, code: ${e.code}, message is: ${e.message}`);
              });
            })
          // ...
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
