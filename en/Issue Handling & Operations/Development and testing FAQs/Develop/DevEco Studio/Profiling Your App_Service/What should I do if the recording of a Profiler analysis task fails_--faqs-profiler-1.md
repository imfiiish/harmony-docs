---
title: "What should I do if the recording of a Profiler analysis task fails?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-1
fileName: faqs-profiler-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:18"
---
# What should I do if the recording of a Profiler analysis task fails?

**Symptom**

After the start recording button in the Profiler is clicked for an insight analysis task, the recording fails.

- DevEco Studio displays an error message to indicate that the task startup or recording failed.

- An exception icon is displayed for the corresponding task in the session list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/PSIK5UTISuaOajT_-9hLPA/en-us_image_0000002194318540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=296E74180DF4878E1734D7B243BDB1E4C26F155DA0DBFCC23417F3460D7797CA)

**Solution**

An insight analysis task goes through three phases: initializing, recording, and data analyzing. The issue may arise during any of these stages, including connection termination, plugin errors, and abnormal device status.

To solve this issue, perform the following steps:

1. Ensure that the device screen is always on.

1. Push the package to the device again or restart the application or service.
2. Restart the device.
3. Restart DevEco Studio.
