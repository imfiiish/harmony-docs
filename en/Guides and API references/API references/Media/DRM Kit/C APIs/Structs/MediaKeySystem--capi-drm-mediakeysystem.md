---
title: "MediaKeySystem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-mediakeysystem
fileName: capi-drm-mediakeysystem
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:23"
---
# MediaKeySystem

```
typedef struct MediaKeySystem MediaKeySystem
```

#### Overview

The MediaKeySystem struct represents a media key system instance. MediaKeySystem provides digital rights protection capabilities and is responsible for DRM plugin configuration management, device certificate management, statistics retrieval, content protection level query, and creation of MediaKeySession instances. An instance is created through the OH_MediaKeySystem_Create API and destroyed through the OH_MediaKeySystem_Destroy API.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)
