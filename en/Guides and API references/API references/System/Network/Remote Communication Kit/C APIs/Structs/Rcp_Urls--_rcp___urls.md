---
title: "Rcp_Urls"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___urls
fileName: _rcp___urls
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_Urls

#### Overview

URLs, which are used to determine whether a host is using a proxy.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char * [url](#url) | Matched URL. |
| struct [Rcp_Urls](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___urls) * [next](#next) | Pointer to the next [Rcp_Urls](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___urls) in the data chain. |

#### Struct Member Variable Description

#### next

```
struct Rcp_Urls* Rcp_Urls::next
```

**Description**

Pointer to the next [Rcp_Urls](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___urls) in the data chain.

#### url

```
const char* Rcp_Urls::url
```

**Description**

Matched URL.
