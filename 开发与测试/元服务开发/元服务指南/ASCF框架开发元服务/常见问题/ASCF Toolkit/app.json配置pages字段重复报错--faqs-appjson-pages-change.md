---
title: "app.json配置pages字段重复报错"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-appjson-pages-change
fileName: faqs-appjson-pages-change
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Toolkit"
updated: "2026-11-27 07:14:58"
---
# app.json配置pages字段重复报错

**问题现象：**

工具链1.0.13版本开始，针对app.json配置中的pages字段加了重复性校验。如果pages字段有重复的元素，编译会报错，错误会提示具体哪两项重复。

编译报错如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/iktExUlMTGOfjwkYZFxHcw/zh-cn_image_0000002825599531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=D903D02B47B59611A4A6B5331AD979A83B12B549691DEC48678384C236842598)

**解决措施：**

根据错误提示找到重复的项，去掉重新编译即可。
