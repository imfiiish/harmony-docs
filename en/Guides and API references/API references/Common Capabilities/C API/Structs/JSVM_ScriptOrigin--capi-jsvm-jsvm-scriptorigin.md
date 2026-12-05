---
title: "JSVM_ScriptOrigin"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-scriptorigin
fileName: capi-jsvm-jsvm-scriptorigin
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_ScriptOrigin

```
typedef struct {...} JSVM_ScriptOrigin
```

#### Overview

Defines the original information about a JavaScript code segment, such as the source map path, source file name, and start line/column number in the source file.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 12

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* sourceMapUrl | Source map path. |
| const char* resourceName | Source file name. |
| size_t resourceLineOffset | Start line number of the code segment in the source file. |
| size_t resourceColumnOffset | Start column number of the code segment in the source file. |
