---
title: "@ohos.app.ability.VpnExtensionAbility (Enhanced VPN Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vpnextensionability
fileName: js-apis-vpnextensionability
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > ArkTS APIs"
updated: "2026-12-02 12:02:02"
---
# @ohos.app.ability.VpnExtensionAbility (Enhanced VPN Management)

This module provides lifecycle callbacks for third-party VPNs, including VPN creation and destruction.

- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { VpnExtensionAbility } from '@kit.NetworkKit';
```

#### Attributes

**System capability**: SystemCapability.Ability.AbilityRuntime.Core.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [VpnExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-vpnextensioncontext) | No | No | Context of the **VpnExtension**. This context is inherited from **ExtensionContext**. |

#### VpnExtensionAbility.onCreate

onCreate(want: Want): void

Called when the third-party VPN is initialized upon startup.

You are advised to call [onDestroy](#vpnextensionabilityondestroy) to listen to the destruction of the third-party VPN and clear resources in a timely manner.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information. |

**Example**

```
import { VpnExtensionAbility } from '@kit.NetworkKit';
import { Want } from '@kit.AbilityKit';

class MyVpnExtAbility extends VpnExtensionAbility {
    onCreate(want: Want) {
       console.info('MyVpnExtAbility onCreate');
    }
}
```

#### VpnExtensionAbility.onDestroy

onDestroy(): void

Called when the third-party VPN is destroyed to clear resources.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Example**

```
import { VpnExtensionAbility } from '@kit.NetworkKit';

class MyVpnExtAbility extends VpnExtensionAbility {
    onDestroy() {
       console.info('MyVpnExtAbility onDestroy');
    }
}
```
