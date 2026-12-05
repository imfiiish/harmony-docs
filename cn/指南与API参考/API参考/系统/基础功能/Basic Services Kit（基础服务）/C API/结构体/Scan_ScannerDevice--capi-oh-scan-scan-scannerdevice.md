---
title: "Scan_ScannerDevice"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-scan-scan-scannerdevice
fileName: capi-oh-scan-scan-scannerdevice
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Scan_ScannerDevice

```
typedef struct {...} Scan_ScannerDevice
```

#### 概述

Scan_ScannerDevice表示扫描仪设备信息，包含扫描仪ID、制造商、型号、发现模式和序列号等属性，用于在扫描仪发现流程中获取设备详情，开发者可通过扫描仪发现相关接口获取该结构体以选择目标扫描仪设备进行扫描操作。相关模块设计逻辑请参见[OH_Scan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-scan)。

**起始版本：** 12

**相关模块：** [OH_Scan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-scan)

**所在头文件：** [ohscan.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohscan-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char* scannerId | 扫描仪ID。 |
| const char* manufacturer | 扫描仪制造商。 |
| const char* model | 扫描仪型号。 |
| const char* discoverMode | 扫描仪发现模式，表示扫描仪设备被系统发现的方式。值为"TCP"时，表示扫描仪通过网络发现；值为"USB"时，表示扫描仪通过USB连接发现。 |
| const char* serialNumber | 扫描仪序列号。 |
