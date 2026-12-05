---
title: "HiAppEvent_AppEventInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-hiappevent-appeventinfo
fileName: capi-hiappevent-hiappevent-appeventinfo
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:18"
---
# HiAppEvent_AppEventInfo

```
typedef struct HiAppEvent_AppEventInfo {...} HiAppEvent_AppEventInfo
```

#### Overview

Defines a struct for the information about a single event, including the domain, name, type, and custom parameter list in JSON string format.

**Since**: 12

**Related module**: [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent)

**Header file**: [hiappevent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* domain | Event domain. It indicates the business domain or functional module to which the event belongs, used for event classification and management. |
| const char* name | Event name. It is used together with **domain** to uniquely identify a specific event. |
| enum [EventType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h#eventtype) type | Event type. |
| const char* params | Event parameter list in JSON format string. |
