---
title: "如何监听Navigation页面栈变化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-414
fileName: faqs-arkui-414
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# 如何监听Navigation页面栈变化

通过[uiObserver.on('navDestinationSwitch')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-observer#uiobserveronnavdestinationswitch12-1)方法，可以监听Navigation的页面切换事件，当Navigation组件发生页面跳转时触发该事件，典型场景包括页面访问统计、页面生命周期管理等。
