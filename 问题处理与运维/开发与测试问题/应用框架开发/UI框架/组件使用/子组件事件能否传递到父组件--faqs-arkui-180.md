---
title: "子组件事件能否传递到父组件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-180
fileName: faqs-arkui-180
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:33"
---
# 子组件事件能否传递到父组件

ArkUI目前不支持直接的事件传递链机制。可以通过状态同步@Link或@Provide和@Consume进行父子组件间的状态通知，结合@Watch将状态变量的修改在组件间传递，实现类似功能。

**参考链接**

[@Link装饰器：父子双向同步](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-link)

[@Provide装饰器和@Consume装饰器：与后代组件双向同步](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-provide-and-consume)

[@Watch装饰器：状态变量更改通知](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-watch)
