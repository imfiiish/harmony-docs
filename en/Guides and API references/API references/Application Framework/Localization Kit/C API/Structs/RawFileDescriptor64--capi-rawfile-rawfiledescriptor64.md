---
title: "RawFileDescriptor64"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfiledescriptor64
fileName: capi-rawfile-rawfiledescriptor64
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:56:55"
---
# RawFileDescriptor64

```
typedef struct {...} RawFileDescriptor64
```

#### Overview

Provides rawfile file descriptor information, including the file descriptor of the rawfile, its start position in the HAP package, and its file length. Supports files larger than 2GB.

Obtain the descriptor through [OH_ResourceManager_GetRawFileDescriptor64](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_getrawfiledescriptor64), and call [OH_ResourceManager_ReleaseRawFileDescriptor64](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_releaserawfiledescriptor64) to release the file descriptor resource after use.

**Since**: 11

**Related module**: [rawfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile)

**Header file**: [raw_file.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int fd | File descriptor of the rawfile. |
| int64_t start | Start position of the rawfile in the HAP package, in bytes. |
| int64_t length | Length of the rawfile, in bytes. |
