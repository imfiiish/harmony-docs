---
title: "Rcp_MultipartFormFieldValue"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value
fileName: _rcp___multipart_form_field_value
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_MultipartFormFieldValue

#### Overview

Multi-part form field value, which will be used in [Rcp_MultipartForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_multipartform).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_MultipartValueType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_multipartvaluetype) [type](#type) | Data type used in the union structure. |
| union { [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value) [formValue](#formvalue); [Rcp_FormFieldFileValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value) [formFileValue](#formfilevalue); } data | **formValue**: simple form data field value. **formFileValue**: simple form data field file value. |
| struct [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value) * [next](#next) | Pointer to the next [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value) in the data chain. |

#### Struct Member Variable Description

#### formFileValue

```
Rcp_FormFieldFileValue Rcp_MultipartFormFieldValue::formFileValue
```

**Description**

Simple form data field file value.

#### formValue

```
Rcp_FormFieldValue Rcp_MultipartFormFieldValue::formValue
```

**Description**

Simple form data field value.

#### next

```
struct Rcp_MultipartFormFieldValue* Rcp_MultipartFormFieldValue::next
```

**Description**

Pointer to the next [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value) in the data chain.

#### type

```
Rcp_MultipartValueType Rcp_MultipartFormFieldValue::type
```

**Description**

Data type used in the union structure.
