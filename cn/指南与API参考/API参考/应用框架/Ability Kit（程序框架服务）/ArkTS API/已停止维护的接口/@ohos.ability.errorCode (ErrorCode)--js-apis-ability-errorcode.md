---
title: "@ohos.ability.errorCode (ErrorCode)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-ability-errorcode
fileName: js-apis-ability-errorcode
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 已停止维护的接口"
updated: "2026-11-30 07:18:52"
---
# @ohos.ability.errorCode (ErrorCode)

ErrorCode定义启动Ability时返回的错误码，包括无效的参数、权限拒绝等。

本模块首批接口从API version 6开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### 导入模块

```
import { ErrorCode } from '@kit.AbilityKit';
```

#### ErrorCode

定义启动Ability时返回的错误码。

**系统能力**：SystemCapability.Ability.AbilityRuntime.Core

| 名称 | 值 | 说明 |
| --- | --- | --- |
| NO_ERROR | 0 | 启动成功，无错误。 |
| INVALID_PARAMETER | -1 | 无效的参数。 |
| ABILITY_NOT_FOUND | -2 | 找不到Ability。 |
| PERMISSION_DENY | -3 | 权限拒绝。 |
