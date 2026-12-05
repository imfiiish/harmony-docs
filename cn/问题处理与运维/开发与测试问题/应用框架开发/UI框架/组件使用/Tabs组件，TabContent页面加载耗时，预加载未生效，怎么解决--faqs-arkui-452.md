---
title: "Tabs组件，TabContent页面加载耗时，预加载未生效，怎么解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-452
fileName: faqs-arkui-452
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# Tabs组件，TabContent页面加载耗时，预加载未生效，怎么解决

**问题分析**

[aboutToAppear()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear)被调用的时候Tabs组件尚未完成渲染，这会导致preloadItems方法预加载不存在的索引。

**解决方案**

TabContent中的[onWillShow()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabcontent#onwillshow12)方法能够实现预加载功能，但是Tabs每次切换时都会触发onWillShow()回调，需要做节流处理。
