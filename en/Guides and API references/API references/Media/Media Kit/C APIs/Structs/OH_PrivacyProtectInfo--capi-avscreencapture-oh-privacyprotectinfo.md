---
title: "OH_PrivacyProtectInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-privacyprotectinfo
fileName: capi-avscreencapture-oh-privacyprotectinfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_PrivacyProtectInfo

```
typedef struct OH_PrivacyProtectInfo {...} OH_PrivacyProtectInfo
```

#### Overview

Defines the privacy protection information.

This struct is used to protect the privacy of system windows and sensitive apps in screen capture scenarios. The **systemWindowProtection** parameter controls privacy protection for system windows, and the **sensitiveAppProtection** parameter controls privacy protection for sensitive apps. Both methods are applicable to scenarios where user privacy data needs to be protected during screen capture.

**Since**: 24

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool systemWindowProtection | Whether to enable privacy protection for system windows. The value **true** means to enable privacy protection, and **false** means the opposite. The default value is **true**. System windows refer to the windows of system-level apps (such as the input method and notification). **Since**: 24 |
| bool sensitiveAppProtection | Whether to enable privacy protection for sensitive apps. The value **true** means to enable privacy protection, and **false** means the opposite. The default value is **true**. Sensitive apps (such as financial apps) refer to apps that contain users' private data. **Since**: 24 |
