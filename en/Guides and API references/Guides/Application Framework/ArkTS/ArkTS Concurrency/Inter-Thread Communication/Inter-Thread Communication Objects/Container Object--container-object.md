---
title: "Container Object"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/container-object
fileName: container-object
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Inter-Thread Communication > Inter-Thread Communication Objects"
updated: "2026-12-02 11:51:38"
---
# Container Object

Container class objects are passed across threads by copy (serialization). The object contents in the two threads are identical, but they point to isolated memory regions of their respective threads and are allocated in the virtual machine local heap (LocalHeap) of each thread. For the container class objects that support serialization and the initial versions that support them, see [Container Class Object Support Status](#container-class-object-support-status). The members of a container class object must be of serialization-supported types. For the serialization-supported types, see the related objects in [Inter-Thread Communication Object Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/serializable-overview).

- When a container class object is passed across threads, only data can be passed, and custom methods are lost. If custom methods are required, use the @Sendable decorator to mark them as Sendable functions, after which the custom methods can be passed across threads.

#### Container Class Object Support Status

The following applies only to container class objects. For the support status of ordinary objects (Array, Map, Set, etc.), see [Ordinary Objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/normal-object).

| Container Class Name | Supported Version |
| --- | --- |
| [TreeSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-treeset) | Supported on devices running HarmonyOS 6.1.0 or later |
| [ArrayList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arraylist) | Not supported yet |
| [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-list) | Not supported yet |
| [LinkedList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-linkedlist) | Not supported yet |
| [Deque](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-deque) | Not supported yet |
| [Queue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-queue) | Not supported yet |
| [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-stack) | Not supported yet |
| [Vector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vector) | Not supported yet |
| [HashMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hashmap) | Not supported yet |
| [HashSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hashset) | Not supported yet |
| [TreeMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-treemap) | Not supported yet |
| [LightWeightMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-lightweightmap) | Not supported yet |
| [LightWeightSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-lightweightset) | Not supported yet |
| [PlainArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-plainarray) | Not supported yet |

#### Example

```
import { taskpool, TreeSet } from '@kit.ArkTS';
import { BusinessError } from '@kit.BasicServicesKit';

@Sendable
function sendableCompareFunc(firstValue: number, secondValue: number): boolean {
    return firstValue > secondValue;
}

@Concurrent
function treeSetTestFunc(treeSet: TreeSet<number>) {
  for (let value of treeSet) {
    console.info(`value: ${value}`);
  }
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
          // 1. Create a TreeSet instance.
          let treeSet: TreeSet<number> = new TreeSet<number>(sendableCompareFunc);
          treeSet.add(1);
          treeSet.add(5);
          treeSet.add(3);
          treeSet.add(2);
          // 2. Create a task and transfer treeSet to the task. The task is transferred to the child thread through serialization.
          let task = new taskpool.Task(treeSetTestFunc, treeSet);
          // 3. Execute the task.
          taskpool.execute(task).then(() => {
            this.message = 'success';
            console.info('taskpool: execute task success!');
          }).catch((e: BusinessError) => {
            this.message = 'failed';
            console.error(`taskpool: execute task: Code: ${e.code}, message: ${e.message}`);
          })
        })
    }
    .height('100%')
    .width('100%')
  }
}
```
