---
title: "ASCF打包的主包体积偏大，如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-33
fileName: faqs-technology-33
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:26"
---
# ASCF打包的主包体积偏大，如何解决

#### 问题现象

ASCF打包后，构建产物主包体积为4MB，如何缩小体积？

#### 解决方案

编译开启debug模式，打包时会将sourceMap相关资料一起合并到主包中，导致体积偏大。关闭debug模式可以缩小包体积，即编译命令不携带“-m”参数。
