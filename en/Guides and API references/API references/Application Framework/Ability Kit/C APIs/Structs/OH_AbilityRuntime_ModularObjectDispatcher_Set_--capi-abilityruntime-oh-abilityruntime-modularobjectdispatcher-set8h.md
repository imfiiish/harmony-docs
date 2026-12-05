---
title: "OH_AbilityRuntime_ModularObjectDispatcher_Set*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-set8h
fileName: capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-set8h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:58:50"
---
# OH_AbilityRuntime_ModularObjectDispatcher_Set*

```
typedef struct OH_AbilityRuntime_ModularObjectDispatcher_Set* OH_AbilityRuntime_ModObjDispatcher_SetHandle
```

#### Overview

Set handle.

This handle points to an unordered set of unique elements of the same type. It supports adding elements, removing elements, querying whether a specified element exists, obtaining an element by index, querying the set size, and clearing the set.

You can create it through [OH_AbilityRuntime_ModObjDispatcher_SetCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_setcreate), and release it through [OH_AbilityRuntime_ModObjDispatcher_SetRelease](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_setrelease) when it is no longer needed.

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

**File to include:** [modular_object_dispatcher.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h)
