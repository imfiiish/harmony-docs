---
title: "编译报错“Invalid form name 'xxx'.”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-146
fileName: faqs-compiling-and-building-146
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:12"
---
# 编译报错“Invalid form name 'xxx'.”

**错误描述**

卡片名称无效。

**可能原因**

在insight_intent.json中配置意图框架时，formName必须是form_config.json中已配置的forms之一。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/BdEqs4FvTMip6NStxGFNnQ/zh-cn_image_0000002654837943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=3722876645B98E21DF14C5F0FDE43FC1F41F6FB0B378FE9755D4290A3A84CEA3)

**解决措施**

修改insight_intent.json中的 form 配置，确保formName已在form_config.json文件的 forms 中配置。
