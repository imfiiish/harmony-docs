---
title: "@hms.utilityApplication.screenTimeGuard.TimeGuardExtensionContext (Screen Time Guard Extension Context)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensioncontext
fileName: screentimeguard-timeguardextensioncontext
lang: en
section: "Guides and API references > API references > Application Services > Screen Time Guard Kit > ArkTS API"
updated: "2026-12-02 11:55:04"
---
# @hms.utilityApplication.screenTimeGuard.TimeGuardExtensionContext (Screen Time Guard Extension Context)

#### Module Overview

The **ExtensionContext** module provides the capability of obtaining the [TimeGuardExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensionability) context. **TimeGuardExtensionContext** inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext) and serves as the context of **TimeGuardExtensionAbility**. You can use it to query information regarding the associated **TimeGuardExtensionAbility**, module configurations, and HAP details, and utilize the information according to your specific service requirements.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { TimeGuardExtensionContext } from '@kit.ScreenTimeGuardKit';
```

#### TimeGuardExtensionContext

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScreenTimeGuard.GuardService

**Since:** 6.0.0(20)

This class inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). Compared with **ExtensionContext**, **TimeGuardExtensionContext** introduces no new functions and is only named differently.
