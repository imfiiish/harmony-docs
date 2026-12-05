---
title: "JSVM"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm
fileName: capi-jsvm
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Modules"
updated: "2026-12-02 11:53:37"
---
# JSVM

#### Overview

Provides standard JavaScript engine capabilities. Function overview: The standard JS engine is a JavaScript code execution engine that strictly complies with the ECMAScript specification. It supports the standard libraries defined in the [ECMAScript specification](https://ecma262.com/) and provides a complete set of [native APIs for C++-JS interaction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-introduction). It accelerates code execution through JIT compilation, providing apps with secure and efficient JS execution capabilities. The capabilities of the standard JS engine are provided through a stable ABI (Application Binary Interface), namely JSVM-API (JavaScript Virtual Machine API). JSVM-API supports dynamic linking to JS engine libraries of different versions, thereby shielding developers from the differences between engine interfaces. JSVM-API provides capabilities such as engine lifecycle management, JS context management, JS code execution, JS/C++ interoperation, execution environment snapshots, and code cache.

**Platform:** arm64 platform.

**Usage:** Link libjsvm.so in the SDK and include the ark_runtime/jsvm.h header file in C++ code.

**Use scenario:** Scenarios that require cross-language calls between C++ and JavaScript.

**Problem solved:** Provides a standard JavaScript execution environment to ensure code compatibility.

**Benefits:** Strictly complies with the ECMAScript specification to ensure standardized execution of JavaScript code. JIT compilation accelerates code execution and improves app performance. A stable ABI is provided to reduce engine upgrade costs.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

#### Files

| Name | Description |
| --- | --- |
| [jsvm.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-h) | Defines JSVM-APIs. These APIs are used to provide independent, standard, and complete JS engine capabilities, including managing the engine lifecycle, compiling and running JS code, implementing JS/C++ cross-language calls, and taking snapshots. |
| [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h) | Defines JSVM-API types. These APIs are used to provide independent, standard, and complete JS engine capabilities, including managing the engine lifecycle, compiling and running JS code, implementing JS/C++ cross-language calls, and taking snapshots. |
