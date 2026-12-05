---
title: "OH_AbilityRuntime_AllModularObjectExtensionInfos*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h
fileName: capi-abilityruntime-oh-abilityruntime-allmodularobjectextensioninfos8h
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:58:55"
---
# OH_AbilityRuntime_AllModularObjectExtensionInfos*

```
typedef struct OH_AbilityRuntime_AllModularObjectExtensionInfos* OH_AbilityRuntime_AllModObjExtensionInfosHandle
```

#### Overview

Represents a handle to the collection of all ModularObjectExtensionAbility information in the current app. You can obtain this handle through [OH_AbilityRuntime_AcquireSelfModularObjectExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_acquireselfmodularobjectextensioninfos). This handle points to a collection containing multiple [OH_AbilityRuntime_ModObjExtensionInfoHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modularobjectextensioninfo8h) objects. You can obtain the number of elements in the collection through [OH_AbilityRuntime_GetCountFromAllModObjExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getcountfromallmodobjextensioninfos), and obtain the information of a single ModularObjectExtensionAbility by index through [OH_AbilityRuntime_GetModObjExtensionInfoByIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_getmodobjextensioninfobyindex). After use, release the collection through [OH_AbilityRuntime_ReleaseAllExtensionInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h#oh_abilityruntime_releaseallextensioninfos).

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

**File to include:** [modular_object_extension_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-extension-manager-h)
