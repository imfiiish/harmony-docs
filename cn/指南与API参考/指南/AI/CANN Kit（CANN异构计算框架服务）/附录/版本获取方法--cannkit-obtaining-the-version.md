---
title: "版本获取方法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-obtaining-the-version
fileName: cannkit-obtaining-the-version
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 附录"
updated: "2026-11-30 07:03:56"
---
# 版本获取方法

开发者可以使用以下两种方法获取CANN Kit Version版本号。

- 方法1：通过hdc命令。
  如果开发者的手机终端直接连接在2in1上，可以使用以下命令，获取const.hiai.vendor.hiaiversion属性。
  ```
  hdc shell param get const.hiai.vendor.hiaiversion
  ```
- 方法2：通过CANN Kit开放接口，具体请参见[HMS_HiAI_GetVersion](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cannkit#hms_hiai_getversion)。
