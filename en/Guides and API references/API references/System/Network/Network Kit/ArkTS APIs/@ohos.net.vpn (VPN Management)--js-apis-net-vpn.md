---
title: "@ohos.net.vpn (VPN Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-vpn
fileName: js-apis-net-vpn
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > ArkTS APIs"
updated: "2026-12-02 12:01:56"
---
# @ohos.net.vpn (VPN Management)

This module is the built-in VPN function provided by the OS. It allows users to set up VPN connections through the network settings of the OS. Generally, this module provides only limited functions and is subject to strict restrictions.

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { vpn } from '@kit.NetworkKit';
```

#### LinkAddress

type LinkAddress = connection.LinkAddress

Represents the network link information.

**System capability**: SystemCapability.Communication.NetManager.Core

| Type | Description |
| --- | --- |
| [connection.LinkAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#linkaddress) | Network link address information. |

#### RouteInfo

type RouteInfo = connection.RouteInfo

Represents the network route information.

**System capability**: SystemCapability.Communication.NetManager.Core

| Type | Description |
| --- | --- |
| [connection.RouteInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#routeinfo) | Network route information. |

#### AbilityContext

type AbilityContext = _AbilityContext

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_AbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Context of the target **UIAbility**. It is inherited from [Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) and provides the **UIAbility** configuration and methods for operating **UIAbility** and **ServiceExtensionAbility**. |
