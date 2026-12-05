---
title: "在onInterceptRequest接口中，如何异步处理响应数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-82
fileName: faqs-arkweb-82
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:21"
---
# 在onInterceptRequest接口中，如何异步处理响应数据

可以使用[setResponseIsReady](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-webresourceresponse#setresponseisready9)设置资源响应数据是否已经就绪。例如，在异步获取数据后，需调用`setResponseIsReady(true)`通知系统响应数据已准备就绪，具体可参考[onInterceptRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptrequest9)示例代码。
