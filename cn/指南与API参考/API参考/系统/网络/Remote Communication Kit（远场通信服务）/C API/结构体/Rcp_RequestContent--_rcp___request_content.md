---
title: "Rcp_RequestContent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request_content
fileName: _rcp___request_content
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_RequestContent

#### 概述

请求的内容。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_ContentType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_contenttype) [type](#type) | 表示union中使用的数据类型。 |
| union { [Rcp_Buffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___buffer) [contentStr](#contentstr); [Rcp_Form](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_form) * [form](#form); [Rcp_MultipartForm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_multipartform) * [multipartForm](#multipartform); [Rcp_GetDataCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_getdatacallback) [getDataCallback](#getdatacallback); } data | contentStr：文本。 form：表单。 multipartForm：多部分表单。 getDataCallback：使用回调函数获取数据。 |

#### 结构体成员变量说明

#### contentStr

```
Rcp_Buffer Rcp_RequestContent::contentStr
```

**描述**

字符串内容。

#### form

```
Rcp_Form* Rcp_RequestContent::form
```

**描述**

表单内容。

#### getDataCallback

```
Rcp_GetDataCallback Rcp_RequestContent::getDataCallback
```

**描述**

回调函数。

#### multipartForm

```
Rcp_MultipartForm* Rcp_RequestContent::multipartForm
```

**描述**

多部分表单内容。

#### type

```
Rcp_ContentType Rcp_RequestContent::type
```

**描述**

表示union中使用的数据类型。
