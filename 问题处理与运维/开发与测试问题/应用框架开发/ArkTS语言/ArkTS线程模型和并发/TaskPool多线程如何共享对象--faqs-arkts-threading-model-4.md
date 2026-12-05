---
title: "TaskPool多线程如何共享对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-threading-model-4
fileName: faqs-arkts-threading-model-4
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:33"
---
# TaskPool多线程如何共享对象

#### 问题现象

根据官方文档的描述，TaskPool内存是完全独立的，例如有一个后台任务需要执行数据库操作和网络请求功能，如果多次调用TaskPool执行后台任务是否意味着每次都需要初始化数据库和网络请求工具类？有什么方法可以在线程间共享工具类初始化的数据？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/HTpykkppTl2N0VXaPZbezA/zh-cn_image_0000002629058994.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=65311EB24375C86594CF1EF2350401578BA714F4437CB672BE7D00CD5C02D1FA)

#### 背景知识

- 共享模块是进程内只会加载一次的模块，使用“use shared“这一指令来标记一个模块是否为共享模块。
- Sendable对象为可共享的，其跨线程前后指向同一个JS对象，如果其包含了JS或者Native内容，均可以直接共享，如果底层是Native实现的，则需要考虑线程安全性。

#### 解决方案

可以使用共享模块内导出Sendable对象来实现进程单例，从而达到线程间共享对象。

- SharedModule.ets共享对象定义文件。
  ```
  // 共享模块sharedModule.ets
  import { ArkTSUtils } from '@kit.ArkTS';
  
  // 声明当前模块为共享模块，只能导出可Sendable数据
  'use shared';
  
  // 共享模块，SingletonA全局唯一
  @Sendable
  class SingletonA {
    private count_: number = 0;
    lock_: ArkTSUtils.locks.AsyncLock = new ArkTSUtils.locks.AsyncLock();
  
    public async getCount(): Promise<number> {
      return this.lock_.lockAsync(() => {
        return this.count_;
      });
    }
  
    public async increaseCount() {
      // 异步锁中自增count
      await this.lock_.lockAsync(() => {
        this.count_++;
      });
    }
  }
  
  // 导出单例共享对象
  export const singletonA = new SingletonA();
  ```
- TaskToolSharedPage.ets主线程和线程池访问共享对象页面。
  ```
  import { taskpool } from '@kit.ArkTS';
  import { singletonA } from './SharedModule';
  
  @Concurrent
  async function increaseCount() {
    await singletonA.increaseCount();
    let count:number = await singletonA.getCount();
    console.info(`SharedModule: count is: ${count}`);
  }
  
  @Concurrent
  async function printCount() {
    let count:number = await singletonA.getCount();
    console.info(`SharedModule: count is: ${count}`);
  }
  
  @Entry
  @Component
  struct TaskToolSharedPage {
  
    build() {
      Row() {
        Column() {
          Button('MainThread print count')
            .onClick(async () => {
              try {
                await printCount();
              } catch (err) {
                console.error(`MainThread print count.errCode is ${err.code}, message is ${err.message}`);
              }
            })
            .margin({top:20});
          Button('Taskpool print count')
            .onClick(async () => {
              try {
                await taskpool.execute(printCount);
              } catch (err) {
                console.error(`Taskpool print count.errCode is ${err.code}, message is ${err.message}`);
              }
            })
            .margin({top:20});
          Button('MainThread increase count')
            .onClick(async () => {
              try {
                await increaseCount();
                let count:number = await singletonA.getCount();
                console.info(`MainThread SharedModule: count is: ${count}`);
              } catch (err) {
                console.error(`MainThread increase count.errCode is ${err.code}, message is ${err.message}`);
              }
            })
            .margin({top:20});
          Button('Taskpool increase count')
            .onClick(async () => {
              try {
                await taskpool.execute(increaseCount);
                let count:number = await singletonA.getCount();
                console.info(`Taskpool SharedModule: count is: ${count}`);
              } catch (err) {
                console.error(`Taskpool increase count.errCode is ${err.code}, message is ${err.message}`);
              }
            })
            .margin({top:20});
        }
        .width('100%');
      }
      .height('100%');
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/K6QTkuSkS6OEajSBYheqsA/zh-cn_image_0000002628899076.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3029A119405019075EE2B78539FAD6889D0CB707162572F5293CF30C4A1FF84)
