---
title: "RawFileDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfiledescriptor
fileName: capi-rawfile-rawfiledescriptor
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:56:39"
---
# RawFileDescriptor

```
typedef struct {...} RawFileDescriptor
```

#### Overview

Provides the rawfile descriptor information, including the file descriptor of the rawfile, its start position in the HAP, and the file length.

Obtain the information by calling [OH_ResourceManager_GetRawFileDescriptorData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_getrawfiledescriptordata), and call [OH_ResourceManager_ReleaseRawFileDescriptorData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_releaserawfiledescriptordata) to release the file descriptor resource after use.

**Since**: 8

**Related module**: [rawfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile)

**Header file**: [raw_file.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int fd | File descriptor of the rawfile. |
| long start | Start position of the rawfile in the HAP package, in bytes. |
| long length | Length of the rawfile, in bytes. |
