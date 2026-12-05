---
title: "Print_PrintDocCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print-print-printdoccallback
fileName: capi-oh-print-print-printdoccallback
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Print_PrintDocCallback

```
typedef struct {...} Print_PrintDocCallback
```

#### 概述

表示打印文档回调结构体。用于C/C++原生应用向打印框架提供文件生成和任务状态接收能力。

**起始版本：** 13

**相关模块：** [OH_Print](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print)

**所在头文件：** [ohprint.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohprint-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Print_OnStartLayoutWrite](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohprint-h#print_onstartlayoutwrite) startLayoutWriteCb | 打印开始布局写入回调。当打印任务开始布局时，系统将调用此回调函数，要求应用写入打印文件内容。 |
| [Print_OnJobStateChanged](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohprint-h#print_onjobstatechanged) jobStateChangedCb | 打印任务状态变化回调。当打印任务状态发生变化时，系统将调用此回调函数通知应用打印任务状态变更。 |
