---
title: "Router路由跳转页面失败，可能有哪些原因"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-389
fileName: faqs-arkui-389
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# Router路由跳转页面失败，可能有哪些原因

**1.har包中的page，未使用命名路由跳转**

HAR包中不支持在配置文件中声明pages页面，但是可以包含page并通过命名路由跳转，可参考：[命名路由](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-routing#命名路由)。

**2.import导入问题**

检查是否正确import目标页面，可以参考[命名路由](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-routing#命名路由)的配置进行排查。
