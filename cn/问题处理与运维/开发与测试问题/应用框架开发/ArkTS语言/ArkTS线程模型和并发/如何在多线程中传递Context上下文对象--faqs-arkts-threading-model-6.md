---
title: "如何在多线程中传递Context上下文对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-threading-model-6
fileName: faqs-arkts-threading-model-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:33"
---
# 如何在多线程中传递Context上下文对象

#### 问题现象

在使用TaskPool/Worker执行任务时，如何获取应用主进程的Context上下文对象呢?

#### 背景知识

- Context是应用中对象的上下文，其提供了应用的一些基础信息，例如resourceManager（资源管理）、applicationInfo（当前应用信息）、dir（应用文件路径）、area（文件分区）等，以及应用的一些基本方法，例如getApplicationContext()等。
- Transferable对象，也称为NativeBinding对象，是指绑定C++对象的JS对象，主体功能由C++提供，其JS对象壳被分配在虚拟机本地堆（LocalHeap）。跨线程传输时复用同一个C++对象，相比于JS对象的拷贝模式，传输效率高。因此，可共享或转移的NativeBinding对象也被称为Transferable对象。
- workerPort.postMessage和postMessageWithSharedSendable都是宿主线程向Worker发送消息的方式，但postMessage只支持序列化类型，postMessageWithSharedSendable支持序列化类型和Sendable支持的数据类型。
- SendableContext符合Sendable协议，可以与Context对象相互转换，用于ArkTS并发实例间（包括主线程、TaskPool&Worker工作线程）的数据传递。

#### 解决方案

**一般常见多线程Context传递使用场景中，仅限于对Context中的资源进行读取，如果存在读写，可能存在并发安全问题，需要用到异步锁保证并发安全，不在本文中讨论。**

**一、多线程中传递Context上下文对象有以下常见场景：**

- 子线程读写主线程数据库，需要用到主线程Context对象，创建数据库对象，进行增删改查等操作。
- 子线程需要访问主线程中的资源文件，需要用到主线程Context对象，访问资源文件，处理相关业务。

二、多线程中传递Context上下文对象有以下方案：

- 方案一：利用TaskPool/Worker序列化接口直接传递Context对象。
  背景知识中提到Context对象是共享模式NativeBinding对象，可以在多线程间共享传递，但是由于JS对象被分配在虚拟机本地堆，所以传递过程还是会存在一定内存开销。
  - Worker传递Context对象：
    1. 主线程中通过postMessage发送Context对象。
      ```
      import { worker } from '@kit.ArkTS';
      import { common } from '@kit.AbilityKit';
      
      @Entry
      @Component
      struct Index {
      
        build() {
          RelativeContainer() {
            Text('向Worker线程传递上下文对象')
              .fontSize(20)
              .fontWeight(FontWeight.Medium)
              .alignRules({
                center: { anchor: '__container__', align: VerticalAlign.Center },
                middle: { anchor: '__container__', align: HorizontalAlign.Center }
              })
              .onClick(() => {
                let workerInstance: worker.ThreadWorker = new worker.ThreadWorker('../workers/Worker.ets');
                let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
                try {
                  workerInstance.postMessage(context);
                } catch (error) {
                  console.error(JSON.stringify(error));
                }
              })
          }
          .height('100%')
          .width('100%')
        }
      }
      ```
    2. Worker中获取Context对象操作资源文件。
      ```
      import { MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
      import { BusinessError } from '@kit.BasicServicesKit';
      
      const workerPort: ThreadWorkerGlobalScope = worker.workerPort;
      
      workerPort.onmessage = (event: MessageEvents) => {
        const contextWorker = event.data as Context;
        try {
          contextWorker.resourceManager.getStringValue($r('app.string.module_desc').id,
            (error: BusinessError, value: string) => {
              if (error != null) {
                console.error(`callback getStringValue failed, error code: ${error.code}, message: ${error.message}.`);
              } else {
                console.info(`worker msg： ${value}`);
              }
            });
        } catch (error) {
          console.info(JSON.stringify(error));
        }
      };
      ```
  - TaskPool传递Context对象：
    1. 先在主线程中获取对应的Context对象，通过TaskPool序列化接口execute传递。
      ```
      @Entry
      @Component
      struct TaskPoolDemo {
      
        build() {
          RelativeContainer() {
            Text('TaskPool传递Context对象')
              .fontSize(20)
              .fontWeight(FontWeight.Medium)
              .alignRules({
                center: { anchor: '__container__', align: VerticalAlign.Center },
                middle: { anchor: '__container__', align: HorizontalAlign.Center }
              })
              .onClick(() => {
                let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
                taskpool.execute(getStringFromUIThread, context).catch((error: BusinessError) => {
                  console.error(`taskpool execute failed, error code: ${error.code}, message: ${error.message}.`);
                });
              })
          }
          .height('100%')
          .width('100%')
        }
      }
      ```
    2. 然后在子线程中使用Context对象。
      ```
      @Concurrent
      async function getStringFromUIThread(context: Context) {
        try {
          context.resourceManager.getStringValue($r('app.string.module_desc').id, (error: BusinessError, value: string) => {
            if (error != null) {
              console.error(`callback getStringValue failed, error code: ${error.code}, message: ${error.message}.`);
            } else {
              console.info(`worker msg： ${value}`);
            }
          });
        } catch (error) {
          console.error(JSON.stringify(error));
        }
      }
      ```
