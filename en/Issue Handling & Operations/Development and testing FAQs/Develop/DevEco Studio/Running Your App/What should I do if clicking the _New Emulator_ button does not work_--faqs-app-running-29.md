---
title: "What should I do if clicking the 'New Emulator' button does not work?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-29
fileName: faqs-app-running-29
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:34"
---
# What should I do if clicking the "New Emulator" button does not work?

**Symptom**

There is no response to the click on the **New Emulator** button.

**Solution**

1. Open settings on the local computer, choose **Optional Features**, and select **Add an Optional Feature**.
2. Search for **wmic** and click **Install**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/c6LePdeARLaB1lM9OUtdFQ/en-us_image_0000002229758369.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=39A5D6929583E3B7F978AEF284693883B5A3E0D57D66E2988E88848C88081920)
3. Configure system environment variables. Take Windows 10 as an example, choose **This PC** > **Properties** > **Advanced System Settings** > **Advanced** > **Environment Variables**, and add **%SystemRoot%\\System32\\Wbem** to the system path variable.
