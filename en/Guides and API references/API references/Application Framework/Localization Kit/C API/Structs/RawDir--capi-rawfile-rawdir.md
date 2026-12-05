---
title: "RawDir"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawdir
fileName: capi-rawfile-rawdir
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:56:21"
---
# RawDir

```
typedef struct RawDir RawDir
```

#### Overview

RawDir represents an opened rawfile directory object, which can be used to traverse the directory and the files in it. It is obtained through [OH_ResourceManager_OpenRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawdir) and must be closed and released by calling [OH_ResourceManager_CloseRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_closerawdir) after use.

**Since**: 8

**Related module**: [rawfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile)

**Header file**: [raw_dir.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h)
