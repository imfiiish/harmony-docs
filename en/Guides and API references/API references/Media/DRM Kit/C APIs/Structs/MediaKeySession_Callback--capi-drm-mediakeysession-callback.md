---
title: "MediaKeySession_Callback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-mediakeysession-callback
fileName: capi-drm-mediakeysession-callback
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:26"
---
# MediaKeySession_Callback

```
typedef struct MediaKeySession_Callback {...} MediaKeySession_Callback
```

#### Overview

The MediaKeySession_Callback struct describes the callbacks for media key session events such as key expiration and key changes. It does not provide a MediaKeySession instance, making it suitable for single-session decryption scenarios.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_mediakeysession.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-mediakeysession-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [MediaKeySession_EventCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-mediakeysession-h#mediakeysession_eventcallback) eventCallback | Pointer to the callback invoked when the MediaKeySession state changes normally, used to handle regular events such as key expiration. |
| [MediaKeySession_KeyChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-mediakeysession-h#mediakeysession_keychangecallback) keyChangeCallback | Pointer to the callback invoked when the key state changes, such as key availability or key expiration. The callback parameters contain the information about the changed key. |
