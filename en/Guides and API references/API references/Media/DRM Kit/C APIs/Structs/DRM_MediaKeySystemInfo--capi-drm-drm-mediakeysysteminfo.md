---
title: "DRM_MediaKeySystemInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-mediakeysysteminfo
fileName: capi-drm-drm-mediakeysysteminfo
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:17"
---
# DRM_MediaKeySystemInfo

```
typedef struct DRM_MediaKeySystemInfo {...} DRM_MediaKeySystemInfo
```

#### Overview

The struct describes the DRM information for encrypted content.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t psshCount | Number of PSSH information entries, indicating the number of valid elements in the psshInfo array. A media file may contain PSSH entries of multiple DRM systems. The value ranges from 0 to MAX_PSSH_INFO_COUNT. |
| [DRM_PsshInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-psshinfo) psshInfo[MAX_PSSH_INFO_COUNT] | Array of PSSH information entries. Each entry contains the information of a DRM content protection system-specific header. The array length is defined by the MAX_PSSH_INFO_COUNT macro. Each entry contains the DRM system UUID and initialization data. |
