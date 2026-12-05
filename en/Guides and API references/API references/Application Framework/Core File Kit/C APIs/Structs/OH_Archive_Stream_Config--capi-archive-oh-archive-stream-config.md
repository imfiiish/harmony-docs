---
title: "OH_Archive_Stream_Config"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-archive-oh-archive-stream-config
fileName: capi-archive-oh-archive-stream-config
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:58:43"
---
# OH_Archive_Stream_Config

```
typedef struct {...} OH_Archive_Stream_Config
```

#### Overview

Defines a struct for streaming compression configuration.

**Since**: 26.0.0

**Related module:** [Archive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-archive)

**File to include:** [oh_archive.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-archive-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t blockSize | Size of the memory block, in bytes. When [OH_Archive_CompressMethod](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_compressmethod) is set to **OH_ARCHIVE_COMPRESS_DEFLATE**, the memory block size must be greater than or equal to 32,768 bytes. **Since:** 26.0.0 |
| int32_t threadNum | Number of threads. The value must be a positive integer. If the value is greater than the number of device cores, the number of device cores is used. **Since:** 26.0.0 |
| [OH_Archive_StreamChecksumAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_streamchecksumalg) checksum | Hash algorithm used to calculate the checksum. **Since:** 26.0.0 |
| [OH_Archive_CompressMethod](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_compressmethod) method | Compression algorithm. Only **OH_ARCHIVE_COMPRESS_DEFLATE** can be used for streaming compression and streaming decompression. **Since:** 26.0.0 |
