---
title: "OH_AVDataSourceExt"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase-oh-avdatasourceext
fileName: capi-codecbase-oh-avdatasourceext
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Structs"
updated: "2026-12-02 11:54:11"
---
# OH_AVDataSourceExt

```
typedef struct OH_AVDataSourceExt {...} OH_AVDataSourceExt
```

#### Overview

The struct describes a user-defined data source. User-defined data can be passed to its callback functions through the **userData** parameter.

**Since**: 20

**Related module**: [CodecBase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase)

**Header file**: [native_avcodec_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t size | Total size of the data source, in bytes. |
| [OH_AVDataSourceReadAtExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avdatasourcereadatext) readAt | Callback for reading data from the data source. |
