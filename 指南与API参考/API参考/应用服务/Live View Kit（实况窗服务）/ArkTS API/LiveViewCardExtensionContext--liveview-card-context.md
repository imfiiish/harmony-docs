---
title: "LiveViewCardExtensionContext"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/liveview-card-context
fileName: liveview-card-context
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Live View Kit（实况窗服务） > ArkTS API"
updated: "2026-11-30 07:16:56"
---
# LiveViewCardExtensionContext

LiveViewCardExtensionContext是[LiveViewCardExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/liveview-card-ability)的上下文环境，继承自[ExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)，该类在API定义中未显式定义具体的属性和方法，其功能主要通过继承自[ExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)的通用上下文能力实现。主要用于查询所属 [LiveViewCardExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/liveview-card-ability)的信息、Module的配置信息以及HAP包的信息，开发者可根据自身业务需求使用对应的信息。

**起始版本：** 26.0.0

#### 导入模块

```
import { LiveViewCardExtensionContext } from '@kit.LiveViewKit';
```

**设备行为差异：** 该模块在Phone、Tablet中可正常调用，在其他设备类型中无效果。

#### LiveViewCardExtensionContext

**模型约束：** 属性仅可在Stage模型下使用。

**系统能力：** SystemCapability.LiveView.LiveViewService

**设备行为差异：** 该接口在Phone、Tablet中可正常调用，在其他设备类型中无效果。

**起始版本：** 26.0.0
