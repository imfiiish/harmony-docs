---
title: "Navigation中pushPathByName与pushDestinationByName的区别"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-264
fileName: faqs-arkui-264
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# Navigation中pushPathByName与pushDestinationByName的区别

[pushDestinationByName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#pushdestinationbyname11)绑定上下文对象，调用时验证上下文是否一致，而[pushPathByName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#pushpathbyname10)不进行验证。

不同的窗口，运行的UIContext不同。在单窗口场景下使用时，两者仅返回值存在差异；跨窗口使用时需注意UIContext的匹配性。
