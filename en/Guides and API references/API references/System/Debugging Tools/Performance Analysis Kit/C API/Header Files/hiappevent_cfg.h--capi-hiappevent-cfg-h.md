---
title: "hiappevent_cfg.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-cfg-h
fileName: capi-hiappevent-cfg-h
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Header Files"
updated: "2026-12-02 12:02:20"
---
# hiappevent_cfg.h

#### Overview

Defines the configuration items of the event logging configuration function. To configure the application event logging functionality, you can directly use configuration item constants.

**File to include**: <hiappevent/hiappevent_cfg.h>

**Library**: libhiappevent_ndk.z.so

**System capability**: SystemCapability.HiviewDFX.HiAppEvent

**Since**: 8

**Related module**: [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent)

#### Summary

#### Macros

| Name | Description |
| --- | --- |
| [DISABLE](#disable) "disable" | Event logging switch. Default value: **false**. **true**: disables the logging function; **false**: enables the logging function. **Since:** 8 |
| [MAX_STORAGE](#max_storage) "max_storage" | Event file directory storage quota size. Default value: "10MB". **Since:** 8 |

#### Macro Description

#### DISABLE

```
#define DISABLE "disable"
```

**Description**

Whether to disable event logging. The default value is **false**. The value **true** means to disable the event logging function, and the value **false** means the opposite.

**Since**: 8

#### MAX_STORAGE

```
#define MAX_STORAGE "max_storage"
```

**Description**

Storage quota of the event file directory. Default value: "10MB".

**Since**: 8
