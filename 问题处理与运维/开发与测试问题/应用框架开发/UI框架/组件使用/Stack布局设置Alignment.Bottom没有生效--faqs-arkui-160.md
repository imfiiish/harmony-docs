---
title: "Stack布局设置Alignment.Bottom没有生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-160
fileName: faqs-arkui-160
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:32"
---
# Stack布局设置Alignment.Bottom没有生效

**问题现象**

在build()中使用Stack作为容器，设置alignContent为Alignment.Bottom，同时设置align为Alignment.Center。但alignContent为Alignment.Bottom未生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/fmbmBcWjSPCBbdr-wlcCHA/zh-cn_image_0000002654795287.png?HW-CC-KV=V1&HW-CC-Date=20261205T121415Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C8F191E2F7ED9A21B56110F53408959DAA7AD60C9AB834E5479C1B30C0DB6E8)

**解决措施**

由于Stack布局默认采用单一对齐策略，当同时设置alignContent与align属性时，后设置的值将生效。
