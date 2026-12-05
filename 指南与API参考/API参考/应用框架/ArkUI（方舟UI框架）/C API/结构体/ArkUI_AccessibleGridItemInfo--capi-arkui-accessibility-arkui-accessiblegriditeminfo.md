---
title: "ArkUI_AccessibleGridItemInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessiblegriditeminfo
fileName: capi-arkui-accessibility-arkui-accessiblegriditeminfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:40"
---
# ArkUI_AccessibleGridItemInfo

```
typedef struct {...} ArkUI_AccessibleGridItemInfo
```

#### 概述

用于描述网格组件内某个网格项的无障碍属性。该结构体用于向无障碍服务提供网格项的位置、跨度、选中状态等信息，支持无障碍服务获取网格项的布局信息。

**起始版本：** 13

**相关模块：** [ArkUI_Accessibility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-accessibility)

**所在头文件：** [native_interface_accessibility.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-interface-accessibility-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool heading | 是否是标题。true表示是标题，false表示不是标题。 |
| bool selected | 是否被选中。true表示被选中，false表示未被选中。 |
| int32_t columnIndex | 列下标。取值范围为大于等于0的整数。传入0或负数时该字段不生效。 |
| int32_t rowIndex | 行下标。取值范围为大于等于0的整数。传入0或负数时该字段不生效。 |
| int32_t columnSpan | 列跨度。取值范围为大于0的整数。传入0或负数时该字段不生效。 |
| int32_t rowSpan | 行跨度。取值范围为大于0的整数。传入0或负数时该字段不生效。 |
