---
title: "客户端和服务端交互流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/client-server-interaction-process
fileName: client-server-interaction-process
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Content Embed Kit（内容嵌入服务）"
updated: "2026-11-30 07:09:32"
---
# 客户端和服务端交互流程

[OE](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/content-embed-kit-terminology#oe)框架采用ExtensionAbility机制进行扩展，主要架构元素包括：[OE Extension](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/content-embed-kit-terminology#oe-extension)和[OE SA](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/content-embed-kit-terminology#oe-sa)。外部依赖元素包括：[AMS](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/content-embed-kit-terminology#ams)和[BMS](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/content-embed-kit-terminology#bms)。

以下是OE客户端和服务端交互流程：客户端依赖服务端的OE Extension执行文档的嵌入与编辑操作；服务端则负责OE Extension的统一注册与管理。在运行时，服务端依据客户端请求，**动态启动**相应的OE Extension实例，以响应文档处理需求。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/DDL3gzH6TL2fGxPe1TyStw/zh-cn_image_0000002798151830.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121146Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8E7A05B252F4C72E3B2D62E039E19F00BDF706B6AFE2A35B57CF4E86D658D00)

下图为应用间内容嵌入与协同编辑开发时序图。

客户端和服务端开发步骤详见：[客户端应用开发](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/content-embed-client-guidelines)和[服务端应用开发](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/content-embed-server-guidelines)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/rzNYpUmCSVqvVW-7-hhJag/zh-cn_image_0000002797991898.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121146Z&HW-CC-Expire=31536000000&HW-CC-Sign=7696BA9E64E97EAC9A7861BDA192FE97A5001E2D00892C50F466AECC31AE5F2C)

1. 创建OE文档：客户端创建OE文档有三种方式：基于OEID创建OE文档，基于文件创建OE文档，基于OE格式文件加载OE文档。
2. 创建客户端OE对象：客户端基于OE文档创建客户端OE对象，实现OE文档与客户端OE对象的关联，并用于与服务端通信。创建客户端OE对象完成后需注册该对象回调以响应OE服务端通知。
3. 启动OE Extension：在嵌入或者编辑OE文档时，OE客户端应用需通过调用OE框架层接口，通知OE服务端启动OE Extension组件。
4. 注册OE Extension回调：当OE服务端应用的OE Extension组件启动后，需在OE Extension组件的入口函数中注册OE Extension回调，以响应客户端请求。
5. 注册服务端OE对象回调：当OE服务端应用的OE Extension组件启动后，客户端OE对象将会与服务端OE对象绑定，此时需注册服务端OE对象回调函数，以响应OE客户端的请求。
6. 获取OE文档快照：当OE客户端嵌入OE文档时，该文档在OE客户端界面中可能呈现为文档快照（Snapshot），当OE Extension被启动后，OE客户端会向服务端获取文档快照。
7. 编辑OE文档：当OE Extension被启动后，OE客户端会通知OE服务端编辑OE文档，此时OE服务端应用需启动对应的UIAbility编辑文档。
