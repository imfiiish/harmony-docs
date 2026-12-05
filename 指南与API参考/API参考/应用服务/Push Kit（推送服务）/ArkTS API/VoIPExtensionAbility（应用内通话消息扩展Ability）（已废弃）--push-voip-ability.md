---
title: "VoIPExtensionAbility（应用内通话消息扩展Ability）（已废弃）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-voip-ability
fileName: push-voip-ability
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Push Kit（推送服务） > ArkTS API"
updated: "2026-11-30 07:16:58"
---
# VoIPExtensionAbility（应用内通话消息扩展Ability）（已废弃）

VoIPExtensionAbility为应用内通话消息扩展Ability，继承自[UIExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiextensionability)，增加获取场景化消息数据的回调。有如下约束：

- VoIPExtensionAbility为独立子进程，轻量级。
- 不允许调用卡片API。

执行ExtensionAbility失败可能会返回错误，请按具体报错信息排查，详见[ArkTS API错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-error-code)。

**模型约束：** 此接口仅可在Stage模型下使用。

**系统能力：** SystemCapability.Push.PushService

**起始版本：** 4.1.0(11)

**废弃版本：** 26.0.0

#### 约束限制

为保障系统安全性和稳定性，防止VoIPExtensionAbility滥用系统资源，系统对其能力进行管控， 不支持部分模块的引用，详情请参考[附录](#附录)。

#### 导入模块

```
import { VoIPExtensionAbility } from '@kit.PushKit';
```

#### 属性

**模型约束：** 属性仅可在Stage模型下使用。

**系统能力：** SystemCapability.Push.PushService

**起始版本：** 4.1.0(11)

**废弃版本：** 26.0.0

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| context | [VoIPExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-voip-context)(deprecated) | 否 | 否 | VoIPExtensionAbility的上下文环境，继承自[UIExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext)。 |

#### onReceiveMessage(deprecated)

onReceiveMessage(voipInfo: pushCommon.VoIPInfo): void

应用继承VoIPExtensionAbility后接收应用内通话消息的接口。

**模型约束：** 此接口仅可在Stage模型下使用。

**系统能力：** SystemCapability.Push.PushService

**起始版本：** 4.1.0(11)

**废弃版本：** 26.0.0

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| voipInfo | pushCommon.[VoIPInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-pushcommon#voipinfo) | 是 | 网络音视频通话消息数据。 |

**示例：**

```
import { VoIPExtensionAbility, pushCommon } from '@kit.PushKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const LOG_DOMAIN = 0x0000;
const LOG_TAG = 'VoIPExtensionAbility';

export default class VoipExtAbility extends VoIPExtensionAbility {
  // voipInfo为场景化消息数据
  onReceiveMessage(voipInfo: pushCommon.VoIPInfo): void {
    hilog.info(LOG_DOMAIN, LOG_TAG, 'VoipExtAbility onReceiveMessage');
  }
}
```

#### 附录

VoIPExtensionAbility不支持以下模块的引用。

| Kit | 模块 |
| --- | --- |
| Form Kit | [@ohos.app.form.formProvider (formProvider)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-form-formprovider) [@ohos.app.form.formInfo (formInfo)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-form-forminfo) [@ohos.app.form.formBindingData (卡片数据绑定类)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-form-formbindingdata) [@ohos.app.form.FormExtensionAbility (FormExtensionAbility)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-form-formextensionability) [@ohos.application.formBindingData (卡片数据绑定类)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-application-formbindingdata) [@ohos.application.formInfo (formInfo)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-application-forminfo) [@ohos.application.formProvider (formProvider)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-application-formprovider) |
