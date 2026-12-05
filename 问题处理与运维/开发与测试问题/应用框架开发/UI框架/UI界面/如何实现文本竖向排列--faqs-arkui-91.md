---
title: "如何实现文本竖向排列"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-91
fileName: faqs-arkui-91
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# 如何实现文本竖向排列

可以通过设置Text组件宽度width与字号一致的方式实现。参考代码如下：

```
@Entry
@Component
struct Index {
  private message: string = 'This document is suitable for beginners in application development. By building a simple application with page jump/return function, quickly understand the main files of the project directory and familiarize yourself with the application development process.';
  build() {
    Column() {
      Text(this.message)
        .fontSize(13)
        .width(13)
    }
  }
}
```
