---
title: "VoIPExtensionAbility (Deprecated)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-voip-ability
fileName: push-voip-ability
lang: en
section: "Guides and API references > API references > Application Services > Push Kit > ArkTS APIs"
updated: "2026-12-02 11:55:06"
---
# VoIPExtensionAbility (Deprecated)

**VoIPExtensionAbility** is an extension ability for in-app call messages. It inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability) and adds a callback for obtaining scenario-specific message data. The restrictions are as follows:

- **VoIPExtensionAbility** is a lightweight, independent child process.
- The child process cannot call widget APIs.

If this extension ability fails to be executed, an error may be returned. Rectify the error based on the error information. For details, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-error-code).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.1.0(11)

**Deprecated since:** 26.0.0

#### Constraints

To ensure system security and stability and prevent **VoIPExtensionAbility** from abusing system resources, the system restricts its capabilities. Referencing certain modules is not supported. For details, please refer to [Appendix](#appendix).

#### Modules to Import

```
import { VoIPExtensionAbility } from '@kit.PushKit';
```

#### Attributes

**Model restriction:** This attribute can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.1.0(11)

**Deprecated since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [VoIPExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-voip-context)(deprecated) | No | No | Context of **VoIPExtensionAbility**, which inherits from [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext). |

#### onReceiveMessage(deprecated)

onReceiveMessage(voipInfo: pushCommon.VoIPInfo): void

API for receiving in-app call messages after an app inherits from **VoIPExtensionAbility**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.1.0(11)

**Deprecated since:** 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| voipInfo | pushCommon.[VoIPInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-pushcommon#voipinfo) | Yes | VoIP call message data. |

**Example:**

```
import { VoIPExtensionAbility, pushCommon } from '@kit.PushKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const LOG_DOMAIN = 0x0000;
const LOG_TAG = 'VoIPExtensionAbility';

export default class VoipExtAbility extends VoIPExtensionAbility {
  // voipInfo indicates scenario-specific message data.
  onReceiveMessage(voipInfo: pushCommon.VoIPInfo): void {
    hilog.info(LOG_DOMAIN, LOG_TAG, 'VoipExtAbility onReceiveMessage');
  }
}
```

#### Appendix

**VoIPExtensionAbility** does not support referencing the following modules.

| Kit | Module |
| --- | --- |
| Form Kit | [@ohos.app.form.formProvider (formProvider)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider) [@ohos.app.form.formInfo (formInfo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo) [@ohos.app.form.formBindingData (formBindingData)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata) [@ohos.app.form.FormExtensionAbility (FormExtensionAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability) [@ohos.application.formBindingData (formBindingData)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-formbindingdata) [@ohos.application.formInfo (formInfo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-forminfo) [@ohos.application.formProvider (formProvider)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-formprovider) |
