---
title: "OH_AbilityRuntime_ModObjDispatcher_InputParams"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modobjdispatcher-inputparams
fileName: capi-abilityruntime-oh-abilityruntime-modobjdispatcher-inputparams
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:58:41"
---
# OH_AbilityRuntime_ModObjDispatcher_InputParams

```
typedef struct {...} OH_AbilityRuntime_ModObjDispatcher_InputParams
```

#### Overview

Defines the parameter structure for method invocation. rgvarg points to the parameter variant array, and the array length is specified by cArgs. The parameter order must be consistent with that in the method definition.

**Since**: 26.0.0

**Related module:** [AbilityRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime)

**Header File:** [modular_object_dispatcher.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-modular-object-dispatcher-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_AbilityRuntime_ModObjDispatcher_Variant*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-abilityruntime-oh-abilityruntime-modobjdispatcher-variant) rgvarg | Parameter variant array. **Since:** 26.0.0 |
| uint32_t cArgs | Number of parameters. **Since:** 26.0.0 |
