---
title: "Rcp_HeaderValue"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value
fileName: _rcp___header_value
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_HeaderValue

#### Overview

Value type of a mapped value in a request or response header.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char * [value](#value) | Value of a key-value pair in the header. |
| struct [Rcp_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value) * [next](#next) | Pointer to the next [Rcp_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value) in the data chain. |

#### Struct Member Variable Description

#### next

```
struct Rcp_HeaderValue* Rcp_HeaderValue::next
```

**Description**

Pointer to the next [Rcp_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value) in the data chain.

#### value

```
char* Rcp_HeaderValue::value
```

**Description**

Value of a key-value pair in the header.
