---
title: "NativeChildProcess_FdList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-fdlist
fileName: capi-nativechildprocess-fdlist
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:57:10"
---
# NativeChildProcess_FdList

```
typedef struct NativeChildProcess_FdList {...} NativeChildProcess_FdList
```

#### Overview

Defines the list of file descriptor information passed to the child process. The number of file descriptor records must not exceed 16; exceeding the limit will cause the child process creation to fail.

**Since**: 13

**Related module**: [ChildProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-childprocess)

**Header file**: [native_child_process.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| struct [NativeChildProcess_Fd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-fd)* head | Pointer to the first record in the linked list of child process file descriptor records. |
