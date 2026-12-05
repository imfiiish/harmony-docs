---
title: "OH_AbilityRuntime_AllModularObjectExtensionInfos*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h
fileName: capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:22:30"
---
# OH_AbilityRuntime_AllModularObjectExtensionInfos*

```
typedef struct OH_AbilityRuntime_AllModularObjectExtensionInfos* OH_AbilityRuntime_AllModObjExtensionInfosHandle
```

#### 概述

表示当前应用内所有ModularObjectExtensionAbility信息的集合句柄。可通过[OH_AbilityRuntime_AcquireSelfModularObjectExtensionInfos](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_acquireselfmodularobjectextensioninfos)获取该句柄。该句柄指向一个包含多个[OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) 的集合，可通过[OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getcountfromallmodobjextensioninfos) 获取集合中元素的数量，并通过[OH_AbilityRuntime_GetModObjExtensionInfoByIndex](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getmodobjextensioninfobyindex) 按索引获取单个ModularObjectExtensionAbility信息。使用完毕后需通过[OH_AbilityRuntime_ReleaseAllExtensionInfos](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_releaseallextensioninfos) 释放该集合。

**起始版本：** 26.0.0

**相关模块：** [AbilityRuntime](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime)

**所在头文件：** [modular_object_extension_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-extension-manager-h)
