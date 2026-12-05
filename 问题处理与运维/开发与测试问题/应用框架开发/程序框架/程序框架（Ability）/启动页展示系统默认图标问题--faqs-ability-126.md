---
title: "启动页展示系统默认图标问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-126
fileName: faqs-ability-126
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:37"
---
# 启动页展示系统默认图标问题

#### 问题现象

应用启动页图标展示的是系统默认图标，如何修改。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/e7-KogJaT8e0sv206ATeuw/zh-cn_image_0000002628629222.png?HW-CC-KV=V1&HW-CC-Date=20261205T121410Z&HW-CC-Expire=31536000000&HW-CC-Sign=742D84F8DE6D86085D13C654DE439CA1F84BF00F945B9C222AA1A0709F10F1A5)

#### 背景知识

启动页是应用冷启动时显示的第一个页面，在应用进程没有运行或者应用内容没有加载完成前，都将显示启动页，应用可以根据自己的设计[配置应用启动页](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/launch-page-config)。

#### 问题定位

查看module.json5配置文件中是否配置了启动页图标startWindowIcon或启动页资源startWindow，并确认启动页图标是否按预期配置期望的图标资源。

#### 分析结论

module.json5配置文件的startWindowIcon字段未设置期望的应用图标资源，导致启动页图标展示的是系统默认图标。

#### 修改建议

根据应用的设计理念，在module.json5配置文件的startWindowIcon字段设置期望的应用图标资源，可以通过Image Asset[生成单层图标](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-apply-generated-icon)功能生成；如果不需要单独图标的启动页，需要更复杂的启动页配置，如全屏资源展示等，可以使用startWindow字段[配置增强启动页](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/launch-page-config#配置增强启动页)。
