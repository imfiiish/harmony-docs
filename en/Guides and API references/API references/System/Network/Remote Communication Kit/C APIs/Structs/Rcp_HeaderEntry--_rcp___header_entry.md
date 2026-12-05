---
title: "Rcp_HeaderEntry"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry
fileName: _rcp___header_entry
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_HeaderEntry

#### Overview

All key-value pairs in the request or response header.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char * [key](#key) | Key. If you want to support all predefined options of **content-type** in your **content-type** customization, ensure that the key contains **content-type** in lowercase. |
| [Rcp_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_value) * [value](#value) | Value. |
| struct [Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry) * [next](#next) | Pointer to the next key-value pair [Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry) in the data chain. |

#### Struct Member Variable Description

#### key

```
char* Rcp_HeaderEntry::key
```

**Description**

Key. If you want to support all predefined options of **content-type** in your **content-type** customization, ensure that the key contains **content-type** in lowercase.

#### next

```
struct Rcp_HeaderEntry* Rcp_HeaderEntry::next
```

**Description**

Pointer to the next key-value pair [Rcp_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___header_entry) in the data chain.

#### value

```
Rcp_HeaderValue* Rcp_HeaderEntry::value
```

**Description**

Value of a key-value pair in the header.
