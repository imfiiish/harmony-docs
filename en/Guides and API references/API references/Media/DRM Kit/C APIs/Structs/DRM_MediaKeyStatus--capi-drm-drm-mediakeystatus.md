---
title: "DRM_MediaKeyStatus"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-mediakeystatus
fileName: capi-drm-drm-mediakeystatus
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:12"
---
# DRM_MediaKeyStatus

```
typedef struct DRM_MediaKeyStatus {...} DRM_MediaKeyStatus
```

#### Overview

The struct describes the media key status.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t statusCount | Number of media key status items, indicating the number of valid elements in the statusName and statusValue arrays. The value range is [0, MAX_MEDIA_KEY_STATUS_COUNT]. |
| char statusName[MAX_MEDIA_KEY_STATUS_COUNT][MAX_MEDIA_KEY_STATUS_NAME_LEN] | Array of media key status names, with each row storing the name of a status. Common status names include "Usable", "Expired", "OutputRestricted", and so on, which are defined by the DRM solution. The array dimensions are defined by the MAX_MEDIA_KEY_STATUS_COUNT and MAX_MEDIA_KEY_STATUS_NAME_LEN macros. |
| char statusValue[MAX_MEDIA_KEY_STATUS_COUNT][MAX_MEDIA_KEY_STATUS_VALUE_LEN] | Array of media key status values, with each row storing the status value corresponding to statusName. The status value format is defined by the DRM solution and may contain information such as timestamps and levels. The array dimensions are defined by the MAX_MEDIA_KEY_STATUS_COUNT and MAX_MEDIA_KEY_STATUS_VALUE_LEN macros. |
