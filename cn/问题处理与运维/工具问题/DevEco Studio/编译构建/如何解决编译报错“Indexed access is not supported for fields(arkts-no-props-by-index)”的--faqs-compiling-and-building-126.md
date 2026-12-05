---
title: "如何解决编译报错“Indexed access is not supported for fields(arkts-no-props-by-index)”的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-126
fileName: faqs-compiling-and-building-126
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:11"
---
# 如何解决编译报错“Indexed access is not supported for fields(arkts-no-props-by-index)”的问题

**问题现象**

动态调用类或接口的字段会导致编译报错：Indexed access is not supported for fields (arkts-no-props-by-index)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/nvl_5aglQgKX8NSI2CQ_5A/zh-cn_image_0000002654837917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=5595DA7D4DF821759DDCAB90844741667EAF30C13A83AFB917D0B268BB9FCCEC)

**解决方案**

修改代码：

```
getValue(breakpoint: string): T {
  return Reflect.get(this.options, breakpoint) as T;
}
```
