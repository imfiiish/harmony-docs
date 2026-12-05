---
title: "元服务H5页面中如何调用系统API或三方SDK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-76
fileName: faqs-technology-76
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:28"
---
# 元服务H5页面中如何调用系统API或三方SDK

#### 问题现象

元服务H5页面中如何调用系统API或三方SDK，有什么限制？

#### 解决方案

元服务H5页面调用系统API或三方SDK主要有如下两种方式

方式一：使用[JS SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/develop-atomicserviceenhancedweb#js-sdk)，可以在H5页面中直接调用[API接口](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-atomicserviceenhancedweb)实现相关功能。

方式二：当JS SDK未封装所需能力或场景相对复杂时，也可通过路由跳转到ArkTS页面执行操作，具体可参考[元服务H5调用ArkTS页面方法](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-59)。

元服务H5页面不支持直接调用三方SDK，需要通过ArkTS桥接或JS SDK封装。同时被调用的SDK需要满足如下限制，否则会影响元服务上架：

- 仅支持元服务API集内的三方SDK。
- 在配置隐私政策中声明使用的三方SDK。
- 集成后满足元服务包大小限制。
