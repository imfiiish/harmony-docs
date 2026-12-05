---
title: "ArkWeb_WebMessage*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-web-arkweb-webmessage8h
fileName: capi-web-arkweb-webmessage8h
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkWeb（方舟Web） > C API > 结构体"
updated: "2026-11-30 07:21:21"
---
# ArkWeb_WebMessage*

```
typedef struct ArkWeb_WebMessage* ArkWeb_WebMessagePtr
```

#### 概述

ArkWeb_WebMessage是用于跨上下文消息通信的Web消息结构体，定义了消息的基本格式和数据承载能力。该结构体是Web消息通信的基础数据单元，支持在Native代码和Web页面之间传递字符串和二进制数据。

**使用场景：**

用于在Native端和Web页面之间进行消息通信，例如：

- Native端向Web页面发送控制指令或数据。
- Web页面向Native端发送用户操作结果或请求数据。
- 跨上下文的异步消息传递和数据同步。

**起始版本：** 12

**相关模块：** [Web](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-web)

**所在头文件：** [arkweb_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkweb-type-h)
