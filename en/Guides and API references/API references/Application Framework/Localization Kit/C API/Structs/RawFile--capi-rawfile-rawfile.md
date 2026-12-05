---
title: "RawFile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfile
fileName: capi-rawfile-rawfile
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:57:10"
---
# RawFile

```
typedef struct RawFile RawFile
```

#### Overview

RawFile represents an opened rawfile object. It is obtained through the [OH_ResourceManager_OpenRawFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawfile) function, and must be closed and released by calling [OH_ResourceManager_CloseRawFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_closerawfile) after use.

**Since**: 8

**Related module**: [rawfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile)

**Header file**: [raw_file.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h)
