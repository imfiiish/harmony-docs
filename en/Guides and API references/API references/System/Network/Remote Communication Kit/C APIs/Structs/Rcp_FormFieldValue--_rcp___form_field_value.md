---
title: "Rcp_FormFieldValue"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value
fileName: _rcp___form_field_value
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_FormFieldValue

#### Overview

Simple form data field value. For details, please refer to [Rcp_Form](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_form) and [Rcp_MultipartFormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___multipart_form_field_value).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_FormValueType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_formvaluetype) [type](#type) | Data type used in the union structure. |
| union { uint8_t [varBool](#varbool); int32_t [varInt32](#varint32); int64_t [varInt64](#varint64); double [varDouble](#vardouble); [Rcp_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___buffer) [varStr](#varstr); } data | Boolean type. The value **0** indicates false, and a value greater than 0 indicates true. int32 type. int64 type. Double type. String type. |
| struct [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value) * [next](#next) | Pointer to the next [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value) in the data chain. |

#### Member Variable Description

#### next

```
struct Rcp_FormFieldValue* Rcp_FormFieldValue::next
```

**Description**

Pointer to the next [Rcp_FormFieldValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_value) in the data chain.

#### type

```
Rcp_FormValueType Rcp_FormFieldValue::type
```

**Description**

Data type used in the union structure.

#### varBool

```
uint8_t Rcp_FormFieldValue::varBool
```

**Description**

Boolean type. The value **0** indicates false, and a value greater than 0 indicates true.

#### varDouble

```
double Rcp_FormFieldValue::varDouble
```

**Description**

Double type.

#### varInt32

```
int32_t Rcp_FormFieldValue::varInt32
```

**Description**

int32 type.

#### varInt64

```
int64_t Rcp_FormFieldValue::varInt64
```

**Description**

int64 type.

#### varStr

```
Rcp_Buffer Rcp_FormFieldValue::varStr
```

**Description**

String type.
