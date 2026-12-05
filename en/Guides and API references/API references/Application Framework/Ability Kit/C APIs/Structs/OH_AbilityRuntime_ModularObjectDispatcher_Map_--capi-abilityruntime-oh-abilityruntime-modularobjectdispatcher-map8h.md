---
title: "OH_AbilityRuntime_ModularObjectDispatcher_Map*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-map8h
fileName: capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-map8h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:58:48"
---
# OH_AbilityRuntime_ModularObjectDispatcher_Map*

```
typedef struct OH_AbilityRuntime_ModularObjectDispatcher_Map* OH_AbilityRuntime_ModObjDispatcher_MapHandle
```

#### Overview

Map handle.

The handle points to an ordered collection of key-value pairs. The key and value types are specified at creation. It supports adding or updating key-value pairs, obtaining values by key, deleting key-value pairs, querying whether a specified key exists, obtaining keys or values by index, querying the map size, and clearing operations.

Keys support only basic types (BOOL, signed integer, unsigned integer, floating-point number, STRING, ENUM).

It can be created through [OH_AbilityRuntime_ModObjDispatcher_MapCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_mapcreate), and must be released through [OH_AbilityRuntime_ModObjDispatcher_MapRelease](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_maprelease) after use.

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

**File to include:** [modular_object_dispatcher.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h)
