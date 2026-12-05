---
title: "@ohos.ability.errorCode (ErrorCode)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-errorcode
fileName: js-apis-ability-errorcode
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > APIs No Longer Maintained"
updated: "2026-12-02 11:56:22"
---
# @ohos.ability.errorCode (ErrorCode)

The ErrorCode module defines the error codes that may be returned when an ability is started.

The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { ErrorCode } from '@kit.AbilityKit';
```

#### ErrorCode

Enumerates the error codes that may be returned when an ability is started.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Value | Description |
| --- | --- | --- |
| NO_ERROR | 0 | The ability is started successfully. |
| INVALID_PARAMETER | -1 | Invalid parameter. |
| ABILITY_NOT_FOUND | -2 | The ability is not found. |
| PERMISSION_DENY | -3 | Permission denied. |
