---
title: "RawFile64"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfile64
fileName: capi-rawfile-rawfile64
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:57:20"
---
# RawFile64

```
typedef struct RawFile64 RawFile64
```

#### Overview

RawFile64 represents an opened rawfile object, used to access large files of 2 GB or larger. It is obtained through the [OH_ResourceManager_OpenRawFile64](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawfile64) function, and must be closed and released by calling [OH_ResourceManager_CloseRawFile64](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_closerawfile64) after use.

**Since**: 11

**Related module:** [rawfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile)

**Header file**: [raw_file.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h)
