---
title: "如何通过构建参数传入签名信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-81
fileName: faqs-compiling-and-building-81
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:09"
---
# 如何通过构建参数传入签名信息

如何通过构建参数传入签名信息，可参考：[准备申请签名所需文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-building-app#section6103553181714)。

流水线构建应用可以通过构建命令行传入签名参数，并在自定义构建任务时获取命令行构建参数，但不支持通过自定义任务更改签名的配置。 在编译时进行签名目前可以采取自定义任务的实现方式，在编译打包时插入一个自定义签名任务调用签名工具进行签名，同时屏蔽掉原有的签名流程，可参考：[API使用示例](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-build-expanding-sample)。
