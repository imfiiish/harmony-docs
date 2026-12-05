---
title: "DRM_KeysInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-keysinfo
fileName: capi-drm-drm-keysinfo
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:06"
---
# DRM_KeysInfo

```
typedef struct DRM_KeysInfo {...} DRM_KeysInfo
```

#### Overview

The struct describes the information about media keys.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t keysInfoCount | Number of Media Key information entries, indicating the number of valid elements in the keyId and statusValue arrays. The value ranges from 0 to MAX_KEY_INFO_COUNT. |
| uint8_t keyId[MAX_KEY_INFO_COUNT][MAX_KEY_ID_LEN] | Media Key ID array, where each row stores the identifier of a key. A key ID is used to identify a unique Media Key. The array dimensions are defined by the MAX_KEY_INFO_COUNT and MAX_KEY_ID_LEN macros. |
| char statusValue[MAX_KEY_INFO_COUNT][MAX_KEY_STATUS_VALUE_LEN] | Media Key status value array, where each row stores the key status corresponding to the keyId. The status values are defined by the DRM solution. Common statuses include "usable" (available) and "expired" (expired). The array dimensions are defined by the MAX_KEY_INFO_COUNT and MAX_KEY_STATUS_VALUE_LEN macros. |
