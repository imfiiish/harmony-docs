---
title: "Rcp_CookieAttributeEntry"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry
fileName: _rcp___cookie_attribute_entry
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:32"
---
# Rcp_CookieAttributeEntry

#### Overview

Response cookie attribute entry.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char * [key](#key) | Key. |
| const char * [value](#value) | Value. |
| struct [Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) * [next](#next) | Pointer to the next [Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) in the data chain. |

#### Struct Member Variable Description

#### key

```
const char* Rcp_CookieAttributeEntry::key
```

**Description**

Key.

#### next

```
struct Rcp_CookieAttributeEntry* Rcp_CookieAttributeEntry::next
```

**Description**

Pointer to the next [Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___cookie_attribute_entry) in the data chain.

#### value

```
const char* Rcp_CookieAttributeEntry::value
```

**Description**

Value.
