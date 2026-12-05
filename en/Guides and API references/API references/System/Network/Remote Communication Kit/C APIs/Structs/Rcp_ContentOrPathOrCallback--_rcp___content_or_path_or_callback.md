---
title: "Rcp_ContentOrPathOrCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___content_or_path_or_callback
fileName: _rcp___content_or_path_or_callback
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:28"
---
# Rcp_ContentOrPathOrCallback

#### Overview

Simple form data field value used in [Rcp_FormFieldFileValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_ContentOrPathOrCallbackType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_contentorpathorcallbacktype) [type](#type) | Data type used in the union structure. |
| union { [Rcp_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___buffer) [content](#content); char [path](#path) [[RCP_MAX_PATH_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_max_path_len)]; [Rcp_GetDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_getdatacallback) [callback](#callback); } data | **content**: text data. **path**: file path. **callback**: callback function used to obtain data. |

#### Struct Member Variable Description

#### callback

```
Rcp_GetDataCallback Rcp_ContentOrPathOrCallback::callback
```

**Description**

Callback function used to obtain data.

#### content

```
Rcp_Buffer Rcp_ContentOrPathOrCallback::content
```

**Description**

Text data.

#### path

```
char Rcp_ContentOrPathOrCallback::path[RCP_MAX_PATH_LEN]
```

**Description**

File path.

#### type

```
Rcp_ContentOrPathOrCallbackType Rcp_ContentOrPathOrCallback::type
```

**Description**

Data type used in the union structure.
