---
title: "MediaKeySession"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-mediakeysession
fileName: capi-drm-mediakeysession
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:25"
---
# MediaKeySession

```
typedef struct MediaKeySession MediaKeySession
```

#### Overview

The MediaKeySession struct represents a media key session instance. MediaKeySession is the core component of the DRM decryption process, responsible for generating license requests, processing license responses, and managing key states. Each MediaKeySession instance corresponds to the key decryption process of a playback session.

An instance is created through the OH_MediaKeySystem_CreateMediaKeySession API and destroyed through the OH_MediaKeySession_Destroy API. Each MediaKeySystem can create multiple MediaKeySession instances to handle different playback sessions.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)
