---
title: "JSVM_ExtendedErrorInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-extendederrorinfo
fileName: capi-jsvm-jsvm-extendederrorinfo
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_ExtendedErrorInfo

```
typedef struct {...} JSVM_ExtendedErrorInfo
```

#### Overview

Defines extended error information.

**Usage scenario**: Obtains detailed exception information when a JSVM API call fails, for debugging and troubleshooting JavaScript runtime errors, as well as logging and error reporting.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* errorMessage | UTF-8-encoded string, which contains error messages. |
| void* engineReserved | Detailed error message specific to a VM. This feature is not implemented for any VM yet. |
| uint32_t engineErrorCode | Error code specific to a VM. This feature is not implemented for any VM yet. |
| [JSVM_Status](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h#jsvm_status) errorCode | JSVM-API status code derived from the last exception. |
