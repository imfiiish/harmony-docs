---
title: "Rcp_TracingConfiguration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___tracing_configuration
fileName: _rcp___tracing_configuration
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_TracingConfiguration

#### Overview

Request tracing configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool [verbose](#verbose) | Indicates whether to record detailed logs for an ongoing request. The options are **true** (yes) and **false** (no). The default value is **false**. If the corresponding option is enabled in **infoToCollect**, collection is performed automatically. |
| [Rcp_InfoToCollect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___info_to_collect) [infoToCollect](#infotocollect) | Request processing events to be collected. You can check the response object for collected events. |
| bool [collectTimeInfo](#collecttimeinfo) | Indicates whether to collect request timer information. The options are **true** (yes) and **false** (no). The default value is **false**. |
| [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler) [httpEventsHandler](#httpeventshandler) | Callback function for listening for various HTTP events. |

#### Struct Member Variable Description

#### collectTimeInfo

```
bool Rcp_TracingConfiguration::collectTimeInfo
```

**Description**

Indicates whether to collect request timer information. The options are **true** (yes) and **false** (no). The default value is **false**.

#### httpEventsHandler

```
Rcp_EventsHandler Rcp_TracingConfiguration::httpEventsHandler
```

**Description**

Callback function for listening for various HTTP events.

#### infoToCollect

```
Rcp_InfoToCollect Rcp_TracingConfiguration::infoToCollect
```

**Description**

Request processing events to be collected. You can check the response object for collected events.

#### verbose

```
bool Rcp_TracingConfiguration::verbose
```

**Description**

Indicates whether to record detailed logs for an ongoing request. The options are **true** (yes) and **false** (no). The default value is **false**. If the corresponding option is enabled in **infoToCollect**, collection is performed automatically.
