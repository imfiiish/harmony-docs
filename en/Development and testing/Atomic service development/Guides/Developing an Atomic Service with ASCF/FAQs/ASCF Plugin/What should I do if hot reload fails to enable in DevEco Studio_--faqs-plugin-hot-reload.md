---
title: "What should I do if hot reload fails to enable in DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-plugin-hot-reload
fileName: faqs-plugin-hot-reload
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Plugin"
updated: "2026-11-19 02:50:15"
---
# What should I do if hot reload fails to enable in DevEco Studio?

**Symptom**

In the **Select Run**/**Debug Configuration** window, after you click the entry option marked with ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/sdccTkqZRq-Z7lBlKI6VqQ/en-us_image_0000002789195658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8BA05FB82DF4CC8953BDD3CC5CB40C191507B4E5D44B7FCC175ECFA4521023F), the number of buttons does not change. (Only the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/JpmycHiISIaXRgZulm9VZw/en-us_image_0000002818195123.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A356B3F8560F71764914C47578E357365F68150CD020929B2C8DFEB8DC925EA) and ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/0_egO-euRt6cKuRmp-dLrQ/en-us_image_0000002789035722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AE908911E20A263021A58BA5BFF1D29141149FA5AFBB5D558041FEAFBD8DFBB) buttons are available for hot reload.)

**Possible causes**

The ASCF plugin version is outdated and fails to satisfy the minimum dependency version requirement.

**Solution**

Upgrade the ASCF plugin to 1.0.4.200 or later. For details, see [Automatically Upgrading the ASCF Plugin](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/ascf-plugin#automatically-upgrading-the-ascf-plugin).
