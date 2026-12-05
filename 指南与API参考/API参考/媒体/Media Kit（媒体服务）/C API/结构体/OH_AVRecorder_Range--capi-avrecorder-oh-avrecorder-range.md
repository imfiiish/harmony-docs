---
title: "OH_AVRecorder_Range"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-avrecorder-oh-avrecorder-range
fileName: capi-avrecorder-oh-avrecorder-range
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Kit（媒体服务） > C API > 结构体"
updated: "2026-11-30 07:16:09"
---
# OH_AVRecorder_Range

```
typedef struct OH_AVRecorder_Range {...} OH_AVRecorder_Range
```

#### 概述

表示AVRecorder相关参数（如比特率、帧率等）的取值范围，用于限定录制参数的可配置范围。开发者可通过[OH_AVRecorder_GetAvailableEncoder](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-avrecorder-h#oh_avrecorder_getavailableencoder)接口获取编码器相关参数取值范围，并在min和max所界定的范围内设置参数值，以确保配置有效。

**起始版本：** 18

**相关模块：** [AVRecorder](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-avrecorder)

**所在头文件：** [avrecorder_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-avrecorder-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t min | AVRecorder相关参数取值范围的最小值。单位与所描述的参数一致。 |
| int32_t max | AVRecorder相关参数取值范围的最大值。单位与所描述的参数一致。 |
