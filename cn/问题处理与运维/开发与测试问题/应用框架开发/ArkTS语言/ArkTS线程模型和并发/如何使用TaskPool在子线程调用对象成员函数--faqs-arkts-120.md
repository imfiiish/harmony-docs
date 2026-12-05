---
title: "如何使用TaskPool在子线程调用对象成员函数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-120
fileName: faqs-arkts-120
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:31"
---
# 如何使用TaskPool在子线程调用对象成员函数

通过将对象Sendable化来使用对象中的方法。具体可参考如下示例代码：

```
// TestClass.ets
@Sendable
export class TestClass {
  value: number = 888;

  GetValue(): number {
    return this.value;
  }

  Print(): void {
    console.info('value:' + this.value);
  }
}
```

```
// xxx.ets:
import { taskpool } from '@kit.ArkTS';
import { TestClass } from './TestClass';

// Step 1: Define concurrent functions and internally call synchronization methods
@Concurrent
function func(num: number): number {
  // Call synchronous wait call implemented in static class objects
  let testClass = new TestClass();
  let sum = testClass.GetValue() + num;
  return sum;
}

// Step 2: Create a task and execute it
function asyncGet(): void {
  // Create a task and pass it in the function func
  let task: taskpool.Task = new taskpool.Task(func, 1);
  // Execute task and operate on the synchronized logic results
  taskpool.execute(task).then((result: object) => {
    console.info('testTag result:' + result);
  });
}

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
            // Step 3: Perform concurrent operations
            asyncGet();
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
