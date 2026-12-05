---
title: "eventId一样时，Emitter多次调用on是否能注册多个回调"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-7
fileName: faq-basics-service-kit-7
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:18"
---
# eventId一样时，Emitter多次调用on是否能注册多个回调

**解决方案**

针对同一个eventId多次注册订阅时，若关联的回调对象为同一个，则只会生效第一次注册的回调对象，若关联的回调对象不同，则多个回调对象均生效，由on的顺序决定回调顺序。使用off注销时，eventId与回调对象需配对，否则回调注销失败。

**参考资料**

[events.emitter (Emitter)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-emitter)
