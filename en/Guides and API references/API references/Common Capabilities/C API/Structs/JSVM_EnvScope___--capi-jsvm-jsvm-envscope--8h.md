---
title: "JSVM_EnvScope__*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-envscope--8h
fileName: capi-jsvm-jsvm-envscope--8h
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_EnvScope__*

```
typedef struct JSVM_EnvScope__* JSVM_EnvScope
```

#### Overview

Defines the environment scope of the current VM instance. The environment is available to the VM instance of the thread only after the thread enters **JSVM_EnvScope** of the environment through **OH_JSVM_OpenEnvScope**.

**Use scenario**: Used to manage and switch the environment scope when the JavaScript environment needs to be accessed and operated in a multi-threaded environment.

**Problem solved**: Solves the problem of environment access and isolation for the same VM instance in a multi-threaded environment.

**Benefit**: Provides developers with a thread-safe environment management mechanism, ensuring the correctness and isolation of multi-threaded access.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)
