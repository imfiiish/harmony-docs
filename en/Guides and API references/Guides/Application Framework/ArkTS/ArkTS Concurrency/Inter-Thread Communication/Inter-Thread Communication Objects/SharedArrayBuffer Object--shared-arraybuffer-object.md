---
title: "SharedArrayBuffer Object"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/shared-arraybuffer-object
fileName: shared-arraybuffer-object
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Inter-Thread Communication > Inter-Thread Communication Objects"
updated: "2026-12-02 11:51:53"
---
# SharedArrayBuffer Object

A SharedArrayBuffer object contains a block of native memory, and its JS object wrapper is allocated in the local heap of the virtual machine. It allows sharing native memory across concurrent instances but requires the use of the Atomics class to access and modify the shared native memory, thereby preventing data races. It is suitable for sharing state or data among multiple concurrent instances. The following figure shows the communication process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/2VZKGFW5T--jFRLDk7oNZA/en-us_image_0000002800268614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130414Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCA71DC3C5160F2619AFD0514910C9FE8973B50E18BBB018164878D2B4C2976F)

#### Usage Example

The following is an example of using TaskPool to pass an Int32Array object:

```
import { taskpool } from '@kit.ArkTS';
import { BusinessError } from '@kit.BasicServicesKit';

@Concurrent
function transferAtomics(arg1: Int32Array) {
  console.info('wait begin::');
  // Use Atomics for operations.
  let res = Atomics.wait(arg1, 0, 0, 3000);
  return res;
}

@Entry
@Component
struct CSharedArrayBuffer {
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
          // Define a shareable object.
          let sab: SharedArrayBuffer = new SharedArrayBuffer(20);
          let int32 = new Int32Array(sab);
          let task: taskpool.Task = new taskpool.Task(transferAtomics, int32);
          taskpool.execute(task).then((res) => {
            this.message = 'success';
            console.info(`this res is: ${res}`);
          }).catch((e: BusinessError) => {
            this.message = 'fail';
            console.error(`taskpool: execute task: code: ${e.code}, message: ${e.message}`);
          });
          setTimeout(() => {
            Atomics.notify(int32, 0, 1);
          }, 1000);
        })
    }
    .height('100%')
    .width('100%')
  }
}
```
