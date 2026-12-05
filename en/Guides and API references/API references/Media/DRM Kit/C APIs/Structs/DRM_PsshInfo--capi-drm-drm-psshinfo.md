---
title: "DRM_PsshInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-psshinfo
fileName: capi-drm-drm-psshinfo
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:14"
---
# DRM_PsshInfo

```
typedef struct DRM_PsshInfo {...} DRM_PsshInfo
```

#### Overview

The struct describes the Protection System Specific Header (PSSH) data for a DRM system.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t uuid[DRM_UUID_LEN] | UUID (Universal Unique Identifier) of the DRM system, used to uniquely identify a DRM content protection system. The UUID is 16 bytes long and is assigned by the DRM solution provider. |
| int32_t dataLen | Length of the PSSH data, indicating the number of valid bytes in the data array. The unit is byte, and the value range is [0, MAX_PSSH_DATA_LEN]. |
| uint8_t data[MAX_PSSH_DATA_LEN] | PSSH data, which contains DRM system-specific initialization data. The data format usually contains information such as the key ID and content ID. The array length is defined by the MAX_PSSH_DATA_LEN macro. |
