---
title: "OH_Filter_ColorMatrix"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-effectkit-oh-filter-colormatrix
fileName: capi-effectkit-oh-filter-colormatrix
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:34"
---
# OH_Filter_ColorMatrix

```
struct OH_Filter_ColorMatrix {
    // ...
};
```

#### 概述

定义一个用来创建滤镜效果的矩阵。

**起始版本：** 12

**相关模块：** [effectKit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-effectkit)

**所在头文件：** [effect_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-effect-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float val[20] | 自定义颜色矩阵，值是一个5*4的数组。 |
