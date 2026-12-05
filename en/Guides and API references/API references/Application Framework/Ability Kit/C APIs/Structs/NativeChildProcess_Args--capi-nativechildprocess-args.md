---
title: "NativeChildProcess_Args"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-args
fileName: capi-nativechildprocess-args
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:57:41"
---
# NativeChildProcess_Args

```
typedef struct {...} NativeChildProcess_Args
```

#### Overview

The struct describes the parameters passed to the child process.

**Since**: 13

**Related module**: [ChildProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-childprocess)

**Header file**: [native_child_process.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* entryParams | Pointer to the entry parameters. The size cannot exceed 150 KB. |
| struct [NativeChildProcess_FdList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativechildprocess-fdlist) fdList | List of file descriptors passed to the child process. |
