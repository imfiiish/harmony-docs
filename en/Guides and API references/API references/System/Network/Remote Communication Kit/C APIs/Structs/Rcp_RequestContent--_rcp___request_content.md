---
title: "Rcp_RequestContent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_content
fileName: _rcp___request_content
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_RequestContent

#### Overview

Request content.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_ContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_contenttype) [type](#type) | Data type used in the union structure. |
| union { [Rcp_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___buffer) [contentStr](#contentstr); [Rcp_Form](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_form) * [form](#form); [Rcp_MultipartForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_multipartform) * [multipartForm](#multipartform); [Rcp_GetDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_getdatacallback) [getDataCallback](#getdatacallback); } data | **contentStr**: text. **form**: form data. **multipartForm**: multi-part form data. **getDataCallback**: data obtained through a callback function. |

#### Struct Member Variable Description

#### contentStr

```
Rcp_Buffer Rcp_RequestContent::contentStr
```

**Description**

String content.

#### form

```
Rcp_Form* Rcp_RequestContent::form
```

**Description**

Form content.

#### getDataCallback

```
Rcp_GetDataCallback Rcp_RequestContent::getDataCallback
```

**Description**

Callback function.

#### multipartForm

```
Rcp_MultipartForm* Rcp_RequestContent::multipartForm
```

**Description**

Multi-part form content.

#### type

```
Rcp_ContentType Rcp_RequestContent::type
```

**Description**

Data type used in the union structure.
