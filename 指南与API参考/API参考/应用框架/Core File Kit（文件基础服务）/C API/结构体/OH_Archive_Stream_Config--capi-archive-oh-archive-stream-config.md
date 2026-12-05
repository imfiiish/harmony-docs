---
title: "OH_Archive_Stream_Config"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-archive-oh-archive-stream-config
fileName: capi-archive-oh-archive-stream-config
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 结构体"
updated: "2026-11-30 07:22:08"
---
# OH_Archive_Stream_Config

```
typedef struct {...} OH_Archive_Stream_Config
```

#### 概述

流式压缩配置结构体。

**起始版本：** 26.0.0

**相关模块：** [Archive](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-archive)

**所在头文件：** [oh_archive.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-archive-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t blockSize | 内存块大小，单位为bytes。当[OH_Archive_CompressMethod](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_compressmethod)设置为OH_ARCHIVE_COMPRESS_DEFLATE时，blockSize需不小于32768bytes。 **起始版本：** 26.0.0 |
| int32_t threadNum | 线程数，取值为正整数，如果大于设备核数，则使用设备核数。 **起始版本：** 26.0.0 |
| [OH_Archive_StreamChecksumAlg](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_streamchecksumalg) checksum | 用于计算校验和的哈希算法。 **起始版本：** 26.0.0 |
| [OH_Archive_CompressMethod](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-archive-h#oh_archive_compressmethod) method | 压缩算法。流式压缩和流式解压缩只支持OH_ARCHIVE_COMPRESS_DEFLATE。 **起始版本：** 26.0.0 |
