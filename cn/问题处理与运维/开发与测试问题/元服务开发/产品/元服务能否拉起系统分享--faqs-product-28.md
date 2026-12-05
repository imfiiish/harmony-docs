---
title: "元服务能否拉起系统分享"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-product-28
fileName: faqs-product-28
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 产品"
updated: "2026-10-27 03:14:25"
---
# 元服务能否拉起系统分享

#### 问题现象

元服务开发，开发者能否拉起系统分享？

#### 背景知识

元服务是HarmonyOS提供的一种轻量应用程序形态，具备秒开直达、即用即走、嵌入运行等特征，支持运行在1+8+N设备上，供用户在合适的场景、合适的设备上便捷使用。目前，元服务支持以下三种分享方法。

- 基于华为分享实现快速分享：华为分享用的是软总线设备发现、组网和传输能力。初次打开，如果指的是对端设备没有安装元服务的场景，分享之后会在接收端设备额外触发免安装，免安装的速度和包体大小有关系，开发者可以通过元服务分包减少首包的大小，提升首次打开速度。
- 通过分享元服务链接实现：元服务链接是专为开发者设计的密文URL服务，它可以被用户点击并直达拉起元服务任意页面，实现元服务的点击触达，即点即用。作为开发者，您可以为自己的元服务生成并配置专属的元服务链接，同时设置其有效期，精准把握用户访问的时效与范围，以将用户在时效内引导至元服务任意指定页面，具体参考使用App Linking实现元服务跳转。
- 档案页分享：打开服务面板，点击应用名或图标打开档案页；点击左上角分享按钮。支持分享到畅联、备忘录等应用。服务面板和档案页示例见下图。

图1：服务面板。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/7yybPga7Tie7TS0J3mUcSw/zh-cn_image_0000002634212098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121451Z&HW-CC-Expire=31536000000&HW-CC-Sign=13C96FBD854C2BD9944BAD5119C60E2A52674EFF38754F47E5BE31C64FDA7132)

图2：档案页与分享按钮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/mlitAsmGSfe3IdllNDiOFQ/zh-cn_image_0000002664371315.png?HW-CC-KV=V1&HW-CC-Date=20261205T121451Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7FE4FC475F69EAE82F2C7257C3E56044C97FDB8378E02FA77AD16EA9B4E07B4)

#### 解决方案

元服务目前不支持Share Kit（分享服务），因此不支持通过服务面板的分享按钮拉起系统分享。

元服务从API 20开始，支持通过常驻的服务面板入口进行当前页面的[分享](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-share-development)，并且该版本也提供了[元服务分享Button](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/scenario-fusion-button-atomic-service-share)，通过组件拉起元服务分享页面。

元服务支持通过档案页分享至畅联等应用，支持使用App Linking实现社交分享，适用于日常营销推广等传播场景。如果通过档案页分享元服务，其会生成一个链接，该链接可以在浏览器打开、跳转元服务。建议选择分享至系统应用"备忘录"，然后在备忘录获取链接。

#### 常见FAQ

Q：元服务分享支持档案页分享至畅联，支持面对面分享到附近的华为手机吗？

A：暂不支持面对面分享。

Q：元服务是否支持碰一碰分享？

A：元服务碰一碰分享，已在API20上支持。
