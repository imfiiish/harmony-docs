---
title: "Rcp_RequestCookieEntry"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry
fileName: _rcp___request_cookie_entry
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_RequestCookieEntry

#### Overview

All cookie key-value pairs in the request.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char * [key](#key) | Key in a cookie key-value pair. |
| char * [value](#value) | Value in a cookie key-value pair. |
| struct [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry) * [next](#next) | Pointer to the next [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry) in the data chain. |

#### Struct Member Variable Description

#### key

```
char* Rcp_RequestCookieEntry::key
```

**Description**

Key in a cookie key-value pair.

#### next

```
struct Rcp_RequestCookieEntry* Rcp_RequestCookieEntry::next
```

**Description**

Pointer to the next [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request_cookie_entry) in the data chain.

#### value

```
char* Rcp_RequestCookieEntry::value
```

**Description**

Value in a cookie key-value pair.
