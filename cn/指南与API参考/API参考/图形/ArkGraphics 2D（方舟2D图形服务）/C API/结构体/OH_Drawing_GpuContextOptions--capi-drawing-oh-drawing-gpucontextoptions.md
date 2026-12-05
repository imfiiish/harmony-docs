---
title: "OH_Drawing_GpuContextOptions"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-gpucontextoptions
fileName: capi-drawing-oh-drawing-gpucontextoptions
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:31"
---
# OH_Drawing_GpuContextOptions

```
typedef struct {...} OH_Drawing_GpuContextOptions
```

#### 概述

定义有关图形处理器上下文的选项。

**起始版本：** 12

**废弃版本：** 18

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_gpu_context.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-gpu-context-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool allowPathMaskCaching | 用于控制是否启用路径蒙版缓存，如果为true，则允许缓存路径蒙版纹理，如果为false，则不允许。 |
