---
title: "OH_HiAppEvent_ExternalLog"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-hiappevent-externallog
fileName: capi-hiappevent-hiappevent-externallog
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:33"
---
# OH_HiAppEvent_ExternalLog

```
typedef struct OH_HiAppEvent_ExternalLog {...} OH_HiAppEvent_ExternalLog
```

#### Overview

The **OH_HiAppEvent_ExternalLog** struct describes the **external_log** fault file information, including the file path, file generation timestamp, file size, and system event type.

**Since:** 26.0.1

**Related module**: [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent)

**Header file**: [hiappevent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* filePath | Fault file path. |
| long long generationTs | Fault file generation timestamp. |
| long fileSize | Fault file size, in KB. |
| [OH_HiAppEvent_SysEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h) event | System event type. |
