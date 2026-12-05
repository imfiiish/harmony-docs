---
title: "OH_Archive_StreamInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-archive-oh-archive-streaminfo
fileName: capi-archive-oh-archive-streaminfo
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:58:43"
---
# OH_Archive_StreamInfo

```
typedef struct {...} OH_Archive_StreamInfo
```

#### Overview

Defines a struct for compression and decompression of streaming information.

**Since**: 26.0.0

**Related module:** [Archive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-archive)

**File to include:** [oh_archive.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-archive-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t totalInSize | Size of the input data before compression/decompression, in bytes. **Since:** 26.0.0 |
| uint64_t totalOutSize | Size of the output data after compression/decompression, in bytes. **Since:** 26.0.0 |
| uint32_t checksum | Checksum of the uncompressed data. When [OH_Archive_StreamChecksumAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_streamchecksumalg) is set to **OH_ARCHIVE_NO_CHECKSUM**, the checksum is 0. **Since:** 26.0.0 |
