---
title: "关于BuildProfile自定义字段报错:Property 'BUILD_VERSION' does not exist on type 'typeof BuildProfile'"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-coding-10
fileName: faqs-coding-10
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 代码编辑"
updated: "2026-10-27 03:14:41"
---
# 关于BuildProfile自定义字段报错:Property 'BUILD_VERSION' does not exist on type 'typeof BuildProfile'

**问题描述**

项目编译时，关于 BuildProfile 的自定义字段报错如下：

```
Property 'BUILD_VERSION' does not exist on type 'typeof BuildProfile'
```

**解决措施**

获取构建参数并生成BuildProfile类文件后，在HSP中可以通过以下方式引入该文件：

```
import BuildProfile from '${packageName}/BuildProfile';
```

可参考[在代码中获取构建参数](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para-guide#section195881502412)。
