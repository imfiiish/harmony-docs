---
title: "@ohos.FusionConnectivity.PartnerAgentExtensionContext (Context for Device Status Notifications)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-fusionconnectivity-partneragentextensioncontext
fileName: js-apis-fusionconnectivity-partneragentextensioncontext
lang: en
section: "Guides and API references > API references > System > Network > Connectivity Kit > ArkTS APIs"
updated: "2026-12-02 12:02:06"
---
# @ohos.FusionConnectivity.PartnerAgentExtensionContext (Context for Device Status Notifications)

The **PartnerAgentExtensionContext** module provides the context for discovering and managing third-party peripherals. It offers capabilities such as peripheral discovery, pairing and connection, and status notification. This module is applicable to scenarios where your app needs to connect to and manage third-party peripherals and obtain their status information. It helps you manage the connection lifecycle of peripherals in a unified manner.

- The APIs of this module are supported since API version 23. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the Stage model.

#### Modules to Import

```
import { PartnerAgentExtensionContext } from '@kit.ConnectivityKit';
```

#### PartnerAgentExtensionContext

**PartnerAgentExtensionContext** provides the context environment for third-party peripheral discovery and connection management. It is inherited from the **ExtensionContext** class and provides the context related to **PartnerAgentExtensionAbility**. This context provides the runtime environment and capability entry for third-party peripheral discovery and connection management. For details about the discovery policies, connection process, and API usage, see the related API description.

**System capability**: SystemCapability.Communication.FusionConnectivity.Core

**Model restriction**: This API can be used only in the stage model.
