---
title: "NativeChildProcess_Fd"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-fd
fileName: capi-nativechildprocess-fd
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:56:55"
---
# NativeChildProcess_Fd

```
typedef struct {...} NativeChildProcess_Fd
```

#### Overview

The struct describes the information about the file descriptor passed to the child process.

**Since**: 13

**Related module**: [ChildProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-childprocess)

**Header file**: [native_child_process.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* fdName | Pointer to the name of the file descriptor. It contains a maximum of 20 characters. |
| int32_t fd | Value of the file descriptor. |
| struct [NativeChildProcess_Fd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-fd)* next | Pointer to the next file descriptor. |