- 方案二：利用SendableContext传递。
  因为SendableContext是遵循@Sendable协议，在底层是进行引用传递，但是如果子线程较多，会存在多份引用，难以维护、管理。
  - Worker传递SendableContext对象：
    1. 主线程传递将Context对象转成SendableContext，通过postMessageWithSharedSendable发送给子线程。
      ```
      import { common, sendableContextManager } from '@kit.AbilityKit';
      import { worker } from '@kit.ArkTS';
      
      @Sendable
      class SendableObject {
        constructor(sendableContext: sendableContextManager.SendableContext, contextName: string) {
          this.sendableContext = sendableContext;
          this.contextName = contextName;
        }
      
        sendableContext: sendableContextManager.SendableContext;
        contextName: string;
      }
      
      @Entry
      @Component
      struct SharedContextWorkerDemo {
      
        build() {
          RelativeContainer() {
            Text('利用SendableContext传递')
              .fontSize(20)
              .fontWeight(FontWeight.Medium)
              .alignRules({
                center: { anchor: '__container__', align: VerticalAlign.Center },
                middle: { anchor: '__container__', align: HorizontalAlign.Center }
              })
              .onClick(() => {
                let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
                let workerInstance: worker.ThreadWorker = new worker.ThreadWorker('../workers/TestWorker.ets');
                let sendableContext: sendableContextManager.SendableContext =
                  sendableContextManager.convertFromContext(context);
                let object: SendableObject = new SendableObject(sendableContext, 'UIAbilityContext');
                try {
                  workerInstance.postMessageWithSharedSendable(object);
                } catch (error) {
                  JSON.stringify(error);
                }
              })
          }
          .height('100%')
          .width('100%')
        }
      }
      ```
    2. Worker线程接收SendableContext对象并转回Context对象。
      ```
      import { MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
      import { common, sendableContextManager } from '@kit.AbilityKit';
      import { BusinessError } from '@kit.BasicServicesKit';
      
      @Sendable
      class SendableObject {
        constructor(sendableContext: sendableContextManager.SendableContext, contextName: string) {
          this.sendableContext = sendableContext;
          this.contextName = contextName;
        }
      
        sendableContext: sendableContextManager.SendableContext;
        contextName: string;
      }
      
      const workerPort: ThreadWorkerGlobalScope = worker.workerPort;
      
      workerPort.onmessage = (e: MessageEvents) => {
        let object: SendableObject = e.data;
        let sendableContext: sendableContextManager.SendableContext = object.sendableContext;
        if (object.contextName == 'UIAbilityContext') {
          try {
            let context: common.UIAbilityContext = sendableContextManager.convertToUIAbilityContext(sendableContext);
            context.resourceManager.getStringValue($r('app.string.module_desc').id,
              (error: BusinessError, value: string) => {
                if (error != null) {
                  console.error(`callback getStringValue failed, error code: ${error.code}, message: ${error.message}.`);
                } else {
                  console.info(`worker msg： ${value}`);
                }
              });
          } catch (error) {
            console.error(JSON.stringify(error));
          }
        }
      };
      ```
  - TaskPool传递SendableContext对象：
    可以将Context对象直接转成SendableContext对象传给执行函数，在执行函数中再转成Context。
    ```
    import { common, sendableContextManager } from '@kit.AbilityKit';
    import { BusinessError } from '@kit.BasicServicesKit';
    import { taskpool } from '@kit.ArkTS';
    
    @Concurrent
    async function getCacheDir(sendableContext: sendableContextManager.SendableContext) {
      const contextTask: common.UIAbilityContext = sendableContextManager.convertToUIAbilityContext(sendableContext);
      // 直接使用getContext方法时，主线程调用获取Context对象并可正常打印。子线程调用时无法获取Context对象
      try {
        contextTask.resourceManager.getStringValue($r('app.string.module_desc').id,
          (error: BusinessError, value: string) => {
            if (error != null) {
              console.error(`callback getStringValue failed, error code: ${error.code}, message: ${error.message}.`);
            } else {
              console.info(`worker msg： ${value}`);
            }
          });
      } catch (error) {
        console.error(JSON.stringify(error));
      }
    }
    
    @Entry
    @Component
    struct SharedContextTaskPoolDemo {
    
      build() {
        RelativeContainer() {
          Text('TaskPool传递SendableContext对象')
            .fontSize(20)
            .fontWeight(FontWeight.Medium)
            .alignRules({
              center: { anchor: '__container__', align: VerticalAlign.Center },
              middle: { anchor: '__container__', align: HorizontalAlign.Center }
            })
            .onClick(() => {
              let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
              let sendableContext = sendableContextManager.convertFromContext(context);
              taskpool.execute(getCacheDir, sendableContext).catch((error: BusinessError) => {
                console.error(`taskpool execute failed, error code: ${error.code}, message: ${error.message}.`);
              });
            })
        }
        .height('100%')
        .width('100%')
      }
    }
    ```

