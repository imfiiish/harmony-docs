---
title: "HarmonyOS是否限制App进程fork子进程，是否允许app里自带的可执行文件运行（fork+exec）执行，并通过ptrace方式读取自身进程？这种方式以后是否会限制并禁止"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-112
fileName: faqs-ability-112
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:34"
---
# HarmonyOS是否限制App进程fork子进程，是否允许app里自带的可执行文件运行（fork+exec）执行，并通过ptrace方式读取自身进程？这种方式以后是否会限制并禁止

**解决方案**

系统限制普通应用直接进行Fork进程操作；手机产品不允许普通应用直接创建进程。
