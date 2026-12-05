---
title: "是否有让进程睡眠的API"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-function-flow-runtime-2
fileName: faqs-function-flow-runtime-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > 任务并发调度（Function Flow Runtime）"
updated: "2026-10-27 03:20:28"
---
# 是否有让进程睡眠的API

#### 问题现象

HarmonyOS中是否有让进程睡眠的API？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/8DusLpmmQyCqn3gnN_zT1g/zh-cn_image_0000002628899080.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121414Z&HW-CC-Expire=31536000000&HW-CC-Sign=04D1BE511517A782517EC39A7DFE57188538A164D95EB901B9794DF1B99C8C6F)

#### 背景知识

[setTimeout](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-timer#settimeout)可以设置一个定时器，该定时器在定时器到期后执行一个函数。

#### 解决方案

HarmonyOS中未直接提供进程睡眠的API。

方案一：可以通过setTimeout方法间接实现睡眠效果，参考如下sleep方法。

方案二：使用Atomics.wait来达到sleep效果，参考如下sleepAtomics方法。

```
@Entry
@Component
struct SleepPage {
  @State message: string = 'Hello World';

  // 睡眠等待方法，time为睡眠时间，单位毫秒
  sleep(time: number): Promise<void> {
    return new Promise(resolve => setTimeout(resolve, time));
  }

  sleepAtomics(time: number) {
    let sharedBuf = new SharedArrayBuffer(4);
    let sharedArr = new Int32Array(sharedBuf);
    Atomics.wait(sharedArr, 0, 0, time);
    this.message = 'Atomics 3000';
  }

  build() {
    Column() {
      Text(this.message)
        .id('SleepPageHelloWorld')
        .fontSize('50fp')
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .onClick(() => {
          this.message = 'Welcome';
        })
      Button('Sleep修改message')
        .onClick(async () => {
          // 等待3秒
          await this.sleep(3000);
          this.message = 'SLEEP 3000';
        })
        .margin({ top: 20 });

      Button('sleepAtomics修改message')
        .onClick(async () => {
          // 等待3秒
          this.sleepAtomics(3000);
        })
        .margin({ top: 20 });
    }
    .height('100%')
    .width('100%');
  }
}
```
