---
title: "ArkWeb_Response_"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-web-arkweb-response
fileName: capi-web-arkweb-response
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkWeb（方舟Web） > C API > 结构体"
updated: "2026-11-30 07:20:15"
---
# ArkWeb_Response_

```
typedef struct ArkWeb_Response_ ArkWeb_Response
```

#### 概述

ArkWeb_Response是用于构建自定义HTTP响应的结构体，定义了响应状态码、响应头、响应体等核心字段。该结构体配合ArkWeb_ResourceHandler使用，在Scheme请求拦截场景中为被拦截的请求提供完整的HTTP响应数据，实现自定义的资源返回能力。

**起始版本：** 12

**相关模块：** [Web](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-web)

**系统能力：** SystemCapability.Web.Webview.Core

**所在头文件：** [arkweb_scheme_handler.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkweb-scheme-handler-h)
