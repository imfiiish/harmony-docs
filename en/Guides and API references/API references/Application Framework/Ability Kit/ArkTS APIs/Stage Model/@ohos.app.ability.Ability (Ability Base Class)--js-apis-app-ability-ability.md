---
title: "@ohos.app.ability.Ability (Ability Base Class)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability
fileName: js-apis-app-ability-ability
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:56:01"
---
# @ohos.app.ability.Ability (Ability Base Class)

The Ability class is the fundamental unit for application lifecycle scheduling. It is the base class of [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) and [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability), and provides callbacks for system configuration updates and memory level updates. However, you cannot inherit directly from this base class. You should opt for either [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) or [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability) based on your service needs. For details, see [Introduction to Ability Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/abilitykit-overview).

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { Ability } from '@kit.AbilityKit';
```

#### Ability Inheritance Relationship

The following figure shows the inheritance relationship of the Ability base class and its child classes.

Some ExtensionAbility components (such as [FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability) and [InputMethodExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod-extension-ability)) do not inherit from the ExtensionAbility base class and therefore are not provided in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/Zp_VkcUzReWNFzeJDXGzEw/en-us_image_0000002800270758.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AD945E62D8C73D703B5CD95361119B8ED42E091DBAE6966ED9C2D6D1704DBCA)

#### Ability.onConfigurationUpdate

onConfigurationUpdate(newConfig: Configuration): void

Called when a system environment variable changes. You can override this callback to respond to changes in the system environment variables. For example, when the system language changes, the application can perform customized processing in the callback.

This callback is subject to certain restrictions when actually triggered. For example, if you set the application language through [setLanguage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextsetlanguage11), the system no longer triggers the onConfigurationUpdate callback even if the system language changes. For details, see [Usage Scenario](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/subscribe-system-environment-variable-changes#when-to-use).

To monitor the environment variables of the Ability on a page, use [ApplicationContext.on('environment')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextonenvironment).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.AbilityCore

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| newConfig | [Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configuration) | Yes | New configuration. |

**Example**

```
// You are not allowed to inherit from the top-level base class Ability. Therefore, the derived class UIAbility is used as an example.
import { UIAbility, Configuration } from '@kit.AbilityKit';

class MyUIAbility extends UIAbility {
  onConfigurationUpdate(config: Configuration) {
    console.info(`onConfigurationUpdate, config: ${JSON.stringify(config)}`);
  }
}
```

#### Ability.onMemoryLevel

onMemoryLevel(level: AbilityConstant.MemoryLevel): void

Called when the available memory of the entire device changes to a specified level. You can override this callback to respond to changes in the memory level, for example, releasing cached data.

The onMemoryLevel callback runs on the main thread of the current process. If you release UI components that take a long time in this callback, the main thread tasks will be blocked. Therefore, releasing UI components in this callback is not recommended.

To monitor the environment variables of the Ability on a page, use [ApplicationContext.on('environment')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextonenvironment).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.AbilityCore

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| level | [AbilityConstant.MemoryLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilityconstant#memorylevel) | Yes | Memory level of the entire device. For the corresponding trigger scenarios, see [AbilityConstant.MemoryLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilityconstant#memorylevel). |

**Example**

```
// You are not allowed to inherit from the top-level base class Ability. Therefore, the derived class UIAbility is used as an example.
import { UIAbility, AbilityConstant } from '@kit.AbilityKit';

class MyUIAbility extends UIAbility {
  onMemoryLevel(level: AbilityConstant.MemoryLevel) {
    console.info(`onMemoryLevel, level: ${JSON.stringify(level)}`);
  }
}
```
