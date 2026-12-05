---
title: "如何查询应用进程的pid信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-81
fileName: faqs-ability-81
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:32"
---
# 如何查询应用进程的pid信息

可以通过以下两种方式获取：

- 方式一：通过以下命令查询应用进程信息。
  执行hdc shell命令，进入设备的命令行。执行“ps -ef”命令，查看所有正在运行的进程信息。
- 方式二：通过调用process相关接口查询。
  ```
  import { process } from '@kit.ArkTS';
  
  let pid = process.pid;
  ```
