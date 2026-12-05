---
title: "避免硬编码与拼接"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/l10n-hard-coding-concatenate
fileName: l10n-hard-coding-concatenate
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Localization Kit（本地化开发服务） > 应用本地化 > 提升可翻译性"
updated: "2026-11-30 07:10:28"
---
# 避免硬编码与拼接

#### 使用场景

本地化的关键操作是资源文件的翻译，为提升翻译可行性在开发过程中应避免硬编码与拼接。

例如，下图中将“Rain tomorrow”和“Bring an umbrella”两句直接拼接在一起，造成语句大小写问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/XNKb9i0hSmeFKm48HvJWHQ/zh-cn_image_0000002826511937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=C349502B42C9F355D84C161CF726A5584957243A557FFFEF95A1B2B019F879E2)

#### 约束与限制

1. 避免使用硬编码，将需要翻译的字符串提取到资源文件中，与代码分离，然后使用相关的接口加载，具体请参考[提供多语言资源](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/l10n-multilingual-resources)。
2. 避免字符串直接拼接，若语句存在变化部分（如“打开视频”和“打开浏览器”，变化部分是“视频”和“浏览器”），对应变量应使用占位标识，呈现完整的语句表达。
  资源占位符示例：
  ```
  {
    "name": "string1",
    "value": "打开%s"
  }
  ```
