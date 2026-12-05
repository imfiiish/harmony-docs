---
title: "是否支持对页面等ArkUI组件相关元素进行插桩"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-378
fileName: faqs-arkui-378
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# 是否支持对页面等ArkUI组件相关元素进行插桩

ArkUI相关的接口在编译时会进行转换，开发态使用的对象或方法在运行时可能不存在。由于ArkUI组件在编译时会被转换为不同形态，导致运行时无法定位原始声明，因此，Aspect类提供的插桩和替换接口不适用于ArkUI组件相关元素。
