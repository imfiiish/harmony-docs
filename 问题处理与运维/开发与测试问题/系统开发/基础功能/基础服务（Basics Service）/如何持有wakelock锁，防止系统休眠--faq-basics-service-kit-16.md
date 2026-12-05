---
title: "如何持有wakelock锁，防止系统休眠"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-16
fileName: faq-basics-service-kit-16
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:20"
---
# 如何持有wakelock锁，防止系统休眠

调用runningLock.create接口创建RunningLock锁。使用[hold()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-runninglock#hold9)接口设置锁定持续时间，期间系统不会休眠。锁超时后，若未设置其他RunningLock，锁自动释放，系统进入休眠状态。

**参考链接**

[RunningLock锁](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-runninglock)
