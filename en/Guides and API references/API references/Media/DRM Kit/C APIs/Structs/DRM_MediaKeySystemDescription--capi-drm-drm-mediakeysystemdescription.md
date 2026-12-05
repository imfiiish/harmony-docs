---
title: "DRM_MediaKeySystemDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-mediakeysystemdescription
fileName: capi-drm-drm-mediakeysystemdescription
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:20"
---
# DRM_MediaKeySystemDescription

```
typedef struct DRM_MediaKeySystemDescription {...} DRM_MediaKeySystemDescription
```

#### Overview

The struct describes the DRM solution name and UUID list.

**Since**: 12

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char name[MAX_MEDIA_KEY_SYSTEM_NAME_LEN] | Name of the DRM plugin, used to uniquely identify a DRM solution. The name format is defined by the DRM solution, for example, **com.wiseplay.drm**. The array length is defined by the **MAX_MEDIA_KEY_SYSTEM_NAME_LEN** macro. |
| uint8_t uuid[DRM_UUID_LEN] | UUID (universally unique identifier) of the DRM system, used to uniquely identify a DRM content protection system. The UUID is 16 bytes long (DRM_UUID_LEN) and is assigned by the DRM solution provider. The UUID and name are different representations of the same DRM solution. |
