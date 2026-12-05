---
title: "LocalStorage频繁读写复杂对象时性能变差的原因是什么？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-329
fileName: faqs-arkui-329
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# LocalStorage频繁读写复杂对象时性能变差的原因是什么？

LocalStorage的读写操作是同步的，读取或写入时程序会阻塞，直到操作完成，由于同步阻塞特性，频繁操作会导致主线程卡顿，特别是复杂对象需要序列化/反序列化时会产生额外开销，不推荐频繁修改复杂对象。
