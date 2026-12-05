---
title: "OH_AbilityRuntime_ModularObjectDispatcher_Array*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-array8h
fileName: capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-array8h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:58:47"
---
# OH_AbilityRuntime_ModularObjectDispatcher_Array*

```
typedef struct OH_AbilityRuntime_ModularObjectDispatcher_Array* OH_AbilityRuntime_ModObjDispatcher_ArrayHandle
```

#### Overview

Array handle.

This handle points to a fixed-size ordered collection of elements of the same type. It supports setting and obtaining elements by index and querying the array size.

It can be created by [OH_AbilityRuntime_ModObjDispatcher_ArrayCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_arraycreate) and must be released by [OH_AbilityRuntime_ModObjDispatcher_ArrayRelease](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_arrayrelease) after use.

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

**Header file:** [modular_object_dispatcher.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h)
