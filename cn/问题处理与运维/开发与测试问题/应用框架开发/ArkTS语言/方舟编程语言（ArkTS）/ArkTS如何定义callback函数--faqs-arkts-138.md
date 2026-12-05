---
title: "ArkTS如何定义callback函数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-138
fileName: faqs-arkts-138
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:42"
---
# ArkTS如何定义callback函数

定义一个callback函数的样例，参考代码如下：

1. 定义回调函数
  ```
  // Define 2 parameters on the page, return empty callback function
  myCallback: (a: number,b: string) => void = () => {}
  ```
2. 在使用时进行初始化赋值
  ```
  aboutToAppear() {
    // Initialization of callback function
    this.myCallback = (a,b) => {
      console.info(`handle myCallback a=${a},b=${b}`)
    }
  }
  ```
