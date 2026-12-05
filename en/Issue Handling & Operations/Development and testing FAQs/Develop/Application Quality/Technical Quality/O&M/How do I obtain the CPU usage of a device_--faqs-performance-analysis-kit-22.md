---
title: "How do I obtain the CPU usage of a device?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-22
fileName: faqs-performance-analysis-kit-22
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:52"
---
# How do I obtain the CPU usage of a device?

You can run the following command to obtain the CPU usage:

```
// Obtain the CPU usage.
hdc shell param get const.product.cpu.abilist
```

The following figure shows the command output:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/16EInuAyTmOpi39GtIYlaw/en-us_image_0000002229758737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE88B3C7DB85CACD87EA0D9D3BB81D8CAF2DB8330F974E99E8D82D358E548CEE)
