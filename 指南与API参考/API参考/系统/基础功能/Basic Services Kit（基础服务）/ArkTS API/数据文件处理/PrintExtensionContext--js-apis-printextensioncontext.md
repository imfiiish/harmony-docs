---
title: "PrintExtensionContext"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-printextensioncontext
fileName: js-apis-printextensioncontext
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > ArkTS API > 数据文件处理"
updated: "2026-11-30 07:26:12"
---
# PrintExtensionContext

PrintExtensionContext是PrintExtensionAbility的上下文环境，继承自[ExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)。

PrintExtensionContext可直接作为PrintExtensionAbility的上下文环境，用于在打印扩展开发场景中获取和管理打印相关资源，以完成打印任务相关操作。关于PrintExtensionContext的设计逻辑与可访问资源，请参见[PrintExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-printextensionability)与[ExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)。

- 本模块接口仅可在Stage模型下使用。
- 起始版本： 26.0.0

#### 导入模块

```
import { PrintExtensionAbility } from '@kit.BasicServicesKit';
```

#### 使用说明

通过PrintExtensionAbility子类实例获取PrintExtensionContext。

```
import { PrintExtensionAbility } from '@kit.BasicServicesKit';
import { Want } from '@kit.AbilityKit';

export default class PrintExtension extends PrintExtensionAbility {

  onCreate(want: Want) {
    let context = this.context; // 获取PrintExtensionContext，后续可通过context访问打印相关资源
  }
}
```
