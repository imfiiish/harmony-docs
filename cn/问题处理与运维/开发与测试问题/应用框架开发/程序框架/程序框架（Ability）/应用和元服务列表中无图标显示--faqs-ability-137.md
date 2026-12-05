---
title: "应用和元服务列表中无图标显示"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-137
fileName: faqs-ability-137
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:40"
---
# 应用和元服务列表中无图标显示

#### 问题现象

在系统的“设置->应用和元服务”中，列表中无图标显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/CpTNX__RTvWdZ3KFwDH9_A/zh-cn_image_0000002628789134.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F757062D6C840FF6AF7B698BC1215AB67C49CCC6B38B278B736FF1E80365D22)

#### 背景知识

- 应用图标设计的核心是简洁、高效和品牌识别度。一个好的图标可以准确传达应用相关信息，也可以帮助用户快速定位你的应用。应用图标分为分层图标和单层图标，分层图标包括前景图和背景图两层。
- 应用图标和名称配置通常一起配置，对应app.json5配置文件和module.json5配置文件中的icon和label。

#### 问题定位

查看工程代码的app.json5文件，app->icon配置项是否配置错误，配置的图片资源是否仅仅是白色背景。

#### 分析结论

工程代码的app.json5文件，配置项app->icon配置错误，配置的图片资源仅仅是白色背景，不是带有前景图和背景图的分层图标。

#### 修改建议

参考[分层图标-开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-layered-process#开发步骤)，在工程代码的app.json5文件，正确配置app->icon配置项为带有前景图和背景图的资源变量。

工程AppScope路径文件结构如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/ZIa5mZEMR7ue6Y5-zwgEGw/zh-cn_image_0000002658988445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=96186E4CB53E892773004A40E21FF6A3421D738A7E531D376D2289E2E894CA90)
