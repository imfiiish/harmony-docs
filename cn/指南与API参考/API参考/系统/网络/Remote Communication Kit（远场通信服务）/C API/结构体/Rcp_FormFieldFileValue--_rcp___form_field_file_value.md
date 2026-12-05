---
title: "Rcp_FormFieldFileValue"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___form_field_file_value
fileName: _rcp___form_field_file_value
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_FormFieldFileValue

#### 概述

表单字段文件值。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char [contentType](#contenttype) [[RCP_MAX_CONTENT_TYPE_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_max_content_type_len)] | 多部分表单数据内容类型。 |
| char [remoteFileName](#remotefilename) [[RCP_MAX_FILENAME_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_max_filename_len)] | 多部分表单数据远程文件名。 |
| [Rcp_ContentOrPathOrCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___content_or_path_or_callback) [contentOrPathOrCb](#contentorpathorcb) | 多部分表单数据内容。 |

#### 结构体成员变量说明

#### contentOrPathOrCb

```
Rcp_ContentOrPathOrCallback Rcp_FormFieldFileValue::contentOrPathOrCb
```

**描述**

多部分表单数据内容。

#### contentType

```
char Rcp_FormFieldFileValue::contentType[RCP_MAX_CONTENT_TYPE_LEN]
```

**描述**

多部分表单数据内容类型。

#### remoteFileName

```
char Rcp_FormFieldFileValue::remoteFileName[RCP_MAX_FILENAME_LEN]
```

**描述**

多部分表单数据远程文件名。
