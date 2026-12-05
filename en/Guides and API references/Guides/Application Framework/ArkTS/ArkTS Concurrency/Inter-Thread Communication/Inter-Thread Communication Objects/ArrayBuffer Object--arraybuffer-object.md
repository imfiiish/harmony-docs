---
title: "ArrayBuffer Object"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arraybuffer-object
fileName: arraybuffer-object
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Inter-Thread Communication > Inter-Thread Communication Objects"
updated: "2026-12-02 11:51:46"
---
# ArrayBuffer Object

An ArrayBuffer consists of two components: the underlying native memory area that stores data, and the JS object wrapper that encapsulates operations. This JS object wrapper is allocated on the virtual machine's local heap. When passed across threads, the JS object wrapper needs to be serialized and deserialized for pass-by-copy, whereas the native memory area can be transferred in two ways: pass-by-copy and pass-by-transfer.

When pass-by-copy (recursive traversal) is used for the native memory area, both threads can independently access the ArrayBuffer object after the transmission. This method requires rebuilding the JS object wrapper and copying the native memory area, which is inefficient. The following figure shows the communication process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/PxQXw1qWSbS5GJS7wM9ogA/en-us_image_0000002828548569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130414Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB4393A9294E82D823673E0E58B97C6D681F41A5AAAAEF6656B4D94A94764F99)

When Native memory is transferred using the transfer method, the original thread can no longer use this ArrayBuffer object after the transfer. During cross-thread transfer, only the JS shell needs to be rebuilt, and the Native memory does not need to be copied, thereby improving efficiency. The communication process is shown in the following figure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/lhi19EXqTJW7_QFhE7bE9A/en-us_image_0000002828668495.png?HW-CC-KV=V1&HW-CC-Date=20261205T130414Z&HW-CC-Expire=31536000000&HW-CC-Sign=52302AE43844EE84856A7137A46210010FB8F340E23CF9640701C2EED9440760)

ArrayBuffer is often used to represent binary resources such as images. In application development, processing images (such as adjusting brightness, saturation, and size) can be time-consuming. To avoid blocking the UI main thread for a long time, you can pass the image to a child thread for processing. Passing the ArrayBuffer using the transfer method can improve transfer performance, but the original thread can no longer access the ArrayBuffer object. If both threads need to access the object, only the copy method can be used. Otherwise, the transfer method is recommended to improve performance.

The following sections describe how to transfer images across ArkTS threads using both methods.

#### Pass-by-Copy

In ArkTS, when TaskPool passes ArrayBuffer data, the transfer method is used by default. By calling the [setTransferList()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#settransferlist10) API, you can specify that part of the data is passed using the transfer method, while the rest of the data can be switched to the copy method.

First, implement an API for processing ArrayBuffer. The API is executed in a task.

Then, pass the ArrayBuffer data to the task by copy and process it.

Finally, the UI main thread receives the ArrayBuffer data returned after the task is executed, combines the data, and displays it.

```
import { taskpool } from '@kit.ArkTS';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// Processing function executed in the Task, used to process ArrayBuffer data.
@Concurrent
function adjustImageValue(arrayBuffer: ArrayBuffer): ArrayBuffer {
  // Operate on arrayBuffer. The return value is transferred by default.
  return arrayBuffer;
}

/*
 * Create a Task to pass the ArrayBuffer into the Task for execution.
 * isParamsByCopy controls whether the ArrayBuffer is passed by "copy" or "transfer".
 */
function createImageTask(arrayBuffer: ArrayBuffer, isParamsByCopy: boolean): taskpool.Task {
  let task: taskpool.Task = new taskpool.Task(adjustImageValue, arrayBuffer);
  if (isParamsByCopy) {
    // Pass an empty array [] so that all arrayBuffer parameters are passed by copy.
    try {
      task.setTransferList([]);
    } catch (err) {
      hilog.error(0x0000, 'testTag', 'Failed to set transferList. Cause: %{public}s', JSON.stringify(err));
    }
  }
  return task;
}

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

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
          // Create the ArrayBuffer to be processed and split it by taskNum.
          let taskNum = 4;
          let arrayBuffer = new ArrayBuffer(1024 * 1024);
          let taskPoolGroup = new taskpool.TaskGroup();
          // Create taskNum Tasks.
          for (let i: number = 0; i < taskNum; i++) {
            let arrayBufferSlice: ArrayBuffer =
              arrayBuffer.slice(arrayBuffer.byteLength / taskNum * i, arrayBuffer.byteLength / taskNum * (i + 1));
            // When isParamsByCopy is true, copy-based transfer is achieved.
            taskPoolGroup.addTask(createImageTask(arrayBufferSlice, true));
          }
          // Execute the Task. The UI main thread receives the result after processing is complete.
          taskpool.execute(taskPoolGroup).then((data) => {
            // Concatenate and perform subsequent processing on the ArrayBuffer data returned by each Task (that is, data, which here is an array of length 4 containing 4 groups of arrayBufferSlice). Specific operations are not listed here.
            // ...
            this.message = 'success';
          }).catch((e: BusinessError) => {
            this.message = 'fail';
            console.error(`taskpool: execute task: code: ${e.code}, message: ${e.message}`);
          })
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

#### Pass-by-Transfer

In TaskPool, when passing ArrayBuffer data, the transfer method is used by default, and the original thread can no longer use the ArrayBuffer that has been transferred to the child thread. Based on the preceding example, remove the task.setTransferList() API call, that is, pass false as the second parameter of createImageTask, to implement transfer-method passing.
