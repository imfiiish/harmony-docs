---
title: "华为运动健康服务中的基础运动健康数据是否包含血糖数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-healthservice-4
fileName: faqs-healthservice-4
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 运动健康数据服务（Health Service Kit）"
updated: "2026-11-19 01:48:42"
---
# 华为运动健康服务中的基础运动健康数据是否包含血糖数据

#### 问题现象

应用接入运动健康服务后，在后台健康数据中未看到血糖数据的选项，官方基础运动健康数据介绍也未包含血糖数据，目前应用是否支持将血糖数据上传至华为健康？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/WhMoTl8ERISkzCNVlW8Ckg/zh-cn_image_0000002628394738.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=168A61EDD7A0B5DAE9EC32B4A8B77CB58227BCBDAB11A460A1D4A3EFDDB356CB)

#### 解决方案

Health Service Kit具体规格参考官网[数据开放总览](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-permission-description)，目前支持获取血糖数据。建议通过云端接入方式（REST API），开发者使用REST API接入Health Service Kit数据平台，应用可以获取用户对数据的单独授权，读写运动健康数据，支持HarmonyOS应用获取血糖，具体参考[云端开放数据类型](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/data_description-0000001467889369#section5411841962)。
