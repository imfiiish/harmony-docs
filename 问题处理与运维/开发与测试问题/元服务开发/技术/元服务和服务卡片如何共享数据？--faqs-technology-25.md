---
title: "元服务和服务卡片如何共享数据？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-25
fileName: faqs-technology-25
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:24"
---
# 元服务和服务卡片如何共享数据？

可以通过用户首选项（Preferences）来共享，双方指定使用相同的Preferences实例的名称。但是需要注意的是，应用首次调用getPreferences接口获取某个Preferences实例后，该实例会被缓存起来，后续再次getPreferences时不会再次从持久化文件中读取，直接从缓存中获取Preferences实例；所以多个进程持有同一个首选项文件时，需要订阅进程间数据变更事件，在on('multiProcessChange')回调方法中调用removePreferencesFromCache从缓存中移除指定的Preferences实例，然后再重新获取Preferences实例。

**参考链接**

[通过用户首选项实现数据持久化](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-data-persistence-by-preferences)
