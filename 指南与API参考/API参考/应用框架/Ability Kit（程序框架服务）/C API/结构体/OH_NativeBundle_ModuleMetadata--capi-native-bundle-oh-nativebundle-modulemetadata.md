---
title: "OH_NativeBundle_ModuleMetadata"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-bundle-oh-nativebundle-modulemetadata
fileName: capi-native-bundle-oh-nativebundle-modulemetadata
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:21:49"
---
# OH_NativeBundle_ModuleMetadata

```
typedef struct OH_NativeBundle_ModuleMetadata {...} OH_NativeBundle_ModuleMetadata
```

#### 概述

模块元数据的信息。

**起始版本：** 20

**相关模块：** [Native_Bundle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-bundle)

**所在头文件：** [native_interface_bundle.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-interface-bundle-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* moduleName | 模块名称。 |
| [OH_NativeBundle_Metadata*](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-bundle-oh-nativebundle-metadata) metadataArray | 模块的元数据数组。 |
| size_t metadataArraySize | 模块的元数据数组大小。需与metadataArray配合使用，应等于metadataArray数组的实际元素数量，设置错误可能导致数组越界或数据访问异常。 |
