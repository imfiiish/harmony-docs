---
title: "开发流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-cloudobjprocess
fileName: agc-harmonyos-clouddev-cloudobjprocess
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 开发云侧工程 > 开发云对象"
updated: "2026-11-28 01:34:59"
---
# 开发流程

除去传统的云函数，您还可在端云一体化云侧工程下开发云对象。云对象是一种特殊的云函数，本质是对云函数的一种封装，客户端可通过导入一个云对象来直接使用这个对象的方法，为您提供在端侧直接调用云侧代码的开发体验。相比普通云函数方式，云对象代码更精简、逻辑更清晰，大多数场景下推荐使用云对象代替传统云函数。开发流程大致如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/0-xI6Mo3RMqrhcbY00S8bw/zh-cn_image_0000002314475725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0ECC70E2E42AC12584FC9BAB093853B4FBA03E6CE5C6841B6132D2D8230E323A)

1. 创建云对象：您可直接在DevEco Studio创建云对象。
2. 开发云对象：云对象创建完成后，您便可以开始编写云对象业务代码了。
3. 调试云对象：您可以对云对象进行调试，以测试云对象代码运行是否正确。
4. 部署云对象：完成云对象代码开发与调试后，您可将云对象部署到HarmonyOS 开发者中心，支持单个部署和批量部署。

一般建议先将云对象调试无误后再部署至云端，但某些业务场景下需要先部署云对象才能进行调试。请根据实际业务需要操作。
