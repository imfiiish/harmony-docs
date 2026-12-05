---
title: "OH_AVDataSource"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase-oh-avdatasource
fileName: capi-codecbase-oh-avdatasource
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Structs"
updated: "2026-12-02 11:54:05"
---
# OH_AVDataSource

```
typedef struct OH_AVDataSource {...} OH_AVDataSource
```

#### Overview

The struct describes a user-defined data source.

**Since**: 12

**Related module**: [CodecBase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase)

**Header file**: [native_avcodec_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t size | Total size of the data source, in bytes. |
| [OH_AVDataSourceReadAt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avdatasourcereadat) readAt | Callback for reading data from the data source. |
