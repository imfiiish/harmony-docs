---
title: "Rcp_Timeout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___timeout
fileName: _rcp___timeout
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_Timeout

#### Overview

Request timeout configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [connectMs](#connectms) | Connection timeout interval. The default value is **60000**, in milliseconds. |
| uint32_t [transferMs](#transferms) | Transmission timeout interval. The default value is **60000**, in milliseconds. |

#### Struct Member Variable Description

#### connectMs

```
uint32_t Rcp_Timeout::connectMs
```

Description

Connection timeout interval. The default value is **60000**, in milliseconds.

#### transferMs

```
uint32_t Rcp_Timeout::transferMs
```

Description

Transmission timeout interval. The default value is **60000**, in milliseconds.
