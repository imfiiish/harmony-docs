---
title: "DRM_OfflineMediakeyIdArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-offlinemediakeyidarray
fileName: capi-drm-drm-offlinemediakeyidarray
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:04"
---
# DRM_OfflineMediakeyIdArray

```
typedef struct DRM_OfflineMediakeyIdArray {...} DRM_OfflineMediakeyIdArray
```

#### Overview

The struct describes an array of offline media key IDs.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t idsCount | Number of offline media key IDs, that is, the number of valid elements in the idsLen and ids arrays. The value ranges from 0 to MAX_OFFLINE_MEDIA_KEY_ID_COUNT. |
| int32_t idsLen[MAX_OFFLINE_MEDIA_KEY_ID_COUNT] | Array of offline media key ID lengths. Each element indicates the number of bytes of valid data in the corresponding row of the ids array. The array length is defined by the MAX_OFFLINE_MEDIA_KEY_ID_COUNT macro. |
| uint8_t ids[MAX_OFFLINE_MEDIA_KEY_ID_COUNT][MAX_OFFLINE_MEDIA_KEY_ID_LEN] | Array of offline media key ID data, used to store the identifiers of offline media keys. Each row stores one key ID, and the valid length is specified by the corresponding element in idsLen. The array dimensions are defined by the MAX_OFFLINE_MEDIA_KEY_ID_COUNT and MAX_OFFLINE_MEDIA_KEY_ID_LEN macros. |
