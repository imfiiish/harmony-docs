---
title: "OH_AbilityRuntime_ModularObjectDispatcher_TypeDescriptor*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-typedescriptor8h
fileName: capi-abilityruntime-oh-abilityruntime-modularobjectdispatcher-typedescriptor8h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:58:51"
---
# OH_AbilityRuntime_ModularObjectDispatcher_TypeDescriptor*

```
typedef struct OH_AbilityRuntime_ModularObjectDispatcher_TypeDescriptor* OH_AbilityRuntime_ModObjDispatcher_TypeDescriptorHandle
```

#### Overview

Defines the type descriptor handle of the ModularObject dispatcher.

The handle points to the access interface of the type library metadata, and can be used to query information such as interfaces, methods, enums, and structs defined by remote services.

It can be obtained through [OH_AbilityRuntime_ModObjDispatcher_GetTypeDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_modobjdispatcher_gettypedescriptor). After use, it must be released through [OH_AbilityRuntime_TypeDescriptor_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h#oh_abilityruntime_typedescriptor_release).

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

**File to include:** [modular_object_dispatcher.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h)
