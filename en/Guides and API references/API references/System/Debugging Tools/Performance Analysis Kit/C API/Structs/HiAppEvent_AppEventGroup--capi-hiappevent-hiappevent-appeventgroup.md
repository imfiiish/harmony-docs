---
title: "HiAppEvent_AppEventGroup"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-hiappevent-appeventgroup
fileName: capi-hiappevent-hiappevent-appeventgroup
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:20"
---
# HiAppEvent_AppEventGroup

```
typedef struct HiAppEvent_AppEventGroup {...} HiAppEvent_AppEventGroup
```

#### Overview

Defines a group of event information used to manage and organize event information with the same name. This structure contains the name of the event group, an array of individual event information grouped by name, and the length of the event array.

**Since**: 12

**Related module**: [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent)

**Header file**: [hiappevent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* name | Pointer to the event name. |
| const struct HiAppEvent_AppEventInfo* appEventInfos | Pointer to the array of events with the same event name. |
| uint32_t infoLen | Length of the event array. |
