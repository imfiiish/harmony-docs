---
title: "编译报错“Module 'xxx' has no exported member 'yyy'”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-6
fileName: faqs-compiling-and-building-6
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:14:42"
---
# 编译报错“Module 'xxx' has no exported member 'yyy'”

**问题现象**

Stage模板工程编译构建失败，提示 “Module 'xxx' has no exported member 'yyy'” 并且“yyy”符号是由export * from 'x.js'语法从js文件中导出。

**解决措施**

由于当前Stage工程编译构建期的语法校验工具对js文件不作检查，导致无法正确识别通过export * from 'x.js'导出的符号，因此在引用这些符号时会提示“Module 'xxx' has no exported member 'yyy'”的错误信息。

如果遇到类似问题，尝试以下解决方法：

- 方法1（推荐使用）： 使用符号显式导出语法，从js文件中re-export符号 。
  export { yyy } from 'x.js'

- 方法2：新增x.js对应的声明文件（.d.ts），并在引用时不指定后缀。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/2Xze1hXsSFeRl83ZAlDljA/zh-cn_image_0000002624478474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0A8C8B5D1C1E9FDD13DD642C7B4571B8D9E33792FF88C75C4C42EF6DE52F225)
