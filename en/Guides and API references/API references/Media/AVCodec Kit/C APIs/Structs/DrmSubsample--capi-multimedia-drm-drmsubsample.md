---
title: "DrmSubsample"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-multimedia-drm-drmsubsample
fileName: capi-multimedia-drm-drmsubsample
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Structs"
updated: "2026-12-02 11:54:33"
---
# DrmSubsample

```
typedef struct DrmSubsample {...} DrmSubsample
```

#### Overview

The struct describes the subsample type.

**Since**: 12

**Related module**: [Multimedia_Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-multimedia-drm)

**Header file**: [native_cencinfo.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-cencinfo-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t clearHeaderLen | Length of the clear header. |
| uint32_t payLoadLen | Length of the encrypted payload. |
