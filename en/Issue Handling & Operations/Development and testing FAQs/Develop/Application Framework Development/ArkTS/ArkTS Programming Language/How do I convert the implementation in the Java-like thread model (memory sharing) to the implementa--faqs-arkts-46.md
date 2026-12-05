---
title: "How do I convert the implementation in the Java-like thread model (memory sharing) to the implementation in the ArkTS thread model (memory isolation)?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-46
fileName: faqs-arkts-46
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:53"
---
# How do I convert the implementation in the Java-like thread model (memory sharing) to the implementation in the ArkTS thread model (memory isolation)?

Use TaskPool APIs for conversion in the following scenarios:

- Scenario 1: Execute independent tasks in a subthread, rather than the main thread.
  Sample code for memory sharing:
  ```
  class Task {
    static run(args) {
      // Do some independent tasks
    }
  }
  let thread = new Thread(() => {
    let result = Task.run(args)
    // deal with result
  })
  ```
  ArkTS sample code:
  ```
  import { taskpool } from '@kit.ArkTS';
  
  @Concurrent
  function run(args: number) {
    // Do some independent tasks
  }
  let task: taskpool.Task = new taskpool.Task(run, 100); // 100: test number
  taskpool.execute(task).then((res) => {
    // Return result
  });
  ```
- Scenario 2: Use the class instance in a subthread, rather than the main thread.
  Sample code for memory sharing:
  ```
  class Material {
    action(args) {
      // Do some independent tasks
    }
  }
  let material = new Material()
  let thread = new Thread(() => {
    let result = material.action(args)
    // deal with result
  })
  ```
  ArkTS sample code:
  ```
  import { taskpool } from '@kit.ArkTS';
  
  @Concurrent
  function runner(material: Material): void {
    return material.action(100); // 100: test number
  }
  @Sendable
  class Material {
    action(args: number) {
      // Do some independent tasks
    }
  }
  let material = new Material()
  taskpool.execute(runner, material).then((ret) => {
    // Return result
  })
  ```
- Scenario 3: A subthread updates the status of the main thread.
  Sample code for memory sharing:
  ```
  class Task {
      run(args) {
          // deal with result
          runOnUiThread(() => {
              UpdateUI(result)
          })
      }
  }
  let task = new Task()
  let thread = new Thread(() => {
      let result = task.run(args)
      // Processing results
  })
  ```
  ArkTS sample code:
  ```
  import taskpool from '@ohos.taskpool'
  
  // let result: Object[] | undefined = undefined
  
  @Concurrent
  function runner(task:Task) {
    task.run()
  }
  @Sendable
  class Task {
    run(args?: Object[] | undefined) {
      // Do some independent tasks
      taskpool.Task.sendData(JsResult)
    }
  }
  let task = new Task()
  let run = new taskpool.Task(runner, task)
  run.onReceiveData((result?: Function | undefined) => {
    UpdateUI(result)
  })
  taskpool.execute(run).then((ret) => {
    // Return result
  })
  ```
- Scenario 4: A subthread synchronously calls the interface of the main thread. Sample code for memory sharing:
  ```
  class SdkU3d {
      static getInst() {
          return SdkMgr.getInst();
      }
      getPropStr(str: string) {
          return xx;
      }
  }
  let thread = new Thread(() => {
      // In the game thread
      let sdk = SdkU3d.getInst()
      let ret = sdk.getPropStr("xx")
  })
  ```
  ArkTS sample code:
  ```
  import { MessageEvents, taskpool, worker } from '@kit.ArkTS';
  class SdkU3d {
    static getInst(): Object {
      return SdkMgr.getInst();
    }
    getPropStr(str: string) { }
  }
  let workerInstance = new worker.ThreadWorker("xx/worker.ts");
  workerInstance.registerGlobalCallObject("instance_xx", SdkU3d.getInst());
  workerInstance.postMessage("start");
  // In the game worker thread
  const mainPort = worker.workerPort;
  mainPort.onmessage = (e: MessageEvents): void => {
    let ret = mainPort.callGlobalCallObjectMethod("instance_xx", "getPropStr", 100); // 100: test number
  }
  ```

**Reference**

[Concurrency Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/concurrency-overview)
