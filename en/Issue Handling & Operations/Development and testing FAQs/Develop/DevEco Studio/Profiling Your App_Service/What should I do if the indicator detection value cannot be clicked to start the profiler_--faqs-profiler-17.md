---
title: "What should I do if the indicator detection value cannot be clicked to start the profiler?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-17
fileName: faqs-profiler-17
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:32"
---
# What should I do if the indicator detection value cannot be clicked to start the profiler?

**Symptom**

On the report details page, the indicator detection value cannot be clicked, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Su4P8dkiTkmRPbJq1fJ57w/en-us_image_0000002527522192.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA1849763F81B1309F5A6B7DD32E99306830F7E4A1B41106862F3F91A2429DC2)

It is expected that the indicator detection value can be clicked to start the profiler, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/l6Vy_js9T72s6QHMnlEdZw/en-us_image_0000002558681913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=217546D789382AE7486895F9527C84FC5517DCB8DCCF81CEE07E6999036A2063)

**Possible Causes**

The cold start scenario is selected for the health check widget, but the application is not restarted when the recording starts. As a result, the stack fails to be captured.

**Solution**

1. In the cold start scenario, you are advised to use the **Manual Cold Start Performance Check** widget for detection.

2. If the **Cold Start** scenario is selected for a custom widget, you need to forcibly restart the application when the recording starts, and then perform the health check.
