---
title: "OH_AbilityRuntime_ModularObjectDispatcher_TypeDescriptor*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-typedescriptor8h
fileName: capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-typedescriptor8h
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:22:25"
---
# OH_AbilityRuntime_ModularObjectDispatcher_TypeDescriptor*

```
typedef struct OH_AbilityRuntime_ModularObjectDispatcher_TypeDescriptor* OH_AbilityRuntime_ModObjDispatcher_TypeDescriptorHandle
```

#### 概述

定义ModularObject分发器的类型描述符句柄。

该句柄指向类型库元数据的访问接口，可用于查询远端服务定义的接口、方法、枚举和结构体等信息。

可通过[OH_AbilityRuntime_ModObjDispatcher_GetTypeDescriptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_gettypedescriptor)获取。使用完毕后需通过[OH_AbilityRuntime_TypeDescriptor_Release](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_typedescriptor_release)释放。

**起始版本：** 26.0.0

**相关模块：** [AbilityRuntime](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime)

**所在头文件：** [modular_object_dispatcher.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h)
