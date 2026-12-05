---
title: "Tabs是否支持懒加载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-431
fileName: faqs-arkui-431
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# Tabs是否支持懒加载

当SDK版本<=API18时，Tabs组件不支持懒加载，可以通过使用自定义TabBar与Swiper配合LazyForEach实现页面懒加载和释放。示例可参考：[页面懒加载和释放](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#示例13页面懒加载和释放)。

API19及之后，Tabs组件新增了[cachedMaxCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#cachedmaxcount19)属性，可设置子组件的最大缓存个数和缓存模式。在缓存范围外的子组件会进行释放。示例可参考：[释放Tabs子组件](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#示例18释放tabs子组件)**。**
