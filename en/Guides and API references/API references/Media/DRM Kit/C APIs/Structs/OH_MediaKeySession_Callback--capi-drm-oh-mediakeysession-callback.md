---
title: "OH_MediaKeySession_Callback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-oh-mediakeysession-callback
fileName: capi-drm-oh-mediakeysession-callback
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:29"
---
# OH_MediaKeySession_Callback

```
typedef struct OH_MediaKeySession_Callback {...} OH_MediaKeySession_Callback
```

#### Overview

The OH_MediaKeySession_Callback struct describes the callbacks for media key session events such as key expiration and key changes and provides a MediaKeySession instance. This struct is suitable for multi-session decryption scenarios.

**Since**: 12

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_mediakeysession.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-mediakeysession-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_MediaKeySession_EventCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-mediakeysession-h#oh_mediakeysession_eventcallback) eventCallback | Pointer to the callback invoked when the MediaKeySession state changes normally, used to handle regular events such as key expiration. |
| [OH_MediaKeySession_KeyChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-mediakeysession-h#oh_mediakeysession_keychangecallback) keyChangeCallback | Pointer to the callback invoked when the key state changes, such as key availability or key expiration. The callback parameters contain the information about the changed key. |