- 方案三：使用共享模块，实现一个单例类。在模块方法中将实例化的Context并转换为SendableContext，最后导出Sendable对象，在子线程中使用。
  该方案既保证了Context可以引用传递，减少内存开销，又避免了Context对象在多个线程间进行引用。
  1. 实现共享模块的单例Context类。
    ```
    import { sendableContextManager } from '@kit.AbilityKit';
    
    // 声明当前模块为共享模块，只能导出可Sendable数据
    'use shared'
    
    // 共享模块，SingletonA全局唯一
    @Sendable
    class SingletonShareContext {
      private sendableContext: sendableContextManager.SendableContext | undefined;
    
      init(context: Context) {
        if (!this.sendableContext) {
          this.sendableContext = sendableContextManager.convertFromContext(context);
        }
      }
    
      // 返回sendableContext对象
      public getContext() {
        if (this.sendableContext === undefined) {
          console.error('sendableContext未初始化');
        }
        return this.sendableContext;
      }
    }
    
    export const singletonShareContext = new SingletonShareContext();
    ```
  2. 在多线程业务代码中引用单例类，进行Context对象的使用。
    ```
    import { taskpool } from '@kit.ArkTS';
    import { common, sendableContextManager } from '@kit.AbilityKit';
    import { singletonShareContext } from './SingletonShareContext';
    import { BusinessError } from '@kit.BasicServicesKit';
    
    @Concurrent
    async function printContext() {
      // 将SendableContext对象转换为Context
      let context: common.Context = sendableContextManager.convertToUIAbilityContext(singletonShareContext.getContext()!);
      // 主线程和子线程调用时均可正常打印
      console.info('sendableContextManager:' + context.cacheDir);
    }
    
    @Entry
    @Component
    struct SingletonSharedDemo {
    
      aboutToAppear(): void {
        singletonShareContext.init(this.getUIContext().getHostContext()!);
      }
    
      build() {
        Row() {
          Column({ space: 10 }) {
            Button('MainThread print')
              .onClick(async () => {
                console.info('MainThread print');
                printContext();
              })
            Button('TaskPool print')
              .onClick(() => {
                console.info('Taskpool print');
                taskpool.execute(printContext).catch((error: BusinessError) => {
                  console.error(JSON.stringify(error));
                });
              })
          }
          .width('100%')
        }
        .height('100%')
      }
    }
    ```

#### 常见FAQ

Q：为什么通过postMessage将SendableContext传递到Worker会报错？

A：postMessage只支持序列化对象。SendableContext对象是Sendable支持的数据类型，需要通过postMessageWithSharedSendable进行发送。

Q：postMessageWithSharedSendable和postMessage区别？

A：postMessage：宿主线程通过转移对象所有权或者拷贝数据的方式向Worker线程发送消息。

postMessageWithSharedSendable：宿主线程向Worker线程发送消息，消息中的Sendable对象通过引用传递，非Sendable对象通过序列化传递。

#### 总结

|  | 方案一 | 方案二 | 方案三 |
| --- | --- | --- | --- |
| 优点 | 简单易用、接口简单 | 通过引用传递，减少了程序开销 | 减少了程序开销，同时也避免引用次数过多，便于管理 |
| 缺点 | 直接拷贝传递Context对象存在一定程序开销 | 但是如果线程过多，线程间引用较多，难以维护 | 实现稍复杂，不适合用于Context传递较少的场景 |
| 适用场景 | 子线程读取rawfile目录的资源文件 | 子线程读取rawfile目录的资源文件 | 子线程频繁读取主线程创建的数据库 |

对于Context传递不频繁的场景，优先选择方案二；对于Context传递频繁的场景，优先选择方案三。
