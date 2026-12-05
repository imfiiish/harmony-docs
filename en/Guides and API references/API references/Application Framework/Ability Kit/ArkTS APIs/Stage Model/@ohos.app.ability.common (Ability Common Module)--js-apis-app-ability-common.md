---
title: "@ohos.app.ability.common (Ability Common Module)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common
fileName: js-apis-app-ability-common
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:58:29"
---
# @ohos.app.ability.common (Ability Common Module)

The module provides pure type definitions for common capabilities within Ability Kit, including various context objects, callback interfaces, and data structures. It exports type declarations only and does not include any implementation logic or executable code.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { common } from '@kit.AbilityKit';
```

#### UIAbilityContext

type UIAbilityContext = _UIAbilityContext.default

Defines the context environment for the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability). It inherits from Context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_UIAbilityContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Default context of the UIAbility. |

#### AbilityStageContext

type AbilityStageContext = _AbilityStageContext.default

Defines the context environment for the [AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage). It inherits from Context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_AbilityStageContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitystagecontext) | Default context of the AbilityStage. |

#### ApplicationContext

type ApplicationContext = _ApplicationContext.default

Defines the application context. It inherits from Context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_ApplicationContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext) | Application context. |

#### BaseContext

type BaseContext = _BaseContext.default

Defines the parent class of all context types.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_BaseContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-basecontext) | Parent class of all context types. |

#### Context

type Context = _Context.default

Defines the context base class for the [stage model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#stage-model).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_Context.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Base class of the context in the stage model. |

#### ExtensionContext

type ExtensionContext = _ExtensionContext.default

Defines the context environment for the [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability). It inherits from Context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_ExtensionContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext) | Default context of the ExtensionAbility. |

#### FormExtensionContext

type FormExtensionContext = _FormExtensionContext.default

Defines the context environment for the [FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability). It inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_FormExtensionContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext) | Default context of the FormExtensionAbility. |

#### VpnExtensionContext11+

type VpnExtensionContext = _VpnExtensionContext.default

Defines the context environment for the [VpnExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vpnextensionability). It inherits from Context.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_VpnExtensionContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-vpnextensioncontext) | Default context of the VpnExtensionAbility. |

#### EventHub

type EventHub = _EventHub.default

Defines EventHub, which is an event communication mechanism based on the publish-subscribe pattern.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_EventHub.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-eventhub) | Event communication mechanism based on the publish-subscribe pattern. |

#### PacMap

type PacMap = _PacMap

Defines the container of basic data types.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_PacMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-dataabilityhelper#pacmap) | Container of basic data types. |

#### AbilityResult

type AbilityResult = _AbilityResult

Defines the result code and data returned when a started ability is terminated.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_AbilityResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-abilityresult) | Result code and data returned when a started ability is terminated. |

#### AbilityStartCallback11+

type AbilityStartCallback = _AbilityStartCallback

Defines the callback invoked to return the UIExtensionAbility startup result. It is usually used as an input parameter in [UIAbilityContext.startAbilityByType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startabilitybytype11) or [UIExtensionContext.startAbilityByType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession#startabilitybytype11).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_AbilityStartCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitystartcallback) | Callback invoked to return the UIExtensionAbility startup result. |

#### ConnectOptions

type ConnectOptions = _ConnectOptions

Defines the connection options. It is used as an input parameter for connection to a background service, to receive the connection status with the background service.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_ConnectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-connectoptions) | Input parameter used to receive the connection status with the background service. |

#### UIExtensionContext10+

type UIExtensionContext = _UIExtensionContext.default

Defines the context environment for the [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability). It inherits from Context.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_UIExtensionContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) | Default context of the UIExtensionAbility. |

#### EmbeddableUIAbilityContext12+

type EmbeddableUIAbilityContext = _EmbeddableUIAbilityContext.default

Defines the context environment for the [EmbeddableUIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddableuiability). It inherits from Context.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_EmbeddableUIAbilityContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-embeddableuiabilitycontext) | Default context of the EmbeddableUIAbility. |

#### PhotoEditorExtensionContext12+

type PhotoEditorExtensionContext = _PhotoEditorExtensionContext.default

Defines the context environment for the [PhotoEditorExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-photoeditorextensionability). It inherits from Context.

**System capability**: SystemCapability.Ability.AppExtension.PhotoEditorExtension

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_PhotoEditorExtensionContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-photoeditorextensioncontext) | Default context of the PhotoEditorExtensionAbility. |

#### UIServiceProxy14+

type UIServiceProxy = _UIServiceProxy.default

Defines the capability for data communication with the UIServiceExtensionAbility. UIServiceExtensionAbility is a special type of ExtensionAbility provided by the system and is used to provide extended capabilities related to floating windows.

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_UIServiceProxy.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiserviceproxy) | Capability for data communication with the UIServiceExtensionAbility. |

#### UIServiceExtensionConnectCallback14+

type UIServiceExtensionConnectCallback = _UIServiceExtensionConnectCallback.default

Defines the connection callback. It is used as an input parameter for connection to a UIServiceExtensionAbility, to provide the callback for the connection.

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_UIServiceExtensionConnectCallback.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiserviceextensionconnectcallback) | Callback for connection to a UIServiceExtensionAbility. |

#### AppServiceExtensionContext20+

type AppServiceExtensionContext = _AppServiceExtensionContext.default

Defines the context environment for the [AppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability). It inherits from Context.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_AppServiceExtensionContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-appserviceextensioncontext) | Default context of the AppServiceExtensionAbility. |

#### FormEditExtensionContext22+

type FormEditExtensionContext = _FormEditExtensionContext.default

Defines the context environment for the [FormEditExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formeditextensionability). It inherits from [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext).

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Ability.Form

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_FormEditExtensionContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formeditextensioncontext) | Default context of the FormEditExtensionAbility. |

#### LiveFormExtensionContext22+

type LiveFormExtensionContext = _LiveFormExtensionContext.default

Defines the context environment for the [LiveFormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-liveformextensionability). It inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Ability.Form

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [_LiveFormExtensionContext.default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-liveformextensioncontext) | Default context of the LiveFormExtensionAbility. |

**Example**

```
import { common } from '@kit.AbilityKit';

let uiAbilityContext: common.UIAbilityContext;
let abilityStageContext: common.AbilityStageContext;
let applicationContext: common.ApplicationContext;
let baseContext: common.BaseContext;
let context: common.Context;
let uiExtensionContext: common.UIExtensionContext;
let extensionContext: common.ExtensionContext;
let formExtensionContext: common.FormExtensionContext;
let vpnExtensionContext: common.VpnExtensionContext;
let eventHub: common.EventHub;
let pacMap: common.PacMap;
let abilityResult: common.AbilityResult;
let abilityStartCallback: common.AbilityStartCallback;
let connectOptions: common.ConnectOptions;
let embeddableUIAbilityContext: common.EmbeddableUIAbilityContext;
let photoEditorExtensionContext: common.PhotoEditorExtensionContext;
let uiServiceProxy : common.UIServiceProxy;
let uiServiceExtensionConnectCallback : common.UIServiceExtensionConnectCallback;
let appServiceExtensionContext : common.AppServiceExtensionContext;
let formEditExtensionContext : common.FormEditExtensionContext;
let liveFormExtensionContext : common.LiveFormExtensionContext;
```
