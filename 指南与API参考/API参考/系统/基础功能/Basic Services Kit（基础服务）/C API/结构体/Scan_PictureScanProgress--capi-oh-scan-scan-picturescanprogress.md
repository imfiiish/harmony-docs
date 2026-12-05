---
title: "Scan_PictureScanProgress"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-scan-scan-picturescanprogress
fileName: capi-oh-scan-scan-picturescanprogress
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Scan_PictureScanProgress

```
typedef struct {...} Scan_PictureScanProgress
```

#### 概述

表示扫描仪扫描图片的进度。该结构体包含进度值（progress）、文件描述符（fd）及是否为最后扫描的图片（isFinal），适用于需要在应用中实时跟踪图片扫描状态、获取扫描结果文件的场景。详细实现机制请参见 [OH_Scan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-scan)。

**起始版本：** 12

**相关模块：** [OH_Scan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-scan)

**所在头文件：** [ohscan.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohscan-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t progress | 图片的扫描进度，取值范围[0, 100]，单位：百分比。0表示扫描刚开始，100表示扫描完成。 |
| int32_t fd | 扫描仪扫描图片的文件描述符，用于读取扫描仪传输的图片数据。仅当progress为100时，该fd为有效文件描述符。 |
| bool isFinal | 指示该图片是否为最后扫描的图片。true表示是最后扫描的图片，false表示不是最后扫描的图片。仅当progress为100时，该isFinal为有效标识符。 |
