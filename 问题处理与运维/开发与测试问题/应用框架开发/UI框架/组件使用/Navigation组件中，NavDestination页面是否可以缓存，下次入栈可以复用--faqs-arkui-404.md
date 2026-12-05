---
title: "Navigation组件中，NavDestination页面是否可以缓存，下次入栈可以复用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-404
fileName: faqs-arkui-404
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# Navigation组件中，NavDestination页面是否可以缓存，下次入栈可以复用

**问题描述**

NavDestination是否有缓存页面的功能，每次pushStack后都要刷新页面。

**解决措施**

NavDestination不支持缓存功能，页面出栈后会被销毁。
