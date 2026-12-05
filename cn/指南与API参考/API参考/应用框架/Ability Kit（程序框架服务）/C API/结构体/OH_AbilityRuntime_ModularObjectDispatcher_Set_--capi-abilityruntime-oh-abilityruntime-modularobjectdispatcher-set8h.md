---
title: "OH_AbilityRuntime_ModularObjectDispatcher_Set*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-set8h
fileName: capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-set8h
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:22:23"
---
# OH_AbilityRuntime_ModularObjectDispatcher_Set*

```
typedef struct OH_AbilityRuntime_ModularObjectDispatcher_Set* OH_AbilityRuntime_ModObjDispatcher_SetHandle
```

#### 概述

集合句柄。

该句柄指向一个不重复元素的无序集合，所有元素类型相同，支持添加元素、删除元素、查询指定元素是否存在、按索引获取元素、查询集合大小和清空操作。

可通过[OH_AbilityRuntime_ModObjDispatcher_SetCreate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_setcreate)创建，使用完毕后需通过[OH_AbilityRuntime_ModObjDispatcher_SetRelease](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_setrelease)释放。

**起始版本：** 26.0.0

**相关模块：** [AbilityRuntime](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime)

**所在头文件：** [modular_object_dispatcher.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h)
