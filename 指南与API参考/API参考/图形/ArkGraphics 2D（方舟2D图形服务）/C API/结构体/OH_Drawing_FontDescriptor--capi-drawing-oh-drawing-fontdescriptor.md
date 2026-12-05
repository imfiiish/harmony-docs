---
title: "OH_Drawing_FontDescriptor"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor
fileName: capi-drawing-oh-drawing-fontdescriptor
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:31"
---
# OH_Drawing_FontDescriptor

```
typedef struct OH_Drawing_FontDescriptor {...} OH_Drawing_FontDescriptor
```

#### 概述

描述系统字体详细信息的结构体。

**起始版本：** 12

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_text_typography.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* path | 系统字体的文件路径。 |
| char* postScriptName | 唯一标识字体的名称。 |
| char* fullName | 系统字体的名称。 |
| char* fontFamily | 系统字体的字体家族。 |
| char* fontSubfamily | 系统字体的子字体家族。 |
| int weight | 系统字体的粗细程度。 |
| int width | 系统字体的宽窄风格属性。 |
| int italic | 系统字体倾斜度。 |
| bool monoSpace | 系统字体是否等宽。true表示字体等宽，false表示字体非等宽。 |
| bool symbolic | 系统字体是否支持符号字体。true表示支持符号字体，false表示不支持符号字体。 |
