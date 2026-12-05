---
title: "DevEco Studio中如何设置超长日志自动换行"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-development-environment-15
fileName: faqs-development-environment-15
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 环境准备"
updated: "2026-10-27 03:14:44"
---
# DevEco Studio中如何设置超长日志自动换行

启用Soft-Wrap功能以实现日志消息的自动换行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/sXJ2emwiTFOQIBXtVta8nw/zh-cn_image_0000002624638320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6EBCE459943BFB7CCD463D12EBCB2C12998D5AC46C882F23DDF3DE13ED235DE)

日志单条打印的最大长度为4096个字符。建议在应用的日志框架中，对日志长度进行判断，若超过该长度则分段打印，以避免日志丢失。
