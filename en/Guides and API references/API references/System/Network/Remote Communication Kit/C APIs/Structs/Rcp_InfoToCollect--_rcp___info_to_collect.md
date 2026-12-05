---
title: "Rcp_InfoToCollect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___info_to_collect
fileName: _rcp___info_to_collect
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_InfoToCollect

#### Overview

Request processing events to be collected. You can check the response object for collected events.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool [textual](#textual) | Indicates whether to collect text events. The options are **true** (yes) and **false** (no). The default value is **false**. |
| bool [incomingHeader](#incomingheader) | Indicates whether to collect header transfer-in events. The options are **true** (yes) and **false** (no). The default value is **false**. |
| bool [outgoingHeader](#outgoingheader) | Indicates whether to collect header transfer-out events. The options are **true** (yes) and **false** (no). The default value is **false**. |
| bool [incomingData](#incomingdata) | Indicates whether to collect data transfer-in events. The options are **true** (yes) and **false** (no). The default value is **false**. |
| bool [outgoingData](#outgoingdata) | Indicates whether to collect data transfer-out events. The options are **true** (yes) and **false** (no). The default value is **false**. |
| bool [incomingSslData](#incomingssldata) | Indicates whether to collect SSL/TLS data transfer-in events. The options are **true** (yes) and **false** (no). The default value is **false**. |
| bool [outgoingSslData](#outgoingssldata) | Indicates whether to collect SSL/TLS data transfer-out events. The options are **true** (yes) and **false** (no). The default value is **false**. |

#### Struct Member Variable Description

#### incomingData

```
bool Rcp_InfoToCollect::incomingData
```

**Description**

Indicates whether to collect data transfer-in events. The options are **true** (yes) and **false** (no). The default value is **false**.

#### incomingHeader

```
bool Rcp_InfoToCollect::incomingHeader
```

**Description**

Indicates whether to collect HTTP header transfer-in events. The options are **true** (yes) and **false** (no). The default value is **false**.

#### incomingSslData

```
bool Rcp_InfoToCollect::incomingSslData
```

**Description**

Indicates whether to collect SSL/TLS data transfer-in events. The options are **true** (yes) and **false** (no). The default value is **false**.

#### outgoingData

```
bool Rcp_InfoToCollect::outgoingData
```

**Description**

Indicates whether to collect data transfer-out events. The options are **true** (yes) and **false** (no). The default value is **false**.

#### outgoingHeader

```
bool Rcp_InfoToCollect::outgoingHeader
```

**Description**

Indicates whether to collect header transfer-out events. The options are **true** (yes) and **false** (no). The default value is **false**.

#### outgoingSslData

```
bool Rcp_InfoToCollect::outgoingSslData
```

**Description**

Indicates whether to collect SSL/TLS data transfer-out events. The options are **true** (yes) and **false** (no). The default value is **false**.

#### textual

```
bool Rcp_InfoToCollect::textual
```

**Description**

Indicates whether to collect text events. The options are **true** (yes) and **false** (no). The default value is **false**.
