---
title: "Rcp_DebugInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___debug_info
fileName: _rcp___debug_info
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:38"
---
# Rcp_DebugInfo

#### Overview

Structure of the debugging information stored in [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response).

**Since**: 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_DebugEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_debugevent) [type](#type) | Debugging event type. |
| [Rcp_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___buffer) [data](#data) | Debugging information. |
| struct [Rcp_DebugInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___debug_info) * [next](#next) | Pointer to the next [Rcp_DebugInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___debug_info) in the data chain. |

#### Struct Member Variable Description

#### data

```
Rcp_Buffer Rcp_DebugInfo::data
```

**Description**

Debugging information.

#### next

```
struct Rcp_DebugInfo* Rcp_DebugInfo::next
```

**Description**

Pointer to the next [Rcp_DebugInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___debug_info) in the data chain.

#### type

```
Rcp_DebugEvent Rcp_DebugInfo::type
```

**Description**

Debugging event type.
