---
title: "通过公共事件服务CES发布、订阅事件，发布事件达到一定数量后，订阅者接收不到发布的事件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-15
fileName: faq-basics-service-kit-15
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:19"
---
# 通过公共事件服务CES发布、订阅事件，发布事件达到一定数量后，订阅者接收不到发布的事件

通过commonEventManager.createSubscriber()创建订阅者时，需要保存返回的订阅者对象subscriber。应用切换后台之后，如果预测能回收的对象尺寸大于2M会触发一次[Full GC](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gc-introduction#hpp-gc的类型)，未保存的subscriber会被清理掉，进而导致订阅取消、收不到数据。

**参考链接**

[动态订阅公共事件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/common-event-subscription)
