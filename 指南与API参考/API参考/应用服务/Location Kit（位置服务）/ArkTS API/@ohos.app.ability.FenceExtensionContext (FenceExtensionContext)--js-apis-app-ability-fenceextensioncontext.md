---
title: "@ohos.app.ability.FenceExtensionContext (FenceExtensionContext)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-fenceextensioncontext
fileName: js-apis-app-ability-fenceextensioncontext
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Location Kit（位置服务） > ArkTS API"
updated: "2026-11-30 07:16:53"
---
# @ohos.app.ability.FenceExtensionContext (FenceExtensionContext)

FenceExtensionContext是FenceExtensionAbility的上下文环境，继承自[ExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)，提供FenceExtensionAbility的相关配置信息以及启动Ability接口。

本模块首批接口从API version 14开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

本模块接口仅可在Stage模型下使用。

#### 导入模块

```
import { FenceExtensionContext } from '@kit.LocationKit';
```

#### 使用说明

在使用FenceExtensionContext的功能前，需要通过FenceExtensionAbility获取。

```
import { FenceExtensionAbility, FenceExtensionContext } from '@kit.LocationKit';

class MyFenceExtensionAbility extends FenceExtensionAbility {
  onCreate() {
    let fenceExtensionContext: FenceExtensionContext = this.context;
  }
}
```
