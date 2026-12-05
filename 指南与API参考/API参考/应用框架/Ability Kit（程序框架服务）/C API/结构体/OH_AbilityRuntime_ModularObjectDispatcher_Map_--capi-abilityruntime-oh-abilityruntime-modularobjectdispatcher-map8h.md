---
title: "OH_AbilityRuntime_ModularObjectDispatcher_Map*"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-map8h
fileName: capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-map8h
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:22:19"
---
# OH_AbilityRuntime_ModularObjectDispatcher_Map*

```
typedef struct OH_AbilityRuntime_ModularObjectDispatcher_Map* OH_AbilityRuntime_ModObjDispatcher_MapHandle
```

#### 概述

映射句柄。

该句柄指向一个键值对的有序集合，键和值类型在创建时指定，支持添加或更新键值对、按键获取值、删除键值对、查询指定键是否存在、按索引获取键或值、查询映射大小和清空操作。

键仅支持基本类型（BOOL、有符号整数、无符号整数、浮点数、STRING、ENUM）。

可通过[OH_AbilityRuntime_ModObjDispatcher_MapCreate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_mapcreate)创建，使用完毕后需通过[OH_AbilityRuntime_ModObjDispatcher_MapRelease](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_maprelease)释放。

**起始版本：** 26.0.0

**相关模块：** [AbilityRuntime](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-abilityruntime)

**所在头文件：** [modular_object_dispatcher.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-modular-object-dispatcher-h)
