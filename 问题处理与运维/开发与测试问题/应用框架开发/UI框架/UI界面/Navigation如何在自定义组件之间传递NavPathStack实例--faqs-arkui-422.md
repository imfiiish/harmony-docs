---
title: "Navigation如何在自定义组件之间传递NavPathStack实例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-422
fileName: faqs-arkui-422
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# Navigation如何在自定义组件之间传递NavPathStack实例

- 方式一：通过@Provide和@Consume装饰器，将NavPathStack实例传递给子页面。
- 方式二：子页面通过OnReady回调获取。
- 方式三：通过全局的AppStorage接口设置获取。
- 方式四：通过自定义组件查询接口获取，参考queryNavigationInfo。
