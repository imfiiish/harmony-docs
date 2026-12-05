---
title: "What should I do if no data is displayed on the Load ETS Files and TOP Redundant tabs of the Details page of the Launch lane in DevEco Profiler?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-8
fileName: faqs-profiler-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:26"
---
# What should I do if no data is displayed on the Load ETS Files and TOP Redundant tabs of the Details page of the Launch lane in DevEco Profiler?

**Symptom**

In the **Launch** lane of DevEco Profiler, when the monitoring time for ETS file is set to **20000**, no data is displayed on the **Load ETS Files** and **TOP Redundant** tabs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/vcx_hFpzQGCiFOY-K5KBNA/en-us_image_0000002314311052.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=37B8BF620F18588C49553A4F1CAF9D8359F658D017794DF3042AF1B0242D9A17)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/06mHNgXSTGGPKZZUkRG50Q/en-us_image_0000002314151220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=81645FD251946839B4D862F65B6AD4423BA1A83B10361CBA452E6ACCEE4462A8)

**Possible Causes**

If the monitoring time for the ETS file is set to **20000**, the ETS redundant logging file can be generated 20000 ms after the application is started.

**Solution**

After the monitoring time for the ETS file is set to **20000**, the recording duration must be longer than the configured duration.
