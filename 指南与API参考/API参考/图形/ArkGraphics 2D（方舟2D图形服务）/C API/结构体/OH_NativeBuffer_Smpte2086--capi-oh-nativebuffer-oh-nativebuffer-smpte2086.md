---
title: "OH_NativeBuffer_Smpte2086"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-smpte2086
fileName: capi-oh-nativebuffer-oh-nativebuffer-smpte2086
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:28"
---
# OH_NativeBuffer_Smpte2086

```
typedef struct OH_NativeBuffer_Smpte2086 {...} OH_NativeBuffer_Smpte2086
```

#### 概述

表示SMPTE 2086静态元数据。

**起始版本：** 12

**相关模块：** [OH_NativeBuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer)

**所在头文件：** [buffer_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-buffer-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_NativeBuffer_ColorXY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-colorxy) displayPrimaryRed | 红基色。 |
| [OH_NativeBuffer_ColorXY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-colorxy) displayPrimaryGreen | 绿基色。 |
| [OH_NativeBuffer_ColorXY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-colorxy) displayPrimaryBlue | 蓝基色。 |
| [OH_NativeBuffer_ColorXY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-colorxy) whitePoint | 白点。 |
| float maxLuminance | 最大的光亮度。 |
| float minLuminance | 最小的光亮度。 |
